#!/usr/bin/env python3
"""Check local Markdown links, skill metadata and common credential signatures."""
import os
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml


ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\[[^\]\n]*\]\((?:<([^>]+)>|([^\s)]+))(?:\s+\"[^\"]*\")?\)")
SECRET = re.compile(r"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----|"
                    r"\b(?:AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{40,})\b")


def check(root):
    files = subprocess.check_output(["git", "ls-files", "-co", "--exclude-standard", "-z"], cwd=root)
    for name in sorted(set(os.fsdecode(files).split("\0")) - {""}):
        path = root / name
        if path.is_symlink() or not path.is_file() or not path.resolve().is_relative_to(root):
            continue
        if path.name == ".env" or path.suffix in {".key", ".p12", ".pfx"}:
            yield f"{name} arquivo potencialmente sensível"
            continue
        if path.suffix not in {".md", ".py", ".sh", ".yaml", ".yml", ".json", ".toml", ".txt"}:
            continue
        document = path.read_text(encoding="utf-8")
        if SECRET.search(document):
            yield f"{name} possível credencial, revisar localmente"
        if path.suffix != ".md":
            continue
        if path.name == "SKILL.md":
            try:
                marker, header, body = document.split("---\n", 2)
                meta = yaml.safe_load(header)
                if (marker or meta["name"] != path.parent.name
                        or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", meta["name"])
                        or len(meta["name"]) > 64 or not isinstance(meta["description"], str)
                        or not 0 < len(meta["description"].strip()) <= 1024 or not body.strip()):
                    raise ValueError
            except (ValueError, TypeError, KeyError, yaml.YAMLError):
                yield f"{name} metadados Agent Skills inválidos"
        fence = None
        for number, line in enumerate(document.splitlines(), 1):
            delimiter = re.match(r"^\s*(`{3,}|~{3,})", line)
            if delimiter:
                if fence is None:
                    fence = delimiter[1]
                elif delimiter[1].startswith(fence):
                    fence = None
                continue
            if fence:
                continue
            for match in LINK.finditer(line):
                target = urlsplit(match[1] or match[2])
                if not target.path or target.scheme or target.netloc:
                    continue
                dest = (path.parent / unquote(target.path)).resolve()
                if not dest.is_relative_to(root) or not dest.exists():
                    yield f"{name}:{number} destino local inválido"
        if fence:
            yield f"{name} bloco Markdown aberto"


if __name__ == "__main__":
    findings = list(check(ROOT))
    for finding in findings:
        print(finding, file=sys.stderr)
    print(f"{len(findings)} achado(s) nos arquivos do repositório.")
    sys.exit(bool(findings))
