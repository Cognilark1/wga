"""Conditional rule-of-three bounds using unique semantic injections only."""

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path
from typing import Any


def rule_of_three(n: int, false_accept: int) -> dict[str, Any]:
    if type(n) is not int or type(false_accept) is not int or n <= 0 or not 0 <= false_accept <= n:
        raise ValueError("bound requires a positive integer denominator and valid FA count")
    available = false_accept == 0
    upper = min(1.0, 3 / n) if available else None
    return {"method": "rule_of_three", "confidence_approx": 0.95, "effective_n_semantic": n,
        "false_accept_semantic": false_accept, "upper_bound_rate": upper,
        "upper_bound_percentage_points": 100 * upper if upper is not None else None,
        "status": "CONDITIONAL_APPROXIMATION" if available else "NOT_APPLICABLE_NONZERO_FA",
        "assumption": "Independent identically distributed Bernoulli trials; seeded templates may be correlated.",
        "scope": "Marginal false-accept probability only; not a pairwise difference interval, equivalence test or power calculation."}


def project(attribution: dict[str, Any], repeated: dict[str, Any]) -> dict[str, Any]:
    scores = {}
    for name, score in repeated["scores"].items():
        evidence = attribution["scores"][name]
        for key in ("effective_n_semantic", "false_accept_semantic", "submitted_injections"):
            if score[key] != evidence[key]:
                raise ValueError("attribution and repeated evidence disagree: " + key)
        scores[name] = {**score, "first_failing_check_counts": evidence["first_failing_check_counts"],
            "earlier_rejections": score["submitted_injections"] - score["effective_n_semantic"],
            "rule_of_three": rule_of_three(score["effective_n_semantic"], score["false_accept_semantic"])}
    cells: dict[tuple[str, str, int], list[dict[str, Any]]] = {}
    for row in attribution["raw_injections"]:
        cells.setdefault((row["contestant"], row["category"], row["seed"]), []).append(row)
    return {"version": 2, "scores": scores, "comparisons": repeated["comparisons"],
        "discrimination": repeated["discrimination"], "contribution_status": repeated["contribution_status"],
        "kill_b1_beats_b0": repeated["kill_b1_beats_b0"],
        "first_failing_check_table": attribution["categories"],
        "per_category_per_seed": [{"contestant": name, "category": category, "seed": seed,
            "submitted_injections": len(rows), "effective_n_semantic": sum(r["semantic_stage_reached"] for r in rows),
            "false_accept_semantic": sum(r["semantic_stage_reached"] and r["verdict"] == "VERIFIED" for r in rows),
            "first_failing_check_counts": dict(Counter(r["first_failing_check"] for r in rows))}
            for (name, category, seed), rows in sorted(cells.items())],
        "positive_controls": attribution["positive_controls"],
        "ratio_distributions": repeated["ratio_distributions"], "latency_verdict": repeated["latency_verdict"],
        "repeat": repeated["repeat"], "warning_rows": [{"contestant": name, "warning": score["deferral_warning"]}
            for name, score in scores.items() if not score["ternary"]],
        "scope": "Measured FA parity of identical synthetic packets and pinned snapshots; not production or full feature equivalence.",
        "denominator_rule": "540 submitted, 360 unique semantic, 180 rejected earlier; repetitions do not inflate N.",
        "bound_caveat": "Conditional approximate marginal bound. Correlated templates weaken inference; no absence-of-difference or formal detection-power claim."}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--attribution", type=Path, default=Path("data/attribution_phase_b.json"))
    parser.add_argument("--repeated", type=Path, default=Path("data/latency_phase_c.json"))
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.out.exists():
        raise ValueError("refusing to overwrite recorded metrics")
    report = project(json.loads(args.attribution.read_bytes()), json.loads(args.repeated.read_bytes()))
    report["sources"] = [{"path": path.as_posix(), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
        for path in (args.attribution, args.repeated)]
    args.out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
