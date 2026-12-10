#!/usr/bin/env python3
"""Índice local de navegação e validação de checkpoints. Biblioteca padrão + Git."""
import argparse
import hashlib
import json
import os
import re
import stat
import subprocess
import sys
import tempfile
from pathlib import Path

STATE = ".sdd-local"
VERSION = 1
TEXT_EXTENSIONS = set("""
.c .cc .cpp .cs .css .csv .dart .ex .exs .go .graphql .h .hpp .html .java
.js .json .jsx .kt .kts .lua .md .mjs .php .proto .py .rb .rs .rst .scala
.sh .sql .swift .toml .ts .tsx .txt .vue .xml .yaml .yml .lock .mod .sum
""".split())
DEPENDENCIES = set("""
cargo.toml cargo.lock composer.json composer.lock gemfile gemfile.lock go.mod
go.sum package.json package-lock.json pnpm-lock.yaml poetry.lock pyproject.toml
requirements.txt yarn.lock uv.lock pom.xml build.gradle build.gradle.kts
""".split())
SENSITIVE = re.compile(r"credential|password|secret|private[-_]?key|(^|[._-])token([._-]|$)", re.I)


def git(root, *args, optional=False):
    cmd = ["git", "-C", str(root), *args]
    result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    if result.returncode and not (optional and result.returncode == 1):
        raise ValueError(f"Falha ao consultar Git ({args[0]}).")
    return result.stdout


def digest(value):
    data = json.dumps(value, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(data).hexdigest()


def state_dir(root):
    path = root / STATE
    if path.is_symlink():
        raise ValueError("Diretório de estado é um link simbólico.")
    path.mkdir(mode=0o700, exist_ok=True)
    return path


def save(path, data):
    out = tempfile.NamedTemporaryFile(dir=path.parent, mode="w", encoding="utf8", delete=False)
    try:
        with out:
            json.dump(data, out, sort_keys=True, ensure_ascii=True)
            out.write("\n")
            out.flush()
            os.fsync(out.fileno())
        os.replace(out.name, path)
    finally:
        Path(out.name).unlink(missing_ok=True)


def load(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError("Arquivo de estado ausente ou inválido.")
    data = json.loads(path.read_text(encoding="utf8"))
    if data["version"] != VERSION or data["checksum"] != digest(data["payload"]):
        raise ValueError("Estado incompatível ou corrompido.")
    return data["payload"]


def store(path, payload):
    save(path, {"version": VERSION, "checksum": digest(payload), "payload": payload})


def eligible(name):
    path = Path(name)
    if path.is_absolute() or any(p.startswith(".") or SENSITIVE.search(p) for p in path.parts):
        return False
    return (path.suffix.lower() in TEXT_EXTENSIONS or path.name.lower() in DEPENDENCIES
            or path.name in {"Makefile", "Dockerfile", "LICENSE"})


def signature(st):
    return [st.st_dev, st.st_ino, st.st_mode, st.st_size, st.st_mtime_ns, st.st_ctime_ns]


def file_hash(path, before):
    checksum = hashlib.sha256()
    # Compare the opened object before reading, even if its path was replaced.
    fd = os.open(path, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0))
    with os.fdopen(fd, "rb") as stream:
        if signature(os.fstat(stream.fileno())) != before:
            raise ValueError("Arquivo substituído durante indexação. Repita a operação.")
        for block in iter(lambda: stream.read(65536), b""):
            if b"\x00" in block:
                return None
            checksum.update(block)
        if signature(os.fstat(stream.fileno())) != before:
            raise ValueError("Árvore alterada durante indexação. Repita a operação.")
    return checksum.hexdigest()


def inventory(root):
    head = git(root, "rev-parse", "--verify", "--quiet", "HEAD", optional=True).strip().decode()
    branch = os.fsdecode(git(root, "symbolic-ref", "--quiet", "HEAD", optional=True).rstrip(b"\n"))
    files = {}
    for row in git(root, "ls-files", "--stage", "-z").split(b"\0"):
        if row:
            meta, raw_name = row.split(b"\t", 1)
            mode, oid, stage = meta.decode().split()
            if stage != "0":
                raise ValueError("Index Git em conflito. Resolva antes de reutilizar contexto.")
            if mode in ("100644", "100755"):
                files[os.fsdecode(raw_name)] = [mode, oid]
    for name in git(root, "ls-files", "--others", "--exclude-standard", "-z").split(b"\0"):
        if name:
            files[os.fsdecode(name)] = None
    return head, branch, files


def module(name):
    parts = Path(name).parts
    return parts[0] if len(parts) > 1 else "."


def build(root, rebuild=False):
    path = state_dir(root) / "index.json"
    previous = {}
    if not rebuild:
        try:
            previous = load(path)
        except (OSError, ValueError, TypeError, KeyError):
            pass
    head, branch, files = inventory(root)
    same_branch = previous.get("branch") == branch
    previous_head = previous.get("head")
    compatible = same_branch and head == previous_head
    if same_branch and head and previous_head and not compatible:
        compatible = subprocess.run(["git", "-C", str(root), "merge-base", "--is-ancestor",
                                     previous_head, head], stderr=subprocess.DEVNULL).returncode == 0
    old_entries = previous.get("files", {}) if compatible else {}
    old_stats = previous.get("stats", {}) if compatible else {}
    entries, stats = {}, {}
    reads = reused = 0
    for name, staged in sorted(files.items()):
        if not eligible(name):
            continue
        target = root / name
        if target.is_symlink() or target.resolve() != target:
            continue
        try:
            st = target.lstat()
        except FileNotFoundError:
            if staged:
                entries[name] = {"index": staged, "worktree": None}
            continue
        if not stat.S_ISREG(st.st_mode):
            continue
        key = signature(st)
        if key == old_stats.get(name):
            content = old_entries.get(name, {}).get("worktree")
            reused += 1
        else:
            content = file_hash(target, key)
            reads += 1
        stats[name] = key
        if content is not None:
            entries[name] = {"index": staged, "worktree": content, "executable": bool(st.st_mode & 0o111)}
    if inventory(root) != (head, branch, files):
        raise ValueError("Git mudou durante indexação. Repita a operação.")
    changed = sorted(name for name in old_entries.keys() | entries.keys()
                     if entries.get(name) != old_entries.get(name))
    modules = sorted({module(name) for name in changed})
    # No language-specific dependency graph is assumed. Invalidate derived conclusions
    # across modules when dependency relationships could have changed.
    dependency_change = any(Path(name).name.lower() in DEPENDENCIES or
                            Path(name).suffix.lower() not in {".md", ".rst", ".txt"}
                            for name in changed)
    affected = sorted({module(name) for name in entries} | set(modules)) if dependency_change else modules
    payload = {"branch": branch, "head": head, "files": entries, "stats": stats}
    if previous != payload:
        store(path, payload)
    summary = {"mode": "incremental" if compatible else "rebuild", "head": head, "branch": branch,
               "reads": reads, "reused": reused, "changed": changed,
               "changed_modules": modules, "affected_modules": affected}
    return payload, summary


def task_file(root, task):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,95}", task):
        raise ValueError("Use um identificador local estável para o trabalho.")
    return state_dir(root) / f"checkpoint-{task}.json"


def snapshot(index):
    return digest({key: index[key] for key in ("branch", "head", "files")})


def checkpoint(root, args):
    path = task_file(root, args.task)
    index, _ = build(root)
    refs = {}
    for name in [args.record, *args.evidence, *args.watch]:
        if not index["files"].get(name, {}).get("worktree"):
            raise ValueError("Referência de checkpoint ausente ou fora do índice permitido.")
        refs[name] = index["files"][name]
    record = {"task": args.task, "record": args.record, "evidence": args.evidence,
              "head": index["head"], "branch": index["branch"],
              "refs": refs, "snapshot": snapshot(index)}
    store(path, record)
    return {"saved": args.task, "record": args.record, "references": len(refs)}


def resume(root, args):
    record = load(task_file(root, args.task))
    if record["task"] != args.task:
        raise ValueError("Identificador divergente no checkpoint.")
    index, _ = build(root)
    changed = sorted(p for p, original in record["refs"].items() if index["files"].get(p) != original)
    valid = snapshot(index) == record["snapshot"]
    return {"valid": valid and not changed, "task": args.task, "record": record["record"],
            "evidence": record["evidence"], "changed_references": changed,
            "branch_changed": index["branch"] != record["branch"],
            "head_changed": index["head"] != record["head"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="command", required=True)
    index = subs.add_parser("index")
    index.add_argument("--rebuild", action="store_true")
    index.add_argument("--module", help="Listar somente arquivos deste módulo (diretório de topo ou .).")
    check = subs.add_parser("checkpoint")
    check.add_argument("task")
    check.add_argument("--record", required=True)
    check.add_argument("--evidence", action="append", default=[])
    check.add_argument("--watch", action="append", default=[])
    subs.add_parser("resume").add_argument("task")
    args = parser.parse_args()
    try:
        root = Path(os.fsdecode(git(Path.cwd(), "rev-parse", "--show-toplevel").rstrip(b"\n"))).resolve()
        if args.command == "index":
            manifest, result = build(root, args.rebuild)
            if args.module:
                result["paths"] = sorted(p for p in manifest["files"] if module(p) == args.module)
                result["changed"] = [p for p in result["changed"] if module(p) == args.module]
        elif args.command == "checkpoint":
            result = checkpoint(root, args)
        else:
            result = resume(root, args)
        print(json.dumps(result, sort_keys=True))
        return 0 if result.get("valid", True) else 1
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"Contexto indisponível: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
