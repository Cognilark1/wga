"""Read frozen gate evidence and prove unchanged files; never run a tournament."""

import hashlib
import json
import subprocess
from pathlib import Path
from typing import Any

from harness.instrumentation_link import validate
from harness.page_budget import report
from harness.phase_check import frozen_changes


def verify(root: Path) -> dict[str, Any]:
    manifest = json.loads((root / "data/frozen_evidence_phase_a.json").read_bytes())
    changed = frozen_changes(root)
    diff = subprocess.check_output(["git", "diff", "--stat", "fe42487", "--", *manifest], cwd=root).decode()
    attribution = json.loads((root / "data/attribution_phase_b.json").read_bytes())
    gate = json.loads((root / "data/final_gate_phase_f.json").read_bytes())
    repeat = json.loads((root / "data/semantic_repeat_phase_f.json").read_bytes())
    scores = attribution["scores"]
    if changed or diff or validate(root) or attribution["discrimination"] != "FAIL/TIE":
        raise ValueError("frozen evidence or provenance gate drift")
    for score in scores.values():
        if score["effective_n_semantic"] != 360 or score["submitted_injections"] != 540 or score["false_accept_semantic"] != 0:
            raise ValueError("frozen stage denominator or false accepts drifted")
        if score["first_failing_check_counts"] != {"semantic_rederivation": 360, "shared_closure_binding": 90, "control_origin_appraisal": 90}:
            raise ValueError("frozen earlier rejection mix drifted")
    if gate["commands"][-1]["exit"] != 1 or gate["research_gate"] != "FAIL" or gate["X9"] != "NOT_RUN" or gate["L3"] != "NOT_RUN":
        raise ValueError("frozen failed research gate drifted")
    if repeat["latency_verdict"] != "latency limb unstable" or set(repeat["comparisons"].values()) != {"TIE"}:
        raise ValueError("frozen latency or tie drifted")
    return {"frozen_files_checked": len(manifest), "frozen_changes": changed,
        "git_diff_stat_frozen_files": diff, "frozen_manifest_sha256": hashlib.sha256((root / "data/frozen_evidence_phase_a.json").read_bytes()).hexdigest(),
        "scores": scores, "effective_n_semantic": 360, "earlier_rejections": 180,
        "discrimination": "FAIL/TIE", "recorded_tournament_exit": 1, "tournament_rerun": False,
        "latency_verdict": repeat["latency_verdict"], "research_gate": "FAIL", "X9": "NOT_RUN", "L3": "NOT_RUN",
        "comparison_logic_unchanged": False, "validation": "post-hoc",
        "page_count": report(root)["actual_page_count"], "scope": "Read-only check of frozen evidence and current document provenance; no tournament command executed."}


if __name__ == "__main__":
    result = verify(Path.cwd())
    Path("data/final_link_phase_n.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(result, indent=2))
