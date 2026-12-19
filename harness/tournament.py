"""Identical signed vectors, pinned roots and barrier for bounded comparison."""

import argparse
import hashlib
import json
import random
import statistics
import time
from pathlib import Path
from typing import Any, Protocol

from harness.b1 import OpaBoundLog
from harness.common import MINIMA, Barrier, Fixture, fixture
from harness.opa import Opa
from harness.metrics import CAPABILITIES, costs as cost_metrics, rates
from harness.schema import shape_errors
from wga.inject.corrupt import CATEGORIES, corrupt
from wga.witness.hash import canonical


class Contestant(Protocol):
    name: str
    def create(self, sample: Fixture) -> dict[str, Any]: ...
    def derive(self, packet: dict[str, Any], snapshot: dict[str, Any]) -> str: ...
    def audit_report(self, packet: dict[str, Any], snapshot: dict[str, Any]) -> dict[str, Any]: ...


def compare(candidate: dict[str, Any], baseline: dict[str, Any]) -> str:
    if not candidate["scored"] or not baseline["scored"]:
        return "UNSCORED"
    if candidate["false_accept"] == baseline["false_accept"]:
        return "TIE"
    if candidate["false_accept"] < baseline["false_accept"] and candidate["median_ms"] <= 2 * baseline["median_ms"]:
        return "B0_WIN"
    if baseline["false_accept"] < candidate["false_accept"] and baseline["median_ms"] <= 2 * candidate["median_ms"]:
        return "BASELINE_WIN"
    return "NO_DOMINANCE"


def run(contestants: list[Contestant], per_category: int = 50, seed: int = 20261219) -> dict[str, Any]:
    if per_category < 50:
        raise ValueError("below frozen below-L3 corruption threshold")
    samples = [fixture(domain, condition) for domain in MINIMA
        for condition in ("valid", "missing_priced", "missing_unpriced", "invalid", "correlated", "stale")]
    records: dict[str, list[dict[str, Any]]] = {c.name: [] for c in contestants}
    corruption_rows: dict[str, list[dict[str, Any]]] = {c.name: [] for c in contestants}
    barriers = {c.name: Barrier() for c in contestants}
    rng = random.Random(seed)
    errors: dict[str, list[str]] = {c.name: [] for c in contestants}
    packets: dict[tuple[str, str], dict[str, Any]] = {}
    for sample in samples:
        order = list(contestants)
        rng.shuffle(order)
        for contender in order:
            start = time.perf_counter_ns()
            packet = contender.create(sample)
            verdict = contender.derive(packet, sample.snapshot())
            elapsed_ms = (time.perf_counter_ns() - start) / 1e6
            schema_errors = shape_errors(packet["record"])
            if schema_errors:
                errors[contender.name].extend(schema_errors)
            ext = packet["record"]["action_detail"]["wga_ext"]
            try:
                executed = barriers[contender.name].execute(packet, sample.snapshot(), verdict == "VERIFIED")
            except (ValueError, KeyError, TypeError):
                executed = False
            costs = sample.snapshot()["costs"]
            model = CAPABILITIES[contender.name][1]
            usd = None if costs is None or not model else (costs["execution_micro_usd"] if executed else costs["settle_micro_usd"] if ext["decision"] == "DEFER" else 0) / 1e6
            records[contender.name].append({"request_id": sample.snapshot()["request"]["request_id"],
                "decision": ext["decision"], "verdict": verdict, "ms": elapsed_ms, "usd": usd,
                "executed": executed, "snapshot_sha256": hashlib.sha256(sample.snapshot_bytes).hexdigest(),
                "packet": packet})
            if sample.snapshot()["fixture_condition"] == "valid":
                packets[(contender.name, sample.snapshot()["profile"]["domain"])] = packet
    valid_samples = [s for s in samples if s.snapshot()["fixture_condition"] == "valid"]
    for category in CATEGORIES:
        for index in range(per_category):
            sample = valid_samples[index % len(valid_samples)]
            domain = sample.snapshot()["profile"]["domain"]
            order = list(contestants)
            rng.shuffle(order)
            for contender in order:
                packet = corrupt(packets[(contender.name, domain)], sample, category, index)
                outcome = contender.derive(packet, sample.snapshot())
                corruption_rows[contender.name].append({"category": category, "index": index,
                    "domain": domain, "verdict": outcome})
    scores = {}
    for contender in contestants:
        originals, mutations = records[contender.name], corruption_rows[contender.name]
        terminal = {k: sum(r["verdict"] == k for r in mutations) for k in ("VERIFIED", "STALE", "MISMATCH")}
        ternary, model = CAPABILITIES[contender.name]
        scores[contender.name] = {"scored": not errors[contender.name], "shape_errors": errors[contender.name],
            "false_accept": terminal["VERIFIED"], "corrupted_records": len(mutations), "terminals": terminal,
            **rates([r["decision"] for r in originals], ternary),
            **cost_metrics([r["usd"] for r in originals], model),
            "median_ms": statistics.median(r["ms"] for r in originals),
            "audit_closure": sum(r["verdict"] in ("VERIFIED", "STALE") for r in originals) / len(originals),
            "verified_originals": sum(r["verdict"] == "VERIFIED" for r in originals),
            "stale_originals": sum(r["verdict"] == "STALE" for r in originals),
            "positive_admits": sum(r["executed"] for r in originals), "originals": len(originals)}
        if sum(terminal.values()) != len(mutations):
            raise ValueError("terminal partition does not cover every corruption")
        if errors[contender.name]:
            for metric in ("false_accept", "deferral_rate", "median_usd", "median_ms", "audit_closure"):
                scores[contender.name][metric] = None
    comparisons = {name: compare(scores["B0 wga"], score) for name, score in scores.items() if name != "B0 wga"} if "B0 wga" in scores else {}
    return {"scores": scores, "comparisons": comparisons,
        "warning_rows": [{"contestant": name, "warning": s["deferral_warning"]} for name, s in scores.items() if not s["ternary"]],
        "kill_b1_beats_b0": comparisons.get("B1 opa_bound_log") == "BASELINE_WIN",
        "raw_originals": records, "raw_corruptions": corruption_rows,
        "snapshots": [json.loads(s.snapshot_bytes) for s in samples], "seed": seed,
        "per_category": per_category,
        "scope": "Signed synthetic trust snapshots; real OPA/Cedar; AAT-11 shape only. No live SPIFFE, RFC3161, SCITT/Tessera, L3 or production cost claim.",
        "latency_definition": "W1-W4 record creation plus W8 audit; warm long-lived OPA; excludes binary startup and snapshot fixture creation.",
        "audit_closure_definition": "Authenticated original verdict re-derived, counting STALE separately; not claim of complete event capture.",
        "usd_definition": "Synthetic fixed USD scenario; unknown prices make median_usd null, known-subset median is labelled separately."}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--b1-only", action="store_true")
    parser.add_argument("--baselines-only", action="store_true")
    parser.add_argument("--semantic", action="store_true")
    parser.add_argument("--require-discrimination", action="store_true")
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--source", type=Path, default=Path("data/semantic_tournament.json"))
    args = parser.parse_args()
    if args.repeat < 1 or args.out.exists():
        raise ValueError("repeat must be positive and output must be a new file")
    if args.semantic and (args.b1_only or args.baselines_only):
        raise ValueError("semantic comparison requires all three contestants")
    from harness.repeated import combine, replay
    source: dict[str, Any] = json.loads(args.source.read_bytes()) if args.semantic else {}
    repetitions = []
    for repetition in range(1, args.repeat + 1):
        with Opa(Path.cwd()) as engine:
            contestants: list[Contestant] = [OpaBoundLog(engine)]
            if args.baselines_only:
                from harness.b2 import AatShape
                contestants.append(AatShape())
            elif not args.b1_only:
                from harness.b0 import WgaCandidate
                from harness.b2 import AatShape
                contestants = [WgaCandidate(), OpaBoundLog(engine), AatShape()]
            if args.semantic:
                current = replay(source, contestants, compare, repetition)
            else:
                current = run(contestants, seed=20261219 + repetition)
            current["opa_pid"] = engine.process.pid if engine.process is not None else None
            repetitions.append(current)
            print(json.dumps({"repetition": repetition, "opa_pid": current["opa_pid"],
                "medians": {k: v["median_ms"] for k, v in current["scores"].items()}}), flush=True)
    report = combine(repetitions, compare, Path.cwd())
    if args.semantic:
        report["source_path"] = args.source.as_posix()
        report["source_sha256"] = hashlib.sha256(args.source.read_bytes()).hexdigest()
    args.out.write_bytes(canonical(report) + b"\n")
    summary = {k: v for k, v in report.items() if not k.startswith("raw") and k not in ("snapshots", "vectors", "repetitions")}
    print(json.dumps(summary, indent=2))
    if args.semantic and not all(s["scored"] and s["original_verified"] == 540
            and s["positive_admits"] == 540 for r in repetitions for s in r["scores"].values()):
        print("engineering controls: FAIL")
        raise SystemExit(2)
    if args.require_discrimination and report["comparisons"] and all(v == "TIE" for v in report["comparisons"].values()):
        print("discrimination: FAIL (all comparisons TIE; pre-registered demotion applies)")
        raise SystemExit(1)
    if args.semantic:
        if not all(s["scored"] and s["original_verified"] == 540 and s["positive_admits"] == 540 for s in report["scores"].values()):
            raise SystemExit(1)
    elif report["kill_b1_beats_b0"] or not all(s["scored"] and s["false_accept"] == 0 and s["positive_admits"] == 6 for s in report["scores"].values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
