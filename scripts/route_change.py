#!/usr/bin/env python3
"""Classify a reviewed change assessment and check its declared Git file scope."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys

AXES = ("impact", "complexity", "reversibility", "security", "contracts",
        "data", "dependencies", "breadth", "uncertainty")
LEVELS = {"low": 0, "moderate": 1, "high": 2, "unknown": 2}
MODES = ("FAST", "STANDARD", "FULL")
KINDS = {
    "local-fix": 0, "refactor": 0, "ui-adjustment": 0, "documentation": 0,
    "feature": 1, "endpoint": 1, "integration": 1, "business-rule": 1,
    "product": 2, "architecture": 2, "migration-complex": 2, "auth": 2,
    "payments": 2, "sensitive-data": 2, "critical-infra": 2, "destructive": 2,
}


def classify(assessment):
    kinds = assessment["kinds"]
    axes = assessment["axes"]
    if not isinstance(kinds, list) or not kinds or set(axes) != set(AXES):
        raise ValueError("Informe kinds e os nove eixos em axes.")
    scores = [KINDS[kind] for kind in kinds] + [LEVELS[axes[key]] for key in AXES]
    return MODES[max(scores)]


def changed_files(base):
    revision = subprocess.check_output(
        ["git", "rev-parse", "--verify", "--end-of-options", base + "^{commit}"],
        text=True).strip()
    paths = set()
    # Separate views preserve staged edits even if undone only in the worktree.
    for args in (["diff", "--no-renames", "--name-only", "-z", "--cached", revision, "--"],
                 ["diff", "--no-renames", "--name-only", "-z", "--"],
                 ["ls-files", "--others", "--exclude-standard", "-z"]):
        result = subprocess.check_output(["git", *args])
        paths.update(os.fsdecode(p) for p in result.split(b"\0") if p)
    return paths


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("assessment", type=Path, help="Avaliação JSON revisada.")
    parser.add_argument("--scope-base", help="Commit aprovado. Execute na raiz do repositório.")
    parser.add_argument("--authorized-mode", choices=MODES, help="Modo da autorização vigente.")
    args = parser.parse_args()
    try:
        assessment = json.loads(args.assessment.read_text())
        mode = classify(assessment)
        findings = []
        if args.authorized_mode and MODES.index(mode) > MODES.index(args.authorized_mode):
            findings.append("Risco excede a autorização vigente.")
        if args.scope_base:
            if subprocess.check_output(["git", "rev-parse", "--show-prefix"]).strip():
                raise ValueError("Execute a verificação de escopo na raiz Git.")
            scope = assessment["paths"]
            if not isinstance(scope, list) or not scope or not all(isinstance(p, str) for p in scope):
                raise ValueError("paths exige caminhos exatos autorizados.")
            findings.extend(sorted(changed_files(args.scope_base) - set(scope)))
        print(json.dumps({"mode": mode, "findings": findings}, ensure_ascii=False))
        return int(bool(findings))
    except (OSError, TypeError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        print(f"Avaliação inválida: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
