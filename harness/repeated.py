"""Fresh-process repeated audits and paired latency-limb stability."""

import hashlib
import json
import random
import statistics
import time
from pathlib import Path
from typing import Any

from harness.common import Barrier
from harness.metrics import project
from harness.schema import shape_errors
from wga.witness.hash import canonical, digest


def distribution(values: list[float]) -> dict[str, Any]:
    if not values or any(v <= 0 for v in values):
        raise ValueError("latency distribution must contain positive measurements")
    return {"values": values, "min": min(values), "median": statistics.median(values), "max": max(values)}


def ratio_distribution(values: list[float]) -> dict[str, Any]:
    result = distribution(values)
    result["crosses_2"] = min(values) <= 2.0 < max(values)
    result["limb"] = "latency limb unstable" if result["crosses_2"] else \
        "stable inside 2x" if max(values) <= 2.0 else "stable outside 2x"
    return result


def replay(source: dict[str, Any], contestants: list[Any], compare: Any, repetition: int) -> dict[str, Any]:
    rng = random.Random(20261219 + repetition)
    barriers = {c.name: Barrier() for c in contestants}
    first = source["vectors"][0]
    for contender in contestants:
        if contender.derive(first["original"], first["original_snapshot"]) != "VERIFIED":
            raise ValueError("warmup control failed")
    rows = []
    for vector in source["vectors"]:
        for kind, packet, snapshot in (("original", vector["original"], vector["original_snapshot"]),
                ("injection", vector["injection"], vector["post_snapshot"])):
            packet_digest, snapshot_digest = digest(packet), digest(snapshot)
            order = list(contestants)
            rng.shuffle(order)
            for position, contender in enumerate(order):
                copied = json.loads(canonical(packet))
                copied_snapshot = json.loads(canonical(snapshot))
                start = time.perf_counter_ns()
                audit = contender.audit_report(copied, copied_snapshot)
                elapsed = (time.perf_counter_ns() - start) / 1e6
                try:
                    executed = barriers[contender.name].execute(packet, snapshot, audit["verdict"] == "VERIFIED")
                except (ValueError, KeyError, TypeError):
                    executed = False
                rows.append({"repetition": repetition, "kind": kind, "contestant": contender.name,
                    "seed": vector["seed"], "category": vector["category"], "index": vector["index"],
                    "ms": elapsed, "order_position": position, "executed": executed,
                    "packet_digest": packet_digest, "snapshot_digest": snapshot_digest,
                    "shape_errors": shape_errors(packet["record"]), **audit})
    scores = {}
    cells = []
    for contender in contestants:
        selected = [r for r in rows if r["contestant"] == contender.name]
        original = [r for r in selected if r["kind"] == "original"]
        injected = [r for r in selected if r["kind"] == "injection"]
        scores[contender.name] = {"scored": not any(r["shape_errors"] for r in selected),
            "submitted_injections": len(injected),
            "effective_n_semantic": sum(r["semantic_stage_reached"] for r in injected),
            "false_accept": sum(r["verdict"] == "VERIFIED" for r in injected),
            "false_accept_semantic": sum(r["semantic_stage_reached"] and r["verdict"] == "VERIFIED" for r in injected),
            "originals": len(original), "original_verified": sum(r["verdict"] == "VERIFIED" for r in original),
            "positive_admits": sum(r["executed"] for r in original),
            "median_ms": statistics.median(r["ms"] for r in selected)}
        for category in sorted({r["category"] for r in injected}):
            group = [r for r in injected if r["category"] == category]
            cells.append({"category": category, "contestant": contender.name, "submitted": len(group),
                "effective_n_semantic": sum(r["semantic_stage_reached"] for r in group),
                "first_failing_check_counts": {check: sum(r["first_failing_check"] == check for r in group)
                    for check in ("shared_closure_binding", "control_origin_appraisal", "semantic_rederivation")}})
    comparisons = {name: compare(scores["B0 wga"], score) for name, score in scores.items() if name != "B0 wga"}
    metrics = project({"scores": scores, "comparisons": comparisons, "vectors": source["vectors"]})
    return {"repetition": repetition, "scores": metrics["scores"], "comparisons": comparisons,
        "categories": cells, "raw": rows, "warmups_per_contestant": 1,
        "scope": "W8 audit only; fixed vectors, interleaved order, fresh OPA process; warmup/startup/signing/barrier excluded."}


def historical_native(root: Path) -> list[dict[str, Any]]:
    paths = ("verification/rule16-three-fixed/4.txt", "data/tournament.json", "data/tournament_current.json")
    records = []
    for name in paths:
        body = (root / name).read_bytes()
        text = body.decode("utf-8")
        report = json.JSONDecoder().raw_decode(text[text.index("{"):])[0]
        medians = {key: score["median_ms"] for key, score in report["scores"].items()}
        records.append({"path": name, "sha256": hashlib.sha256(body).hexdigest(), "median_ms": medians,
            "B1/B0": medians["B1 opa_bound_log"] / medians["B0 wga"], "stage": "W1-W4 plus W8"})
    return records


def combine(reports: list[dict[str, Any]], compare: Any, root: Path) -> dict[str, Any]:
    names = list(reports[0]["scores"])
    medians = {name: distribution([r["scores"][name]["median_ms"] for r in reports]) for name in names}
    if "B0 wga" not in names:
        return {"scores": {name: {**reports[0]["scores"][name], "median_ms": medians[name]["median"],
            "median_ms_distribution": medians[name]} for name in names}, "comparisons": {},
            "repeat": len(reports), "repetitions": reports, "ratio_distributions": {},
            "latency_verdict": "UNSCORED: no B0 contestant", "kill_b1_beats_b0": False}
    ratios = {}
    for baseline in ("B1 opa_bound_log", "B2 aat_shape"):
        label = baseline.split()[0]
        ratios[label + "/B0"] = ratio_distribution([r["scores"][baseline]["median_ms"] / r["scores"]["B0 wga"]["median_ms"] for r in reports])
        ratios["B0/" + label] = ratio_distribution([r["scores"]["B0 wga"]["median_ms"] / r["scores"][baseline]["median_ms"] for r in reports])
    scores = {}
    raw = [row for report in reports for row in report.get("raw", [])]
    for name in names:
        selected = [r for r in raw if r["contestant"] == name and r["kind"] == "injection"]
        def identity(row: dict[str, Any]) -> tuple[int, str, int]:
            return (row["seed"], row["category"], row["index"])
        unique = {identity(r) for r in selected}
        effective = {identity(r) for r in selected if r["semantic_stage_reached"]}
        accepted = {identity(r) for r in selected if r["verdict"] == "VERIFIED"}
        semantic_accepted = {identity(r) for r in selected if r["semantic_stage_reached"] and r["verdict"] == "VERIFIED"}
        base = reports[0]["scores"][name]
        scores[name] = {**base, "scored": all(r["scores"][name]["scored"] for r in reports),
            "median_ms": medians[name]["median"], "median_ms_distribution": medians[name]}
        if selected:
            scores[name].update(submitted_injections=len(unique), effective_n_semantic=len(effective),
                false_accept=len(accepted), false_accept_semantic=len(semantic_accepted),
                submitted_evaluations=len(selected), semantic_evaluations=sum(r["semantic_stage_reached"] for r in selected))
    comparisons = {name: compare(scores["B0 wga"], scores[name]) for name in names if name != "B0 wga"}
    unstable = any(r["crosses_2"] for r in ratios.values())
    for name, verdict in list(comparisons.items()):
        label = name.split()[0]
        limb = ratios["B0/" + label] if verdict == "B0_WIN" else ratios[label + "/B0"]
        if verdict in ("B0_WIN", "BASELINE_WIN") and limb["crosses_2"]:
            comparisons[name] = "LATENCY_LIMB_UNSTABLE"
    from harness.semantic import demotion
    history = historical_native(root)
    historical_limb = ratio_distribution([r["B1/B0"] for r in history])["limb"]
    return {"scores": scores, "comparisons": comparisons, "ratio_distributions": ratios,
        "latency_verdict": "latency limb unstable" if unstable else "latency limb stable over measured repetitions",
        "repeat": len(reports), "repetitions": reports, "historical_native_drift": history,
        "historical_native_limb": historical_limb + " (archived native)",
        "discrimination": "FAIL/TIE" if all(v == "TIE" for v in comparisons.values()) else "DISCRIMINATED",
        "kill_b1_beats_b0": comparisons.get("B1 opa_bound_log") == "BASELINE_WIN",
        "contribution_status": demotion(scores),
        "latency_stage": "W8 for semantic repeats; W1-W4 plus W8 for native repeats",
        "denominator_rule": "Repeated evaluations do not increase unique effective_n_semantic; no additional independent-trial claim."}
