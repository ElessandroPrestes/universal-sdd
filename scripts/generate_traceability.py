#!/usr/bin/env python3
"""Generate a reviewable SPEC-to-delivery traceability matrix."""

from __future__ import annotations

import argparse
import os
import re
import subprocess
from urllib.parse import quote
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable, Sequence


SPEC_PATTERN = re.compile(r"\bSPEC-\d{3}(?:-v\d+)?\b")
TASK_PATTERN = re.compile(r"\bTASK-\d{3}-\d{2}\b")
METADATA_ROW = re.compile(r"^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*$", re.MULTILINE)


@dataclass(frozen=True)
class Artifact:
    identifier: str
    status: str
    path: Path
    references: tuple[str, ...]


@dataclass(frozen=True)
class Commit:
    sha: str
    subject: str
    references: tuple[str, ...]


@dataclass
class TraceabilityData:
    specs: list[Artifact] = field(default_factory=list)
    tasks: list[Artifact] = field(default_factory=list)
    reviews: list[Artifact] = field(default_factory=list)
    commits: list[Commit] = field(default_factory=list)


def markdown_files(directory: Path) -> Iterable[Path]:
    if not directory.is_dir() or directory.is_symlink():
        return []
    return sorted(
        path
        for path in directory.rglob("*.md")
        if not path.is_symlink() and path.is_file() and path.name.casefold() != "readme.md"
    )


def metadata_value(content: str, names: Sequence[str]) -> str:
    normalized_names = {name.casefold() for name in names}
    for match in METADATA_ROW.finditer(content):
        if match.group(1).strip().casefold() in normalized_names:
            return match.group(2).strip()
    return "Not recorded"


def first_identifier(pattern: re.Pattern[str], content: str) -> str | None:
    match = pattern.search(content)
    return match.group(0) if match else None


def collect_artifacts(directory: Path, pattern: re.Pattern[str], kind: str) -> list[Artifact]:
    artifacts = []
    for path in markdown_files(directory):
        content = path.read_text(encoding="utf-8")
        identifier = first_identifier(pattern, metadata_value(content, ("ID",)))
        if kind == "review":
            identifier = path.name
        if not identifier:
            continue
        fields = [v for k, v in METADATA_ROW.findall(content)
                  if k.casefold() in {"refs:", "spec", "task", "spec/task", "source-id", "tarefa (task)"}]
        fields.extend(re.findall(r"^(?:Spec-Ref|Task-Ref): (.+)$", content, re.M))
        declared = " ".join(fields)
        references = tuple(sorted(set(SPEC_PATTERN.findall(declared) + TASK_PATTERN.findall(declared))))
        artifacts.append(
            Artifact(
                identifier=identifier,
                status=metadata_value(content, ("Status", "Estado")),
                path=path,
                references=references,
            )
        )
    return sorted(artifacts, key=lambda artifact: artifact.identifier)


def git_commits(root: Path) -> list[Commit]:
    command = ["git", "-C", str(root), "log", "--format=%H%x1f%s%x1f%(trailers:only,unfold)%x1e"]
    completed = subprocess.run(command, capture_output=True, text=True, check=False)
    if completed.returncode != 0:
        message = completed.stderr.strip() or "Git history is unavailable."
        raise RuntimeError(message)

    commits = []
    for record in completed.stdout.split("\x1e"):
        if not record.strip():
            continue
        sha, subject, body = record.lstrip("\r\n").split("\x1f", maxsplit=2)
        references = []
        for line in body.splitlines():
            key, _, value = line.partition(": ")
            if ((key == "Spec-Ref" and SPEC_PATTERN.fullmatch(value))
                    or (key == "Task-Ref" and TASK_PATTERN.fullmatch(value))):
                references.append(value)
        commits.append(Commit(sha=sha, subject=subject, references=tuple(references)))
    return commits


def collect_data(root: Path) -> TraceabilityData:
    return TraceabilityData(
        specs=collect_artifacts(root / "specs", SPEC_PATTERN, "spec"),
        tasks=collect_artifacts(root / "tasks", TASK_PATTERN, "task"),
        reviews=collect_artifacts(root / "reviews", SPEC_PATTERN, "review"),
        commits=git_commits(root),
    )


def relative_link(root: Path, target: Path, label: str) -> str:
    relative_target = os.path.relpath(target, start=root / "docs")
    return f"[{label}]({quote(Path(relative_target).as_posix())})"


def task_spec_reference(task: Artifact) -> str | None:
    for reference in task.references:
        if SPEC_PATTERN.fullmatch(reference):
            return reference
    return None


def display_artifacts(root: Path, artifacts: Sequence[Artifact]) -> str:
    if not artifacts:
        return "—"
    return "<br>".join(
        f"{relative_link(root, artifact.path, artifact.identifier)} ({artifact.status})"
        for artifact in artifacts
    )


def display_commits(commits: Sequence[Commit]) -> str:
    if not commits:
        return "—"
    return "<br>".join(f"`{commit.sha[:8]}` {commit.subject}" for commit in commits)


def adaptive_links(root: Path, reviews: Sequence[Artifact]):
    lines = []
    gaps = []
    pending_by_source = {}
    adaptive_reviews = set()
    consolidated = set()
    for review in reviews:
        document = review.path.read_text(encoding="utf-8")
        if metadata_value(document, ("Mode",)) == "Not recorded":
            continue
        if not adaptive_reviews:
            lines.extend(["", "## Vínculos de evidência por atribuição", "",
                          "| Origem | Atribuição | Critérios vinculados | Evidência |", "|---|---|---|---|"])
        adaptive_reviews.add(review.path)
        # Só o caminho adaptativo precisa do leitor dos registros YAML.
        from verify_evidence import ContractError, field, local_file, resolve, records
        import yaml

        try:
            criteria = resolve(root, document, field(document, "Revision"), metadata_value(document, ("Task-Revision",)))
            evidence = records(document, "criterion_id")
            source = field(document, "Source-ID")
            mode = field(document, "Mode")
            source_path = local_file(root, field(document, "Source"))
            if mode == "STANDARD":
                consolidated.add(source)
                if source_path not in pending_by_source:
                    pending_by_source[source_path] = set(records(source_path.read_text(encoding="utf-8"), "id"))
                pending_by_source[source_path].difference_update(criteria.keys() & evidence.keys())
            item = {"FAST": source, "STANDARD": metadata_value(document, ("Item",)),
                    "FULL": metadata_value(document, ("TASK",))}[mode]
            linked = sorted(criteria.keys() & evidence.keys())
            if criteria.keys() != evidence.keys():
                gaps.append(f"- `{review.path.relative_to(root)}` tem critérios ausentes ou sem atribuição.")
            link = relative_link(root, source_path, source)
            lines.append(f"| {link} | {mode} {item} | {', '.join(linked) or '—'} | "
                         f"{relative_link(root, review.path, review.path.name)} |")
        except (OSError, ContractError, UnicodeError, RecursionError, yaml.YAMLError) as error:
            gaps.append(f"- `{review.path.relative_to(root)}` contém vínculo inválido ({type(error).__name__}).")

    for source_path, pending in pending_by_source.items():
        if pending:
            gaps.append(f"- `{source_path.relative_to(root)}` tem critérios sem evidência vinculada: {', '.join(sorted(pending))}.")
    return lines, gaps, adaptive_reviews, consolidated


def render_matrix(root: Path, data: TraceabilityData) -> str:
    adaptive_lines, gaps, adaptive_reviews, consolidated = adaptive_links(root, data.reviews)
    task_by_spec: dict[str, list[Artifact]] = {}
    for task in data.tasks:
        spec_reference = task_spec_reference(task)
        if spec_reference:
            task_by_spec.setdefault(spec_reference, []).append(task)

    lines = [
        "# Matriz de rastreabilidade (Traceability matrix)",
        "",
        "Gerado por `scripts/generate_traceability.py`. Não edite manualmente; execute novamente o gerador após artefatos de origem ou alterações no histórico do Git.",
        "",
        "| SPEC | Status | Tarefas (Tasks) | Commits | QA/revisão |",
        "|---|---|---|---|---|",
    ]
    for spec in data.specs:
        linked_tasks = task_by_spec.get(spec.identifier, [])
        task_ids = {task.identifier for task in linked_tasks}
        linked_commits = [
            commit
            for commit in data.commits
            if spec.identifier in commit.references or bool(task_ids.intersection(commit.references))
        ]
        linked_reviews = [
            review
            for review in data.reviews
            if review.path not in adaptive_reviews
            and (spec.identifier in review.references or bool(task_ids.intersection(review.references)))
        ]
        lines.append(
            "| {spec} | {status} | {tasks} | {commits} | {reviews} |".format(
                spec=relative_link(root, spec.path, spec.identifier),
                status=spec.status,
                tasks=display_artifacts(root, linked_tasks),
                commits=display_commits(linked_commits),
                reviews=display_artifacts(root, linked_reviews),
            )
        )

    lines.extend(adaptive_lines)
    lines.extend(["", "## Lacunas de rastreabilidade (Traceability gaps)", ""])
    spec_ids = {spec.identifier for spec in data.specs}
    for spec in data.specs:
        if not task_by_spec.get(spec.identifier) and spec.identifier not in consolidated:
            gaps.append(f"- `{spec.identifier}` não possui TASK vinculada.")
    for task in data.tasks:
        spec_reference = task_spec_reference(task)
        if not spec_reference:
            gaps.append(f"- `{task.identifier}` não possui referência de SPEC.")
        elif spec_reference not in spec_ids:
            gaps.append(f"- `{task.identifier}` referencia uma ausente `{spec_reference}`.")
        elif not any(task.identifier in commit.references for commit in data.commits):
            gaps.append(f"- `{task.identifier}` não possui commit com `Task-Ref: {task.identifier}`.")
    for review in data.reviews:
        if not review.references and review.path not in adaptive_reviews:
            gaps.append(f"- `{review.path.relative_to(root)}` não possui referência de SPEC ou TASK.")

    lines.extend(gaps or ["- Nenhuma detectada nos artefatos verificados."])
    lines.append("")
    return "\n".join(lines)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    default_root = Path(__file__).resolve().parents[1]
    parser.add_argument("--repo-root", type=Path, default=default_root, help="Repository root to scan.")
    parser.add_argument("--output", type=Path, help="Matrix path; defaults to <repo-root>/docs/traceability-matrix.md.")
    return parser.parse_args()


def main() -> int:
    arguments = parse_args()
    root = arguments.repo_root.resolve()
    output = arguments.output.resolve() if arguments.output else root / "docs" / "traceability-matrix.md"
    try:
        matrix = render_matrix(root, collect_data(root))
    except RuntimeError as error:
        print(f"traceability: {error}")
        return 1
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(matrix, encoding="utf-8")
    print(f"Wrote {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
