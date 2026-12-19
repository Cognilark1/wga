"""Audit frozen vectors and record the first rejecting check, without edits."""

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

from harness.b0 import WgaCandidate
from harness.b1 import OpaBoundLog
from harness.b2 import AatShape
from harness.opa import Opa
from harness.tournament import Contestant
from wga.witness.hash import canonical

CHECKS = ("shared_closure_binding", "control_origin_appraisal", "semantic_rederivation")


def project(source: dict[str, Any], contestants: list[Contestant]) -> dict[str, Any]:
    rows = []
    controls = []
    for vector in source["vectors"]:
        for contender in contestants:
            original = contender.audit_report(vector["original"], vector["original_snapshot"])
            controls.append({"contestant": contender.name, "seed": vector["seed"],
                "category": vector["category"], "index": vector["index"], **original})
            audit = contender.audit_report(vector["injection"], vector["post_snapshot"])
            rows.append({"contestant": contender.name, "seed": vector["seed"],
                "category": vector["category"], "index": vector["index"], **audit})
    scores = {}
    categories = []
    positive_controls = []
    for contender in contestants:
        selected = [r for r in rows if r["contestant"] == contender.name]
        originals = [r for r in controls if r["contestant"] == contender.name]
        scores[contender.name] = {"submitted_injections": len(selected),
            "effective_n_semantic": sum(r["semantic_stage_reached"] for r in selected),
            "false_accept_semantic": sum(r["semantic_stage_reached"] and r["verdict"] == "VERIFIED" for r in selected),
            "false_accept_submitted": sum(r["verdict"] == "VERIFIED" for r in selected),
            "originals": len(originals), "original_verified": sum(r["verdict"] == "VERIFIED" for r in originals),
            "first_failing_check_counts": {check: sum(r["first_failing_check"] == check for r in selected) for check in CHECKS}}
        for category in sorted({r["category"] for r in selected}):
            group = [r for r in selected if r["category"] == category]
            categories.append({"contestant": contender.name, "category": category,
                "submitted": len(group), "effective_n_semantic": sum(r["semantic_stage_reached"] for r in group),
                "false_accept_semantic": sum(r["semantic_stage_reached"] and r["verdict"] == "VERIFIED" for r in group),
                "first_failing_check_counts": {check: sum(r["first_failing_check"] == check for r in group) for check in CHECKS}})
        # This signed S1 packet is a positive control for detecting a semantic fault.
        # Its original is VERIFIED; the altered verdict must reach replay first.
        vector = next(v for v in source["vectors"] if v["category"] == "S1_RESIGNED_VERDICT")
        audit = contender.audit_report(vector["injection"], vector["post_snapshot"])
        original = contender.audit_report(vector["original"], vector["original_snapshot"])
        passed = original["verdict"] == "VERIFIED" and audit["verdict"] == "MISMATCH" \
            and audit["first_failing_check"] == "semantic_rederivation" and audit["semantic_stage_reached"]
        positive_controls.append({"contestant": contender.name, "status": "PASS" if passed else "FAIL", **audit})
    notices = [r for r in categories if r["category"] in ("S2_SET_TRUNCATE_RESIGN", "S4_ANCHOR_DECLARED_ONLY")
        and r["effective_n_semantic"] != 0]
    return {"scores": scores, "categories": categories, "positive_controls": positive_controls,
        "unexpected_semantic_reach": notices, "raw_injections": rows, "raw_originals": controls,
        "discrimination": "FAIL/TIE", "contribution_status": "DOCUMENTED_EXTENSION_TO_OPA_BOUND_LOGS",
        "scope": "First-check attribution of frozen vectors; 540 submitted is not the semantic denominator."}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=Path("data/semantic_tournament.json"))
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.out.exists():
        raise ValueError("refusing to overwrite recorded attribution")
    source = json.loads(args.source.read_bytes())
    with Opa(Path.cwd()) as opa:
        contestants: list[Contestant] = [WgaCandidate(), OpaBoundLog(opa), AatShape()]
        report = project(source, contestants)
    report["source_path"] = args.source.as_posix()
    report["source_sha256"] = hashlib.sha256(args.source.read_bytes()).hexdigest()
    args.out.write_bytes(canonical(report) + b"\n")
    print(json.dumps({k: v for k, v in report.items() if not k.startswith("raw_")}, indent=2))
    if any(c["status"] != "PASS" for c in report["positive_controls"]) \
            or any(s["original_verified"] != s["originals"] for s in report["scores"].values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
