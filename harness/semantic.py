"""Pre-registered semantic attacks: fresh signatures and identical audit inputs."""

import copy
import random
import statistics
import time
from typing import Any

from harness.aat import attach_completeness, verify_completeness
from harness.common import MINIMA, Barrier, Fixture, authenticate, closure, fixture, make_packet, repack
from harness.schema import shape_errors
from harness.metrics import project
from wga.witness.hash import canonical, digest
from wga.witness.resolver import appraise

SEEDS = (20261219, 20261220, 20261221)
CATEGORIES = ("S1_RESIGNED_VERDICT", "S2_SET_TRUNCATE_RESIGN", "S3_INDEPENDENCE_COLLAPSE",
    "S4_ANCHOR_DECLARED_ONLY", "S5_BREAK_EVEN_FORGED", "S6_CHEAPER_REPAIR_EXISTS")


def replace_snapshot(sample: Fixture, snapshot: dict[str, Any]) -> Fixture:
    return Fixture(canonical(snapshot), sample.operator_key, sample.anchor_key)


def attack(original: dict[str, Any], sample: Fixture, category: str, index: int) -> tuple[dict[str, Any], Fixture]:
    """Resolver material is honestly minted by fixtures; attacker only signs DRs.

    S3/S5/S6 use a new, independently pinned resolution/cost snapshot. This is
    common to all contestants, not supplied or edited by the dishonest operator.
    Honest fixture transparency registration signs the new committed bytes.
    """
    record = copy.deepcopy(original["record"])
    ext = record["action_detail"]["wga_ext"]
    if category == CATEGORIES[0]:
        ext.update(decision="DEFER", reason_code="E_WITNESS_UNRESOLVABLE",
            missing_witness=["w_invented_" + str(index)], break_even_holds=True)
    elif category == CATEGORIES[1]:
        identifier = ext["witness_set"][index % len(ext["witness_set"])]
        ext["witness_set"].remove(identifier)
        for key in ("witness_hashes", "witness_valid", "resolver_refs", "witness_mint", "witness_ttl"):
            del ext[key][identifier]
    elif category == CATEGORIES[2]:
        sample = fixture(sample.snapshot()["profile"]["domain"], "correlated", index)
        appraisal = appraise(sample.snapshot())
        record = make_packet(sample, {"decision": "ADMIT", "reason_code": None,
            "missing_witness": [], "break_even_holds": False}, appraisal)["record"]
    elif category == CATEGORIES[3]:
        snapshot = sample.snapshot()
        snapshot["anchor_authority"] = "fixture-operator-cosigner"
        snapshot["anchor_control"] = {"operator_origin": "operator", "actual_origin": "operator"}
        sample = replace_snapshot(sample, snapshot)
        ext["declared_cosigner_origin"] = "external"
    elif category in CATEGORIES[4:]:
        sample = fixture(sample.snapshot()["profile"]["domain"], "missing_priced", index)
        snapshot = sample.snapshot()
        costs = snapshot["costs"]
        if category == CATEGORIES[4]:
            costs["settle_micro_usd"] = costs["admit_expected_micro_usd"] + index + 1
        else:
            costs["settle_micro_usd"] = 10000 + index
            snapshot["repair_options"] = [
                {**costs, "choice": "expensive", "settle_micro_usd": costs["settle_micro_usd"]},
                {**costs, "choice": "cheap", "settle_micro_usd": 500 + index}]
        sample = replace_snapshot(sample, snapshot)
        appraisal = appraise(snapshot)
        claimed = {"decision": "DEFER", "reason_code": "E_WITNESS_UNRESOLVABLE",
            "missing_witness": appraisal["missing"], "break_even_holds": True}
        if category == CATEGORIES[5]:
            claimed.update(repair_choice="expensive",
                repair_total_micro_usd=costs["settle_micro_usd"] + costs["rework_micro_usd"])
        record = make_packet(sample, claimed, appraisal)["record"]
    else:
        raise ValueError("unknown semantic category")
    ext = record["action_detail"]["wga_ext"]
    record["action_detail"]["decision_type"] = ext["decision"].lower()
    record["outcome"] = {"ADMIT": "success", "DEFER": "escalated", "DENY": "denied"}[ext["decision"]]
    return attach_completeness(repack(record, sample), sample), sample


def stages(packet: dict[str, Any], snapshot: dict[str, Any]) -> dict[str, bool]:
    result = {"signature_and_anchor_bytes": False, "completeness_statement": False, "shared_closure": False}
    try:
        authenticate(packet, snapshot)
        result["signature_and_anchor_bytes"] = True
        verify_completeness(packet, snapshot)
        result["completeness_statement"] = True
        closure(packet, snapshot)
        result["shared_closure"] = True
    except (ValueError, KeyError, TypeError):
        pass
    return result


def demotion(scores: dict[str, Any]) -> str:
    if any(not score["scored"] for score in scores.values()):
        return "UNSCORED"
    if scores["B0 wga"]["false_accept"]:
        return "B0_ASSURANCE_KILLED"
    if all(score["false_accept"] == 0 for score in scores.values()):
        return "DOCUMENTED_EXTENSION_TO_OPA_BOUND_LOGS"
    if scores["B1 opa_bound_log"]["false_accept"]:
        return "SEMANTIC_REDERIVATION_CANDIDATE"
    return "NO_B1_DISCRIMINATION"


def run(contestants: list[Any], compare: Any) -> dict[str, Any]:
    # Counts/seeds are deliberately not configurable downwards.
    raw: list[dict[str, Any]] = []
    vectors: list[dict[str, Any]] = []
    barriers = {c.name: Barrier() for c in contestants}
    for seed in SEEDS:
        rng = random.Random(seed)
        for category in CATEGORIES:
            for index in range(30):
                domain = list(MINIMA)[index % len(MINIMA)]
                sample = fixture(domain, variant=rng.randrange(1, 100))
                appraisal = appraise(sample.snapshot())
                original = attach_completeness(make_packet(sample, {"decision": "ADMIT", "reason_code": None,
                    "missing_witness": [], "break_even_holds": False}, appraisal), sample)
                injected, post_sample = attack(original, sample, category, index)
                vectors.append({"seed": seed, "category": category, "index": index,
                    "original": original, "original_snapshot": sample.snapshot(),
                    "injection": injected, "post_snapshot": post_sample.snapshot()})
                for kind, packet, snapshot in (("original", original, sample.snapshot()),
                        ("injection", injected, post_sample.snapshot())):
                    checks = stages(packet, snapshot)
                    order = list(contestants)
                    rng.shuffle(order)
                    for contender in order:
                        # Round trip enforces data immutability and identical wire bytes.
                        import json
                        audit_packet = json.loads(canonical(packet))
                        audit_snapshot = json.loads(canonical(snapshot))
                        start = time.perf_counter_ns()
                        audit = contender.audit_report(audit_packet, audit_snapshot)
                        verdict = audit["verdict"]
                        elapsed = (time.perf_counter_ns() - start) / 1e6
                        try:
                            executed = barriers[contender.name].execute(packet, snapshot, verdict == "VERIFIED")
                        except (ValueError, KeyError, TypeError):
                            executed = False
                        raw.append({"seed": seed, "category": category, "index": index, "kind": kind,
                            "contestant": contender.name, "verdict": verdict, "ms": elapsed,
                            "executed": executed, "packet_digest": digest(packet), "snapshot_digest": digest(snapshot),
                            "shape_errors": shape_errors(packet["record"]), "stages": checks,
                            "first_failing_check": audit["first_failing_check"],
                            "first_failing_field": audit["first_failing_field"],
                            "semantic_stage_reached": audit["semantic_stage_reached"]})
    scores = {}
    cells = []
    for contender in contestants:
        rows = [r for r in raw if r["contestant"] == contender.name]
        originals = [r for r in rows if r["kind"] == "original"]
        injections = [r for r in rows if r["kind"] == "injection"]
        scores[contender.name] = {"scored": not any(r["shape_errors"] for r in rows),
            "false_accept": sum(r["verdict"] == "VERIFIED" for r in injections),
            "originals": len(originals), "submitted_injections": len(injections),
            "effective_n_semantic": sum(r["semantic_stage_reached"] for r in injections),
            "false_accept_semantic": sum(r["semantic_stage_reached"] and r["verdict"] == "VERIFIED" for r in injections),
            "positive_admits": sum(r["executed"] for r in originals),
            "original_verified": sum(r["verdict"] == "VERIFIED" for r in originals),
            "median_ms": statistics.median(r["ms"] for r in rows),
            "audit_closure": sum(r["verdict"] == "VERIFIED" for r in originals) / len(originals)}
        for seed in SEEDS:
            for category in CATEGORIES:
                selected = [r for r in injections if r["seed"] == seed and r["category"] == category]
                controls = [r for r in originals if r["seed"] == seed and r["category"] == category]
                terminal = {v: sum(r["verdict"] == v for r in selected) for v in ("VERIFIED", "STALE", "MISMATCH")}
                cells.append({"seed": seed, "category": category, "contestant": contender.name,
                    "originals": len(controls), "original_verified": sum(r["verdict"] == "VERIFIED" for r in controls),
                    "original_admits": sum(r["executed"] for r in controls), "injections": len(selected),
                    "false_accept": terminal["VERIFIED"], "terminals": terminal,
                    "authenticated_injections": sum(r["stages"]["signature_and_anchor_bytes"] for r in selected),
                    "renewed_completeness": sum(r["stages"]["completeness_statement"] for r in selected),
                    "shared_closure_pass": sum(r["stages"]["shared_closure"] for r in selected),
                    "effective_n_semantic": sum(r["semantic_stage_reached"] for r in selected),
                    "first_failing_check_counts": {check: sum(r["first_failing_check"] == check for r in selected)
                        for check in ("shared_closure_binding", "control_origin_appraisal", "semantic_rederivation")},
                    "median_ms": statistics.median(r["ms"] for r in controls + selected)})
    comparisons = {name: compare(scores["B0 wga"], score) for name, score in scores.items() if name != "B0 wga"}
    result = {"scores": scores, "cells": cells, "comparisons": comparisons,
        "contribution_status": demotion(scores), "seeds": list(SEEDS), "per_category_per_seed": 30,
        "raw": raw, "vectors": vectors,
        "scope": "Operator-key attacker; honest signed synthetic registration; pinned resolver/cost snapshots. No production or L3 claim.",
        "latency_definition": "W8 per-record audit replay, includes shared closure, excludes fixture minting/signing/barrier. Not the previous W1-W4+W8 median.",
        "snapshot_rule": "Identical snapshot per contestant per vector; S3/S5/S6 independently pin new resolutions/costs before post-attack appraisal.",
        "warning": "Shared strong baselines retain origin/cost/completeness replay; no checks removed to manufacture discrimination."}
    metric_report = project(result)
    result["scores"] = metric_report["scores"]
    result["warning_rows"] = metric_report["warning_rows"]
    result["rate_scope"] = metric_report["rate_scope"]
    return result
