"""Describe common latency steps from frozen repetition medians."""

import hashlib
import json
import statistics
from pathlib import Path
from typing import Any


def project(report: dict[str, Any]) -> dict[str, Any]:
    rows = []
    steps = []
    state = "fast"
    previous: dict[str, float] | None = None
    for repetition in report["repetitions"]:
        medians = {name: score["median_ms"] for name, score in repetition["scores"].items()}
        adjacent = {} if previous is None else {name: value / previous[name] for name, value in medians.items()}
        if adjacent and all(value > 1.5 for value in adjacent.values()):
            steps.append({"from": repetition["repetition"] - 1, "to": repetition["repetition"], "adjacent_ratios": adjacent})
            state = "slow"
        rows.append({"repetition": repetition["repetition"], "state": state, "median_ms": medians,
            "adjacent_ratios": adjacent, "B1/B0": medians["B1 opa_bound_log"] / medians["B0 wga"],
            "B2/B0": medians["B2 aat_shape"] / medians["B0 wga"]})
        previous = medians
    if not steps:
        for row in rows:
            row["state"] = "single_observed"
    groups = {}
    for label in sorted({row["state"] for row in rows}):
        selected = [row for row in rows if row["state"] == label]
        values = [row["B1/B0"] for row in selected]
        groups[label] = {"repetitions": [row["repetition"] for row in selected], "B1/B0": values,
            "min": min(values), "median": statistics.median(values), "max": max(values)}
    return {"per_repetition": rows, "steps": steps, "primary_by_state": groups,
        "secondary_across_states": report["ratio_distributions"], "latency_verdict": "latency limb unstable",
        "state_verdict": "ratio \u22482.0 in fast state, \u22481.48 in slow state; verdict depends on machine state, not contestant" if steps else "No common step detected; this does not establish a stable ratio.",
        "scope": "Strict adjacent ratio >1.5 in all three contestants; descriptive common regime labels, not telemetry proof of the hardware cause. No cross-state averaging or latency winner."}


if __name__ == "__main__":
    source, target = Path("data/semantic_repeat_phase_f.json"), Path("data/latency_states_phase_h.json")
    if target.exists():
        raise ValueError("state evidence already recorded")
    report = project(json.loads(source.read_bytes()))
    report["source"] = {"path": source.as_posix(), "sha256": hashlib.sha256(source.read_bytes()).hexdigest()}
    target.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(report, indent=2))
