"""One signed control per real comparison site; no tournament rerun."""

import copy
import hashlib
import json
import uuid
from pathlib import Path
from typing import Any
from unittest.mock import patch

from harness.aat import attach_completeness
from harness.b0 import WgaCandidate
from harness.b1 import OpaBoundLog
from harness.b2 import AatShape
from harness.common import comparison_at, fixture, repack, settlement
from harness.opa import Opa
from harness.semantic import replace_snapshot
from harness.tournament import Contestant
from wga.witness.hash import sign


def changed(value: Any) -> Any:
    if value is None:
        return "different"
    if type(value) is bool:
        return not value
    if isinstance(value, str):
        return "0" * 64 if len(value) == 64 else value + "-different"
    if isinstance(value, (int, float)):
        return value + 1
    if isinstance(value, list):
        return [*value, "different"]
    if isinstance(value, dict):
        result = copy.deepcopy(value)
        key = next(iter(result))
        result[key] = changed(result[key])
        return result
    raise ValueError("no mutation for value")


def control(site: dict[str, Any]) -> dict[str, Any]:
    field = site["field"]
    sample = fixture("voice", "missing_priced" if field.startswith("repair_") else "valid")
    if field.startswith("repair_"):
        snapshot = sample.snapshot()
        snapshot["repair_options"] = [{**snapshot["costs"], "choice": "cheap"},
            {**snapshot["costs"], "choice": "expensive", "settle_micro_usd": 2000}]
        sample = replace_snapshot(sample, snapshot)
    original = attach_completeness(WgaCandidate().create(sample), sample)
    record = copy.deepcopy(original["record"])
    ext = record["action_detail"]["wga_ext"]
    if site["stage"] == "semantic_rederivation":
        if field == "decision":
            ext[field] = "DENY"
            record["outcome"] = "denied"
            record["action_detail"]["decision_type"] = "deny"
        elif field == "reason_code":
            ext[field] = "E_WITNESS_INVALID"
        elif field == "repair_choice":
            ext[field] = "expensive"
            ext["settle_cost"] = settlement(sample.snapshot()["repair_options"][1])
        else:
            ext[field] = changed(ext[field])
    elif field == "actual_origin":
        snapshot = sample.snapshot()
        snapshot["anchor_control"] = {"actual_origin": "operator", "operator_origin": "operator"}
        sample = replace_snapshot(sample, snapshot)
    elif field.startswith("anchor.") or field.startswith("completeness."):
        pass  # These signed artifacts are edited after the DR has been re-packed.
    elif field in ("parent_record_id", "prev_hash", "action_type", "record_phase", "outcome"):
        record[field] = {"parent_record_id": str(uuid.uuid4()), "prev_hash": "0" * 64,
            "action_type": "tool_call", "record_phase": "post_execution", "outcome": "denied"}[field]
    else:
        ext[field] = changed(ext[field])
    packet = attach_completeness(repack(record, sample), sample)
    if field.startswith("anchor."):
        key = field.split(".", 1)[1]
        packet["anchor"][key] = changed(packet["anchor"][key])
        packet["anchor"] = sign(packet["anchor"], sample.anchor_key)
    elif field.startswith("completeness."):
        key = field.split(".", 1)[1]
        if key == "detail":
            packet["completeness"]["action_detail"]["record_count"] = 2
        elif key in ("session_id", "parent_record_id"):
            packet["completeness"][key] = str(uuid.uuid4())
        else:
            packet["completeness"][key] = changed(packet["completeness"][key])
        packet["completeness"] = sign(packet["completeness"], sample.operator_key)
    return {"site": site["site"], "original": original, "original_snapshot": sample.snapshot() if field != "actual_origin" else fixture_snapshot(original, sample),
        "packet": packet, "snapshot": sample.snapshot()}


def fixture_snapshot(original: dict[str, Any], sample: Any) -> dict[str, Any]:
    snapshot: dict[str, Any] = sample.snapshot()
    snapshot.pop("anchor_control", None)
    return snapshot


def audit(contender: Contestant, packet: dict[str, Any], snapshot: dict[str, Any], mutant: str | None = None) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    trace: list[dict[str, Any]] = []
    def checked(site: str, observed: Any, expected: Any, relation: str = "canonical") -> bool:
        result = True if site == mutant else comparison_at(site, observed, expected, relation)
        trace.append({"site": site, "accepted": result})
        return result
    with patch("harness.common.comparison_at", side_effect=checked):
        report = contender.audit_report(packet, snapshot)
    return report, trace


def run(catalog: dict[str, Any], contestants: list[Contestant]) -> dict[str, Any]:
    rows = []
    raw = []
    for site in catalog["sites"]:
        value = control(site)
        raw.append(value)
        for contender in contestants:
            if contender.name not in site["applicable_to"]:
                rows.append({"site": site["site"], "stage": site["stage"], "contestant": contender.name, "status": "NOT_APPLICABLE"})
                continue
            original = contender.audit_report(value["original"], value["original_snapshot"])
            result, trace = audit(contender, value["packet"], value["snapshot"])
            first = next((r["site"] for r in trace if not r["accepted"]), None)
            passed = original["verdict"] == "VERIFIED" and result["verdict"] == "MISMATCH" \
                and result["first_failing_check"] == site["stage"] and first == site["site"]
            mutated, mutant_trace = audit(contender, value["packet"], value["snapshot"], site["site"])
            caught = passed and mutated["verdict"] == "VERIFIED"
            rows.append({"site": site["site"], "stage": site["stage"], "field": site["field"],
                "contestant": contender.name, "status": "PASS" if passed else "FAIL", "catchable": caught,
                "original_verified": original["verdict"] == "VERIFIED", "observed_first_site": first,
                "audit": result, "trace": trace, "mutant_audit": mutated, "mutant_trace": mutant_trace,
                "mutated_control_status": "FAIL" if mutated["verdict"] == "VERIFIED" else "PASS"})
        print(json.dumps({"site": site["site"], "statuses": {r["contestant"]: r["status"] for r in rows if r["site"] == site["site"]}}), flush=True)
    coverage = {}
    for name, stages in catalog["denominators"].items():
        coverage[name] = {stage: {"covered": sum(r["status"] == "PASS" for r in rows if r["stage"] == stage and r["contestant"] == name),
            "total": total, "mutants_killed": sum(r.get("catchable", False) for r in rows if r["stage"] == stage and r["contestant"] == name)} for stage, total in stages.items()}
    failures = [r["site"] + ":" + r["contestant"] for r in rows if r["status"] != "NOT_APPLICABLE" and (r["status"] != "PASS" or not r["catchable"])]
    return {"positive_controls": rows, "coverage": coverage, "raw_controls": raw,
        "gate": "FAIL" if failures else "PASS", "uncatchable_sites": failures,
        "G_spec_mismatch": True, "tournament_rerun": False, "discrimination": "FAIL/TIE",
        "scope": "Binding controls pass authentication and earlier comparisons, then fail their binding comparison. Semantic controls pass complete binding. Mutation forces only one site to accept; no comparison is moved or fixed to kill a survivor."}


if __name__ == "__main__":
    out = Path("data/site_controls_phase_g2.json")
    if out.exists():
        raise ValueError("controls already recorded")
    catalog_path = Path("data/control_sites.json")
    with Opa(Path.cwd()) as engine:
        report = run(json.loads(catalog_path.read_bytes()), [WgaCandidate(), OpaBoundLog(engine), AatShape()])
    report["catalog_sha256"] = hashlib.sha256(catalog_path.read_bytes()).hexdigest()
    report["historical_single_control"] = json.loads(Path("data/attribution_phase_b.json").read_bytes())["positive_controls"]
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({k: v for k, v in report.items() if k not in ("raw_controls", "positive_controls")}, indent=2))
    if report["gate"] != "PASS":
        raise SystemExit(1)
