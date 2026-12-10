#!/usr/bin/env python3
"""Conferir a evidência de um ticket, item de plano ou TASK com sua origem local."""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
from pathlib import Path

import yaml


class ContractError(ValueError):
    """Registro sem os campos ou vínculos necessários para verificar o gate."""


class RecordLoader(yaml.SafeLoader):
    """Recusar chaves repetidas e aliases nos pequenos registros do contrato."""

    def construct_mapping(self, node, deep=False):
        mapping = super().construct_mapping(node, deep)
        if len(mapping) != len(node.value):
            raise ContractError("chave YAML duplicada")
        return mapping

    def compose_node(self, parent, index):
        if self.check_event(yaml.AliasEvent):
            raise ContractError("alias YAML em registro")
        return super().compose_node(parent, index)


META = re.compile(r"^\|\s*([^|\n]+?)\s*\|\s*([^|\n]*?)\s*\|\s*$", re.M)
FENCE = re.compile(r"^```ya?ml[ \t]*\r?\n(.*?)^```[ \t]*\r?$", re.M | re.S)
AC = re.compile(r"AC-[0-9]{3}")
SPEC = re.compile(r"SPEC-[0-9]{3}(?:-v[0-9]+)?")
TASK = re.compile(r"TASK-[0-9]{3}-[0-9]{2}")


def field(document, key):
    values = [v for k, v in META.findall(document) if k.casefold() == key.casefold()]
    if len(values) != 1 or not meaningful(values[0]):
        raise ContractError(f"campo ausente, repetido ou vazio: {key}")
    return values[0]


def meaningful(value):
    return (isinstance(value, str) and bool(value.strip())
            and value.strip().casefold() not in {"n/a", "todo", "tbd"}
            and not value.strip().startswith("<"))


def local_file(root, reference):
    if not meaningful(reference) or Path(reference).is_absolute():
        raise ContractError("o vínculo deve usar um caminho relativo local")
    path = (root / reference).resolve()
    if not path.is_relative_to(root) or not path.is_file():
        raise ContractError(f"vínculo local indisponível: {reference}")
    return path


def records(document, id_key):
    result = {}
    blocks = FENCE.findall(document)
    if len(blocks) != len(re.findall(r"^```ya?ml[ \t]*\r?$", document, re.M)):
        raise ContractError("bloco YAML sem delimitador de fechamento")
    for block in blocks:
        row = yaml.load(block, Loader=RecordLoader)
        if not isinstance(row, dict) or id_key not in row:
            raise ContractError(f"bloco YAML sem {id_key}")
        key = row[id_key]
        if not isinstance(key, str) or not AC.fullmatch(key) or key in result:
            raise ContractError(f"identificador ambíguo ou inválido: {id_key}")
        result[key] = row
    return result


def resolve(root, document, approved_digest, approved_task_digest=None):
    mode = field(document, "Mode")
    source_path = local_file(root, field(document, "Source"))
    raw = source_path.read_bytes()
    revision = hashlib.sha256(raw).hexdigest()
    if revision != field(document, "Revision") or revision != approved_digest:
        raise ContractError("revisão diverge da origem ou da aprovação informada")
    source = raw.decode("utf-8")
    identity = field(source, "ID")
    if field(document, "Source-ID") != identity or field(source, "Status") != "Approved":
        raise ContractError("origem ou status de aprovação divergente")
    criteria = records(source, "id")
    for key, criterion in criteria.items():
        pre = criterion.get("preconditions")
        if (not isinstance(pre, list) or not pre or not all(map(meaningful, pre))
                or not all(meaningful(criterion.get(k)) for k in ("action", "expected_result", "evidence_type"))):
            raise ContractError(f"critério incompleto: {key}")
    source_has_mode = any(k.casefold() == "mode" for k, _ in META.findall(source))
    if source_has_mode or mode != "FULL":
        if field(source, "Mode") != mode:
            raise ContractError("modo diverge da origem aprovada")
    if mode == "FAST":
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._#-]{0,79}", identity):
            raise ContractError("ID de ticket inválido")
        for key in ("Objective", "Scope", "Authorization"):
            field(source, key)
    elif mode == "STANDARD":
        if not SPEC.fullmatch(identity):
            raise ContractError("ID de SPEC inválido")
        item = field(document, "Item")
        for key, value in criteria.items():
            if not all(meaningful(value.get(k)) for k in ("plan_item", "assigned_to")):
                raise ContractError(f"critério sem item de plano atribuído: {key}")
        criteria = {k: v for k, v in criteria.items() if v["plan_item"] == item}
    elif mode == "FULL":
        task_bytes = local_file(root, field(document, "Task-File")).read_bytes()
        task_digest = hashlib.sha256(task_bytes).hexdigest()
        if task_digest != approved_task_digest or task_digest != field(document, "Task-Revision"):
            raise ContractError("revisão da TASK diverge da atribuição aprovada")
        task = task_bytes.decode("utf-8")
        task_id = field(task, "ID")
        # Resolve complete reference tokens, never an ID prefix or a filename.
        refs = re.findall(r"[^\s,;:`\[\]()<>]+", field(task, "Refs:"))
        spec_refs = [ref for ref in refs if "SPEC-" in ref]
        criterion_refs = [ref for ref in refs if "AC-" in ref]
        if (any(not SPEC.fullmatch(ref) for ref in spec_refs)
                or any(not AC.fullmatch(ref) for ref in criterion_refs)):
            raise ContractError("referência de atribuição malformada")
        task_criteria = set(criterion_refs)
        if (not SPEC.fullmatch(identity) or not TASK.fullmatch(task_id) or
                task_id != field(document, "TASK") or task_id[5:8] != identity[5:8] or
                spec_refs != [identity] or not task_criteria.issubset(criteria)):
            raise ContractError("TASK ou referências de atribuição divergentes")
        criteria = {k: criteria[k] for k in sorted(task_criteria)}
    else:
        raise ContractError("modo desconhecido")
    if not criteria:
        raise ContractError("nenhum critério atribuído")
    return criteria


def check_row(root, criterion, row):
    if row["status"] == "failed":
        return "failed"
    # Exceções requerem conferência de autoridade, validade e impacto fora desta CLI.
    if row["status"] != "passed" or row.get("preconditions_met") is not True:
        return "ambiguous"
    required = ("action_taken", "observable_result", "verified_by", "execution_type")
    if not all(meaningful(row.get(k)) for k in required):
        return "ambiguous"
    execution = row["execution_type"]
    allowed = {"automated", "manual", "exploratory", "accessibility", "visual", "performance", "security", "design"}
    if execution not in allowed:
        return "ambiguous"
    expected = criterion["evidence_type"]
    if expected != "other" and execution != expected and (expected, execution) != ("design", "visual"):
        return "ambiguous"
    try:
        dt.date.fromisoformat(str(row.get("execution_date")))
    except ValueError:
        return "ambiguous"
    proof = row.get("reproducible_evidence")
    if not isinstance(proof, dict) or not meaningful(proof.get("details")):
        return "ambiguous"
    if row["execution_type"] == "automated" and not meaningful(proof.get("command")):
        return "ambiguous"
    artifact = local_file(root, proof.get("log_or_artifact"))
    if artifact.stat().st_size == 0:
        return "missing"
    return "verified"


def verify(root, evidence, digest, task_digest=None):
    document = local_file(root, evidence).read_text(encoding="utf-8")
    criteria = resolve(root, document, digest, task_digest)
    evidence_rows = records(document, "criterion_id")
    outcomes = {}
    for key in sorted(set(criteria) | set(evidence_rows)):
        if key not in criteria:
            outcomes[key] = "unmapped"
        elif key not in evidence_rows:
            outcomes[key] = "missing"
        else:
            outcomes[key] = check_row(root, criteria[key], evidence_rows[key])
    return {"gate": "pass" if all(v == "verified" for v in outcomes.values()) else "block",
            "source": field(document, "Source-ID"), "revision": digest, "criteria": outcomes}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("evidence", help="Markdown de evidência relativo à raiz")
    parser.add_argument("--repo-root", type=Path, default=Path.cwd())
    parser.add_argument("--approved-sha256", required=True, help="SHA-256 registrado na aprovação da origem")
    parser.add_argument("--approved-task-sha256", help="SHA-256 independente da TASK atribuída em FULL")
    args = parser.parse_args()
    try:
        result = verify(args.repo_root.resolve(), args.evidence, args.approved_sha256, args.approved_task_sha256)
    except ContractError as error:
        result = {"gate": "block", "error": str(error)}
    except (OSError, ValueError, yaml.YAMLError, RecursionError, KeyError) as error:
        result = {"gate": "block", "error": f"registro ilegível ou incompleto ({type(error).__name__})"}
    print(json.dumps(result, ensure_ascii=False))
    return int(result["gate"] != "pass")


if __name__ == "__main__":
    raise SystemExit(main())
