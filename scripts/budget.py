#!/usr/bin/env python3
"""Avalia um retrato acumulado de consumo da tarefa."""
import argparse
import json

# Values are an adjustable experiment. Input includes cache; output includes reasoning
# when the provider reports them as subsets. Normalize upstream before calling.
BUDGETS = {"FAST": (4000, 30000), "STANDARD": (12000, 100000), "FULL": (25000, 300000)}
OPERATIONS = ("researches", "tool_calls", "retries", "scope_expansions")


def execution_budget(args):
    operations = {}
    reasons = []
    for name in OPERATIONS:
        used, limit = getattr(args, name), getattr(args, name + "_limit")
        if (used is None) != (limit is None):
            raise ValueError(f"Informe consumo e limite juntos: {name}.")
        if used is not None:
            if used < 0 or limit <= 0:
                raise ValueError("Operações requerem consumo não negativo e limite positivo.")
            operations[name] = {"used": used, "limit": limit}
            if 5 * used >= 4 * limit:
                reasons.append(name)
    remaining, capacity = args.quota_remaining, args.quota_limit
    if (remaining is None) != (capacity is None):
        raise ValueError("Informe saldo e capacidade da franquia juntos.")
    if remaining is not None:
        if capacity <= 0 or not 0 <= remaining <= capacity:
            raise ValueError("Franquia requer capacidade positiva e saldo entre zero e capacidade.")
        if 5 * remaining <= capacity:
            reasons.append("quota")
    return {"operations": operations,
            "quota": {"remaining": remaining, "limit": capacity},
            "max_units": 1 if remaining is None else None,
            "review_reasons": reasons}


def evaluate(args):
    initial, total = BUDGETS[args.mode]
    limit = args.limit if args.limit is not None else total
    initial = args.initial_limit if args.initial_limit is not None else initial
    counts = {"input": args.input, "output": args.output,
              "reasoning": args.reasoning, "cache": args.cache}
    if min(initial, limit) <= 0 or any(n < 0 for n in [*counts.values(), args.context] if n is not None):
        raise ValueError("Limites devem ser positivos e contadores não negativos.")
    if args.source == "unavailable":
        if any(n is not None for n in counts.values()):
            raise ValueError("Uso indisponível requer contadores ausentes.")
        used = None
    else:
        if args.input is None or args.output is None:
            raise ValueError("Informe contadores acumulados de entrada e saída.")
        for subset, parent in (("cache", "input"), ("reasoning", "output")):
            if counts[subset] is not None and counts[subset] > counts[parent]:
                raise ValueError("Normalize os contadores inclusivos antes da avaliação.")
        used = args.input + args.output
    action = "collect_usage" if used is None else "continue"
    if used is not None and 5 * used >= 4 * limit:
        action = "checkpoint_and_review"
    execution = execution_budget(args)
    if execution["review_reasons"]:
        action = "checkpoint_and_review"
    return {"mode": args.mode, "source": args.source, "counters": counts,
            "initial_budget": initial, "initial_context": args.context, "task_budget": limit,
            "initial_exceeded": args.context > initial if args.context is not None else None,
            "accumulated": used, "action": action, "enforced": False,
            "execution": execution}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=BUDGETS)
    parser.add_argument("--source", choices=["measured", "estimated", "unavailable"], required=True)
    for name in ("context", "initial-limit", "limit", "input", "output", "reasoning", "cache"):
        parser.add_argument("--" + name, type=int)
    for name in OPERATIONS:
        option = name.replace("_", "-")
        parser.add_argument("--" + option, type=int)
        parser.add_argument("--" + option + "-limit", type=int)
    parser.add_argument("--quota-remaining", type=int)
    parser.add_argument("--quota-limit", type=int)
    try:
        print(json.dumps(evaluate(parser.parse_args()), sort_keys=True))
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
