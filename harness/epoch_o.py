"""Attach pre-launch provenance and project a new recorded measurement epoch."""

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path
from typing import Any

from harness.phase_check import frozen_changes
from harness.instrumentation_link import git
from wga.witness.hash import canonical

REPEATED = "data/semantic_repeat_epoch_o.json"
PROVENANCE = "data/epoch_o_provenance.json"
ATTRIBUTION = "data/attribution_epoch_o.json"
METRICS = "data/semantic_metrics_epoch_o.json"
LINEAGE = "data/metric_lineage_epoch_o.json"


def load(root: Path, name: str) -> Any:
    return json.loads((root / name).read_bytes())


def save(root: Path, name: str, value: Any) -> None:
    (root / name).write_bytes(canonical(value) + b"\n")


def sha(root: Path, name: str) -> str:
    return hashlib.sha256((root / name).read_bytes()).hexdigest()


def attribution(repeated: dict[str, Any]) -> dict[str, Any]:
    groups: dict[tuple[str, str, int, int, str], list[dict[str, Any]]] = {}
    for repetition in repeated["repetitions"]:
        for row in repetition["raw"]:
            key = (row["contestant"], row["category"], row["seed"], row["index"], row["kind"])
            groups.setdefault(key, []).append(row)
    # Match combine(): unique vectors, any verified acceptance counts as FA.
    selected = [max(rows, key=lambda r: (r["verdict"] == "VERIFIED", r["semantic_stage_reached"])) for rows in groups.values()]
    injected = [r for r in selected if r["kind"] == "injection"]
    originals = [r for r in selected if r["kind"] == "original"]
    scores, categories, controls = {}, [], []
    checks = ("shared_closure_binding", "control_origin_appraisal", "semantic_rederivation")
    for name, score in repeated["scores"].items():
        rows = [r for r in injected if r["contestant"] == name]
        scores[name] = {**score, "first_failing_check_counts": {check: sum(r["first_failing_check"] == check for r in rows) for check in checks}}
        for category in sorted({r["category"] for r in rows}):
            cells = [r for r in rows if r["category"] == category]
            categories.append({"contestant": name, "category": category, "submitted": len(cells),
                "effective_n_semantic": sum(r["semantic_stage_reached"] for r in cells),
                "false_accept_semantic": sum(r["semantic_stage_reached"] and r["verdict"] == "VERIFIED" for r in cells),
                "first_failing_check_counts": dict(Counter(r["first_failing_check"] for r in cells))})
        control = next(r for r in rows if r["category"] == "S1_RESIGNED_VERDICT")
        controls.append({"contestant": name, "status": "PASS" if control["verdict"] == "MISMATCH" and control["semantic_stage_reached"] else "FAIL",
            "first_failing_check": control["first_failing_check"], "first_failing_field": control["first_failing_field"]})
    disagreements = [list(key) for key, rows in groups.items()
        if len({(r["verdict"], r["first_failing_check"], r["semantic_stage_reached"]) for r in rows}) != 1]
    return {"scores": scores, "categories": categories, "positive_controls": controls,
        "raw_injections": injected, "raw_originals": originals, "repetition_disagreements": disagreements,
        "source": REPEATED, "scope": "Projected from epoch-O raw audit outputs, not historical attribution. Unique identities are counted once; any verified repetition counts as acceptance."}


def finish(root: Path, observed_exit: int) -> dict[str, Any]:
    provenance = load(root, PROVENANCE)
    if provenance["status"] != "RECORDED_BEFORE_LAUNCH":
        raise ValueError("epoch O already finalized")
    repeated = load(root, REPEATED)
    provenance["report_before_metadata_sha256"] = sha(root, REPEATED)
    provenance["runtime_sources_unchanged_through_completion"] = all(sha(root, name) == digest for name, digest in provenance["runtime_source_hashes"].items())
    if not provenance["runtime_sources_unchanged_through_completion"]:
        raise ValueError("code changed during the recorded-provenance run")
    repeated["runtime_commit"] = provenance["runtime_commit"]
    repeated["runtime_provenance"] = "recorded before launch; clean committed runtime sources unchanged through completion"
    save(root, REPEATED, repeated)
    derived = attribution(repeated)
    save(root, ATTRIBUTION, derived)
    provenance.update(status="COMPLETED", command_exit=observed_exit,
        repeated_sha256=sha(root, REPEATED), attribution_sha256=sha(root, ATTRIBUTION),
        frozen_files_untouched=not frozen_changes(root),
        preserved_metrics_untouched=all(sha(root, name) == digest for name, digest in provenance["preserved_metrics"].items()),
        reproduced_0_of_360=all(score["effective_n_semantic"] == 360 and score["false_accept_semantic"] == 0 and score["false_accept"] == 0
            for repetition in repeated["repetitions"] for score in repetition["scores"].values()),
        earlier_rejections={name: score["submitted_injections"] - score["effective_n_semantic"] for name, score in repeated["scores"].items()},
        original_controls_pass=all(s["scored"] and s["original_verified"] == 540 and s["positive_admits"] == 540 for r in repeated["repetitions"] for s in r["scores"].values()),
        failing_categories=sorted({r["category"] for rep in repeated["repetitions"] for r in rep["raw"] if r["kind"] == "injection" and r["verdict"] == "VERIFIED"}),
        discrimination=repeated["discrimination"], latency_verdict=repeated["latency_verdict"],
        independent_trials=False, X9="NOT_RUN", L3="NOT_RUN")
    save(root, PROVENANCE, provenance)
    return {key: value for key, value in provenance.items() if key not in ("runtime_source_hashes", "preserved_metrics", "command")}


def lineage(root: Path) -> dict[str, Any]:
    metrics = load(root, METRICS)
    metrics.update(epoch="O", state="CURRENT", supersedes="data/semantic_metrics_phase_f.json", superseded_by=None,
        runtime_commit=load(root, PROVENANCE)["runtime_commit"])
    save(root, METRICS, metrics)
    nodes = {}
    for name in ("data/semantic_metrics_v2.json", "data/semantic_metrics_phase_f.json", METRICS):
        artifact = load(root, name)
        nodes[name] = {key: artifact[key] for key in ("epoch", "state", "supersedes", "superseded_by")}
        nodes[name]["sha256"] = sha(root, name)
    nodes["data/semantic_metrics_phase_f.json"].update(state="SUPERSEDED", superseded_by=METRICS)
    result = {"version": 1, "artifacts": nodes,
        "scope": "Authoritative lineage overlay. Embedded F metadata is historical and unchanged; reciprocal F/O edges live here because F and C bytes are protected."}
    save(root, LINEAGE, result)
    return result


def validate_provenance(root: Path) -> list[str]:
    try:
        provenance = load(root, PROVENANCE)
        repeated = load(root, REPEATED)
        link = load(root, "data/instrumentation_link.json")
        reproduced = all(s["effective_n_semantic"] == 360 and s["false_accept_semantic"] == 0 and s["false_accept"] == 0
            for rep in repeated["repetitions"] for s in rep["scores"].values())
        if provenance["reproduced_0_of_360"] != reproduced or link["epoch_o_reproduced_0_of_360"] != reproduced:
            return ["epoch-O reproduction flag differs from measured scores"]
        if not provenance["runtime_code_clean_before_launch"] or not provenance["runtime_sources_unchanged_through_completion"]:
            return ["epoch-O runtime sources were not clean and stable"]
        if provenance["runtime_commit"] != repeated["runtime_commit"] or link["epoch_o_runtime_commit"] != provenance["runtime_commit"]:
            return ["epoch-O runtime commit linkage drift"]
        if sha(root, REPEATED) != provenance["repeated_sha256"] or sha(root, ATTRIBUTION) != provenance["attribution_source"]["sha256"] or provenance["attribution_source"]["path"] != ATTRIBUTION:
            return ["epoch-O measurement source hash drift"]
        for name in ("harness/common.py", "harness/aat.py", "harness/tournament.py", "harness/repeated.py", "src/wga/machine/decide.py"):
            if hashlib.sha256(git(root, "show", provenance["runtime_commit"] + ":" + name)).hexdigest() != provenance["runtime_source_hashes"][name]:
                return ["epoch-O runtime source differs from recorded commit: " + name]
        if frozen_changes(root) or any(sha(root, name) != digest for name, digest in provenance["preserved_metrics"].items()):
            return ["epoch-O preserved evidence changed"]
        vector_sha = provenance["frozen_vector_source"]["sha256"]
        if provenance["frozen_vector_source"]["path"] != repeated["source_path"]:
            return ["epoch-O frozen input path drift"]
        if repeated["source_sha256"] != vector_sha or sha(root, "data/semantic_tournament.json") != vector_sha:
            return ["epoch-O frozen input hash drift"]
    except (OSError, ValueError, KeyError, TypeError):
        return ["epoch-O provenance missing or incomplete"]
    return []


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("step", choices=("finish", "lineage"))
    parser.add_argument("--observed-exit", type=int)
    args = parser.parse_args()
    if args.step == "finish" and args.observed_exit is None:
        parser.error("finish requires the observed process exit")
    print(json.dumps(finish(Path.cwd(), args.observed_exit) if args.step == "finish" else lineage(Path.cwd()), indent=2))
