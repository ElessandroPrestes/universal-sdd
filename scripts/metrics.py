#!/usr/bin/env python3
"""Aggregate one evaluation cohort from a JSON array of completed task records."""
import argparse
import json
import math
from pathlib import Path
from statistics import median

# Numerators and denominators must be observations from the same set of tasks.
RATIOS = {
    "context_reuse_rate": ("reused", "eligible_reads"),
    "duplicate_read_rate": ("duplicates", "reads"),
    "cache_hit_rate": ("cached_input", "cache_eligible_input"),
    "first_pass_success_rate": ("first_pass", "submitted"),
    "rework_rate": ("returned", "submitted"),
    "quality_gate_success_rate": ("gate_passes", "gate_runs"),
}


def summarize(rows):
    if not isinstance(rows, list) or not all(isinstance(row, dict) for row in rows):
        raise ValueError("Esperada lista JSON de tarefas.")
    ids = [row.get("task") for row in rows]
    if not all(isinstance(i, str) and i.strip() for i in ids) or len(set(ids)) != len(ids):
        raise ValueError("Identificador de tarefa ausente ou duplicado.")

    def numbers(key):
        values = [r.get(key) for r in rows]
        for value in values:
            if value is not None and (type(value) not in (int, float) or not math.isfinite(value) or value < 0):
                raise ValueError(f"Contador inválido: {key}")
        return values

    report = {"tasks": len(rows)}
    for metric, (numerator, denominator) in RATIOS.items():
        pairs = [(n, d) for n, d in zip(numbers(numerator), numbers(denominator))
                 if n is not None and d is not None]
        if any(n > d for n, d in pairs):
            raise ValueError(f"Numerador maior que população: {metric}")
        total = sum(d for _, d in pairs)
        report[metric] = {"value": sum(n for n, _ in pairs) / total if total else None,
                          "denominator": total, "covered_tasks": len(pairs)}
    for key in ("tokens", "cost", "human_interventions", "lead_hours"):
        values = [n for n in numbers(key) if n is not None]
        value = None
        if values:
            value = median(values) if key == "lead_hours" else sum(values) / len(values)
        report[key + "_per_task"] = {"value": value, "covered_tasks": len(values)}
    prs = {r["accepted_pr"] for r in rows if r.get("accepted_pr")}
    complete = rows and all("accepted_pr" in r and r.get("tokens") is not None for r in rows)
    report["tokens_per_accepted_pr"] = {
        "value": sum(r["tokens"] for r in rows) / len(prs) if complete and prs else None,
        "accepted_prs": len(prs)}
    releases = {}
    for row in rows:
        if row.get("observed_release") is not None:
            regression = row.get("regression")
            release = row["observed_release"]
            if type(regression) is not bool or releases.get(release, regression) != regression:
                raise ValueError("Resultado de observação ausente ou divergente.")
            releases[release] = regression
    report["regression_rate"] = {"value": sum(releases.values()) / len(releases) if releases else None,
                                 "observed_releases": len(releases)}
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cohort", type=Path)
    parser.add_argument("--source", choices=["measured", "estimated", "fixture"], required=True)
    args = parser.parse_args()
    try:
        report = summarize(json.loads(args.cohort.read_text()))
        print(json.dumps({"source": args.source, **report}, indent=2, allow_nan=False))
    except (ValueError, OSError, TypeError) as exc:
        parser.error(str(exc))
