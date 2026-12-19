"""Isolate ordering effects on signed recorded packets, not a new tournament."""

import copy
import hashlib
import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

from harness.aat import verify_completeness
from harness.b2 import AatShape
from harness.common import authenticate, control_origin_appraisal, shared_binding
from wga.witness.hash import digest


def terminal(packet: dict[str, Any], snapshot: dict[str, Any], origin_first: bool) -> dict[str, Any]:
    binding = ("shared_closure_binding", lambda: shared_binding(packet, snapshot))
    origin = ("control_origin_appraisal", lambda: control_origin_appraisal(snapshot))
    completeness = ("completeness_binding", lambda: verify_completeness(packet, snapshot))
    checks: list[tuple[str, Callable[[], object]]] = [("authentication", lambda: authenticate(packet, snapshot))]
    checks.extend([origin, binding, completeness] if origin_first else [binding, completeness, origin])
    visited = []
    for name, check in checks:
        visited.append(name)
        try:
            check()
        except (ValueError, KeyError, TypeError, OverflowError):
            return {"terminal": "MISMATCH", "first_failing_check": name, "visited": visited}
    return {"terminal": "VERIFIED", "first_failing_check": None, "visited": visited}


def report(root: Path) -> dict[str, Any]:
    source = root / "data/semantic_tournament.json"
    vectors = json.loads(source.read_bytes())["vectors"]
    rows = []
    for category in ("S2_SET_TRUNCATE_RESIGN", "S4_ANCHOR_DECLARED_ONLY"):
        vector = next(v for v in vectors if v["category"] == category)
        packet, snapshot = vector["injection"], vector["post_snapshot"]
        original = vector["original"], vector["original_snapshot"]
        rows.append({"category": category, "seed": vector["seed"], "index": vector["index"],
            "packet_digest": digest(packet), "snapshot_digest": digest(snapshot),
            "origin_first": terminal(packet, snapshot, True),
            "completeness_first": terminal(packet, snapshot, False),
            "current_b2_terminal": AatShape().derive(packet, snapshot),
            "original_origin_first": terminal(*original, True)["terminal"],
            "original_completeness_first": terminal(*original, False)["terminal"]})
    truncated = next(v for v in vectors if v["category"] == "S2_SET_TRUNCATE_RESIGN")
    snapshot = copy.deepcopy(truncated["post_snapshot"])
    snapshot["anchor_control"] = {"actual_origin": "operator", "operator_origin": "operator"}
    diagnostic: dict[str, Any] = {"kind": "synthetic simultaneous binding and origin faults; outside tournament denominator",
        "origin_first": terminal(truncated["injection"], snapshot, True),
        "completeness_first": terminal(truncated["injection"], snapshot, False)}
    passed = all(r["origin_first"]["terminal"] == r["completeness_first"]["terminal"] == r["current_b2_terminal"] == "MISMATCH"
        and r["original_origin_first"] == r["original_completeness_first"] == "VERIFIED" for r in rows)
    passed = passed and diagnostic["origin_first"]["terminal"] == diagnostic["completeness_first"]["terminal"] == "MISMATCH" \
        and diagnostic["origin_first"]["first_failing_check"] != diagnostic["completeness_first"]["first_failing_check"]
    return {"source": "data/semantic_tournament.json", "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "sampled_injections": rows, "multi_fault_diagnostic": diagnostic, "gate": "PASS" if passed else "FAIL",
        "scope": "Ordering-only comparison on one signed recorded S2 and one S4 packet, with valid original controls. Current comparison predicates are held fixed. The synthetic multi-fault diagnostic changes attribution, not the terminal; none of these checks changes a tournament score."}


if __name__ == "__main__":
    result = report(Path.cwd())
    path = Path("data/terminal_invariance_phase_q.json")
    if path.exists():
        raise ValueError("ordering evidence already recorded")
    path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(result, indent=2))
    if result["gate"] != "PASS":
        raise SystemExit(1)
