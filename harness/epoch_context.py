"""Editorial metadata and outcome pins from recorded evidence; never rerun audits."""

import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from harness.epoch_o import ATTRIBUTION, PROVENANCE, REPEATED
from harness.phase_check import FROZEN_MANIFEST, frozen_changes

IDS = {"B0 wga": "B0", "B1 opa_bound_log": "B1", "B2 aat_shape": "B2"}


def short_ids(value: Any, reverse: bool = False) -> Any:
    mapping = {v: k for k, v in IDS.items()} if reverse else IDS
    if isinstance(value, dict):
        return {mapping.get(k, k): short_ids(v, reverse) for k, v in value.items()}
    if isinstance(value, list):
        return [short_ids(v, reverse) for v in value]
    return mapping.get(value, value) if isinstance(value, str) else value


def canonical_sha(value: Any) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest()


def outcome_sha(rows: list[dict[str, Any]], semantic: bool = False) -> str:
    identity = ("contestant", "category", "seed", "index", "kind")
    fields: tuple[str, ...] = (*identity, "verdict")
    if semantic:
        fields += ("first_failing_check", "first_failing_field", "semantic_stage_reached",
            "packet_digest", "snapshot_digest", "shape_errors")
    normalized = [short_ids({key: row[key] for key in fields}) for row in rows]
    keys = [tuple(r[k] for k in identity) for r in normalized]
    if len(set(keys)) != len(keys):
        raise ValueError("duplicate outcome identity")
    return canonical_sha(sorted(normalized, key=lambda r: tuple(r[k] for k in identity)))


def repetition_pins(root: Path) -> dict[str, Any]:
    repeated = json.loads((root / REPEATED).read_bytes())
    rows = [{"repetition": r["repetition"], "full_repetition_sha256": canonical_sha(r),
        "terminal_outcome_sha256": outcome_sha(r["raw"]),
        "semantic_attribution_outcome_sha256": outcome_sha(r["raw"], True),
        "records": len(r["raw"])} for r in repeated["repetitions"]]
    frozen = json.loads((root / "data/semantic_tournament.json").read_bytes())
    origin = json.loads((root / "data/semantic_repeat_phase_f.json").read_bytes())
    frozen_sha = outcome_sha(frozen["raw"])
    origin_sha = outcome_sha(origin["repetitions"][0]["raw"])
    return {"source_path": REPEATED, "source_sha256": hashlib.sha256((root / REPEATED).read_bytes()).hexdigest(),
        "repetitions": rows, "terminal_outcomes_agree": len({r["terminal_outcome_sha256"] for r in rows}) == 1,
        "semantic_attribution_outcomes_agree": len({r["semantic_attribution_outcome_sha256"] for r in rows}) == 1,
        "frozen_terminal_outcome_sha256": frozen_sha, "origin_f_terminal_outcome_sha256": origin_sha,
        "terminal_matches_frozen_and_f": all(r["terminal_outcome_sha256"] == frozen_sha == origin_sha for r in rows),
        "independent_trials": False, "effective_n_semantic": 360,
        "record_count_explanation": "3240 rows per repetition = 540 paired vectors x 3 contestants x 2 kinds (original and injection); these rows do not increase the 360 unique semantic-injection denominator.",
        "normalization": "Sorted unique contestant/category/seed/index/kind identities. Full hashes include timing/PID/order; outcome hashes exclude those volatile fields. Semantic hashes also pin stage, field, packet, snapshot and shape results."}


def save(root: Path, name: str, value: Any) -> None:
    (root / name).write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8", newline="\n")


def evidence_sources(root: Path) -> dict[str, Any]:
    repeated = json.loads((root / REPEATED).read_bytes())
    paths = {"frozen_vector_source": repeated["source_path"],
        "attribution_source": ATTRIBUTION, "frozen_manifest": FROZEN_MANIFEST}
    return {key: {"path": name, "sha256": hashlib.sha256((root / name).read_bytes()).hexdigest()}
        for key, name in paths.items()}


def validate_context(root: Path) -> list[str]:
    try:
        provenance = json.loads((root / PROVENANCE).read_bytes())
        recorded = json.loads((root / "data/repetition_pins_epoch_o.json").read_bytes())
        measured = repetition_pins(root)
        for key, expected in evidence_sources(root).items():
            if provenance[key] != expected:
                return ["epoch-O evidence path/hash drift: " + key]
        if provenance["frozen_files_untouched"] != (not frozen_changes(root)):
            return ["epoch-O frozen-manifest check drift"]
        if recorded != measured or not all(measured[k] for k in
                ("terminal_outcomes_agree", "semantic_attribution_outcomes_agree", "terminal_matches_frozen_and_f")):
            return ["epoch-O per-repetition outcome pin drift"]
        if hashlib.sha256((root / provenance["repetition_pins_path"]).read_bytes()).hexdigest() != provenance["repetition_pins_sha256"]:
            return ["epoch-O repetition-pin file hash drift"]
        if provenance["exit_expected"] != provenance["command_exit"] or provenance["exit_expected"] != 1 or not provenance["exit_reason"]:
            return ["epoch-O expected discrimination exit missing"]
        if (provenance["started_at"] is not None or provenance["ended_at"] is not None
                or provenance["execution_timestamps_status"] != "UNRECORDED"
                or provenance["python_engine"]["runtime_version"] is not None
                or provenance["python_engine"]["runtime_version_status"] != "UNRECORDED"
                or provenance["opa_engine"]["version_command_scope"] != "POST_RUN_ONLY"):
            return ["epoch-O post-run inventory misrepresented as runtime observation"]
        if set(provenance["earlier_rejections"]) != {"B0", "B1", "B2"} or provenance["independent_trials"]:
            return ["epoch-O portable IDs or denominator drift"]
        if provenance["result_relation"] != "re-derived under a revised instrument" or provenance["comparison_logic_unchanged"] or not provenance["post_hoc_original"]:
            return ["epoch-O revised-instrument scope drift"]
    except (OSError, KeyError, ValueError, TypeError):
        return ["epoch-O editorial provenance incomplete"]
    return []


def publish(root: Path) -> dict[str, Any]:
    provenance = json.loads((root / PROVENANCE).read_bytes())
    archive = root / "data/editorial_before"
    archive.mkdir(exist_ok=False)
    for name in (PROVENANCE, "data/semantic_metrics_epoch_o.json"):
        (archive / Path(name).name).write_bytes((root / name).read_bytes())
    provenance.pop("source_sha256")
    provenance.pop("attribution_sha256")
    provenance.update(evidence_sources(root))
    provenance.update(exit_expected=1,
        exit_reason="Pre-registered --require-discrimination fails on all-TIE. Exit 1 preserves the research FAIL; engineering checks are separately recorded.",
        result_relation="re-derived under a revised instrument", rederived_0_of_360=provenance["reproduced_0_of_360"],
        legacy_reproduced_flag_scope="Endpoint equality under revised logic, not same-instrument reproduction.",
        started_at=None, ended_at=None, execution_timestamps_status="UNRECORDED")
    def git(*args: str) -> str:
        return subprocess.check_output(["git", *args], cwd=root).decode().strip()
    frozen, runtime = provenance["frozen_publication_commit"], provenance["runtime_commit"]
    ancestor = subprocess.run(["git", "merge-base", "--is-ancestor", frozen, runtime], cwd=root, check=False)
    if ancestor.returncode not in (0, 1):
        raise ValueError("Git ancestry check failed")
    provenance["runtime_ancestry"] = {"frozen_publication_is_ancestor": ancestor.returncode == 0,
        "merge_base": git("merge-base", frozen, runtime),
        "commits_since_frozen_publication": int(git("rev-list", "--count", frozen + ".." + runtime)),
        "scope": "Git DAG relationship, not an execution timestamp"}
    log = root / "runs/phase_O/tournament.txt"
    stat = log.stat()
    provenance["filesystem_logger_window"] = {
        "path": log.relative_to(root).as_posix(),
        "created_at_utc": datetime.fromtimestamp(stat.st_ctime, timezone.utc).isoformat(),
        "last_write_at_utc": datetime.fromtimestamp(stat.st_mtime, timezone.utc).isoformat(),
        "scope": "Post-run filesystem logger metadata; neither exact execution timestamps nor trusted time"}
    current_pin = json.loads((root / "data/opa_binary.json").read_bytes())
    runtime_pin = json.loads(subprocess.check_output(["git", "show", runtime + ":data/opa_binary.json"], cwd=root))
    binary = root / current_pin["path"]
    observed_hash = hashlib.sha256(binary.read_bytes()).hexdigest()
    if current_pin != runtime_pin or observed_hash != runtime_pin["sha256"]:
        raise ValueError("OPA runtime/current binary pins differ")
    opa_source = subprocess.check_output(["git", "show", runtime + ":harness/opa.py"], cwd=root)
    if hashlib.sha256(opa_source).hexdigest() != provenance["runtime_source_hashes"]["harness/opa.py"]:
        raise ValueError("OPA hash-enforcing launcher source drift")
    provenance["opa_engine"] = {"runtime_binary_pin": runtime_pin,
        "observed_binary_sha256": observed_hash,
        "version_command_output": subprocess.check_output([str(binary), "version"], cwd=root).decode().strip(),
        "version_command_scope": "POST_RUN_ONLY",
        "runtime_version_status": "INFERRED_FROM_HASH_ENFORCED_BINARY",
        "scope": "Recorded launcher source checks this pinned binary hash before each launch; version command was observed after the run."}
    provenance["python_engine"] = {"runtime_version": None, "runtime_version_status": "UNRECORDED",
        "post_run_inventory": {"version": sys.version, "executable": sys.executable,
            "executable_sha256": hashlib.sha256(Path(sys.executable).read_bytes()).hexdigest()},
        "inventory_scope": "POST_RUN_ONLY; not a retrospective runtime attestation"}
    pins = repetition_pins(root)
    save(root, "data/repetition_pins_epoch_o.json", pins)
    provenance["repetition_pins_path"] = "data/repetition_pins_epoch_o.json"
    provenance["repetition_pins_sha256"] = hashlib.sha256((root / provenance["repetition_pins_path"]).read_bytes()).hexdigest()
    save(root, PROVENANCE, short_ids(provenance))
    metrics = short_ids(json.loads((root / "data/semantic_metrics_epoch_o.json").read_bytes()))
    metrics.update(supersedes=None, origin_epoch="data/semantic_metrics_phase_f.json", result_relation=provenance["result_relation"])
    save(root, "data/semantic_metrics_epoch_o.json", metrics)
    lineage = json.loads((root / "data/metric_lineage_epoch_o.json").read_bytes())
    nodes = lineage["artifacts"]
    nodes["data/semantic_metrics_epoch_o.json"].update(supersedes=None,
        origin_epoch="data/semantic_metrics_phase_f.json",
        sha256=hashlib.sha256((root / "data/semantic_metrics_epoch_o.json").read_bytes()).hexdigest())
    nodes["data/semantic_metrics_phase_f.json"].update(state="ORIGIN", superseded_by=None,
        compared_by=["data/semantic_metrics_epoch_o.json"])
    lineage["scope"] = "One CURRENT revised-instrument epoch O; F is the retained ORIGIN epoch with reciprocal origin/comparison edges. Historical C is superseded by F. Protected F/C bytes are unchanged."
    save(root, "data/metric_lineage_epoch_o.json", lineage)
    return {"result_relation": provenance["result_relation"], "exit_expected": 1,
        "ancestry": provenance["runtime_ancestry"], "repetition_pins": pins,
        "execution_timestamps_status": provenance["execution_timestamps_status"],
        "python_runtime_version_status": "UNRECORDED", "opa_runtime_version_status": "INFERRED_FROM_HASH_ENFORCED_BINARY",
        "tournament_rerun": False}


if __name__ == "__main__":
    print(json.dumps(publish(Path.cwd()), indent=2))
