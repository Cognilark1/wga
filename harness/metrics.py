"""Capability-aware metrics; historical reports are projected, never overwritten."""

import argparse
import json
import statistics
from pathlib import Path
from typing import Any

from wga.witness.hash import digest

CAPABILITIES = {"B0 wga": (True, True), "B1 opa_bound_log": (True, True), "B2 aat_shape": (False, False)}


def rates(decisions: list[str], ternary: bool) -> dict[str, Any]:
    if not decisions or any(d not in ("ADMIT", "DEFER", "DENY") for d in decisions):
        raise ValueError("rate denominator is empty or a decision is unknown")
    if not ternary and "DEFER" in decisions:
        raise ValueError("binary contestant cannot natively emit DEFER")
    n = len(decisions)
    return {"admit_rate": decisions.count("ADMIT") / n, "deny_rate": decisions.count("DENY") / n,
        "deferral_rate": decisions.count("DEFER") / n if ternary else None,
        "observed_defer_fraction": decisions.count("DEFER") / n, "ternary": ternary,
        "rate_denominator": n,
        "deferral_warning": None if ternary else "not_ternary: structural zero; deferral_rate is not comparable"}


def costs(values: list[float | None], has_cost_model: bool) -> dict[str, Any]:
    known = [v for v in values if v is not None] if has_cost_model else []
    return {"has_cost_model": has_cost_model,
        "median_usd": statistics.median(known) if known and len(known) == len(values) else None,
        "known_usd_median": statistics.median(known) if known else None, "usd_known_count": len(known),
        "usd_reason": "no_cost_model" if not has_cost_model else "unknown_prices" if len(known) != len(values) else "synthetic_scenario"}


def project(report: dict[str, Any]) -> dict[str, Any]:
    result: dict[str, Any] = {"scores": {}, "comparisons": report["comparisons"],
        "projection_source_digest": digest(report), "scope": "Corrected metrics projected from frozen raw data; no timing rerun."}
    for name, score in report["scores"].items():
        ternary, model = CAPABILITIES[name]
        if "raw_originals" in report:
            raw = report["raw_originals"][name]
        else:
            # Semantic controls are identical ADMIT records, not native traffic.
            # Their rate denominator must not be mistaken for deployment behavior.
            raw = [{"decision": v["original"]["record"]["action_detail"]["wga_ext"]["decision"],
                "usd": v["original_snapshot"]["costs"]["execution_micro_usd"] / 1e6}
                for v in report["vectors"]]
            result["rate_scope"] = "Original semantic ADMIT controls only; native traffic rates are in tournament_rules21.json."
        result["scores"][name] = {**score, **rates([r["decision"] for r in raw], ternary), **costs([r["usd"] for r in raw], model)}
    result["warning_rows"] = [{"contestant": name, "warning": s["deferral_warning"]}
        for name, s in result["scores"].items() if not s["ternary"]]
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    report = project(json.loads(args.input.read_text(encoding="utf-8")))
    args.out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(report, indent=2))
