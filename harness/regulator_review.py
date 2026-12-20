"""Pin a versioned legal evidence map and verify the frozen WGA artifact."""

import hashlib
import json
import subprocess
from collections import Counter
from pathlib import Path
from typing import Any

import yaml

from harness.phase_check import FROZEN_MANIFEST, frozen_changes
from harness.legal_paragraphs import MANIFEST as PARAGRAPHS, verify as verify_paragraphs

MAP = "AUDIT_PACK/regulator/art12_map.md"
MANIFEST = "data/regulator_map_v3_3.json"
SOURCE_IDS = ("ai_act_service", "ai_act_independent", "ai_act_service19", "ai_act_independent19",
    "ai_act_service6", "ai_act_independent6", "ai_act_service_annex3", "ai_act_independent_annex3",
    "ai_act_service3_v2", "ai_act_independent3_v2", "ai_act_service14_v2", "ai_act_independent14_v2",
    "ai_act_service26_v2", "ai_act_independent26_v2", "ai_act_full_independent_v2",
    "ai_act_wikipedia_identity_v2", "ai_act_commission_policy_v2")


def pin(root: Path, name: str) -> dict[str, str]:
    return {"path": name, "sha256": hashlib.sha256((root / name).read_bytes()).hexdigest()}


def describe(root: Path) -> dict[str, Any]:
    text = (root / MAP).read_text(encoding="utf-8")
    metadata = yaml.safe_load(text.split("---", 2)[1])
    index = json.loads((root / "data/sources/index.json").read_bytes())
    sources = []
    for key in SOURCE_IDS:
        row = next(r for r in index if r["source_id"] == key)
        raw = pin(root, row["path"])
        if raw["sha256"] != row["sha256"] or row["http_status"] != 200:
            raise ValueError("legal source drift: " + key)
        readable = row.get("readable_path")
        if readable is None and key not in ("ai_act_wikipedia_identity_v2", "ai_act_commission_policy_v2"):
            readable = str(Path(row["path"]).with_suffix(".readable.txt")).replace("\\", "/")
        sources.append({"source_id": key, "url": row["url"], "raw": raw,
            "readable": pin(root, readable) if readable else None,
            "scope": "metadata/context only" if key in SOURCE_IDS[-3:] else "selected normative paragraphs in published reproductions"})
    rows = [line for line in text.splitlines() if line.startswith("| Article")]
    blob = subprocess.check_output(["git", "hash-object", "--stdin", "--no-filters"],
        input=(root / MAP).read_bytes(), cwd=root).decode("ascii").strip()
    return {"map": pin(root, MAP), "map_git_blob_oid": blob, "metadata": metadata, "sources": sources,
        "supersedes": pin(root, "data/regulator_map_v3_2.json"),
        "paragraph_pins": pin(root, PARAGRAPHS), "paragraph_count": verify_paragraphs(root),
        "requirement_rows": len(rows), "status_counts": dict(Counter(row.split("|")[-2].strip() for row in rows)),
        "source_status": "Corroborated reproductions for selected clauses; citation metadata separately scoped. Authentic OJ fetch failed. Current consolidation is unverified.",
        "proposed_fields_implemented": False, "legal_compliance_verified": False,
        "offline_validator_scope": "Proposed-contract evidence screening only; no legal classification, biometric collector or production retention"}


def verify(root: Path) -> dict[str, Any]:
    recorded = json.loads((root / MANIFEST).read_bytes())
    if describe(root) != recorded:
        raise ValueError("legal map or source manifest drift")
    paths = ["WRITEUP.md", "data/WRITEUP.pdf", "data/writeup_pages.json", "data/semantic_repeat_epoch_o.json",
        "data/semantic_metrics_epoch_o.json", "data/semantic_metrics_phase_f.json", "data/semantic_metrics_v2.json",
        "data/epoch_o_provenance.json", "data/repetition_pins_epoch_o.json", "data/page_claim_report_closure.json"]
    base = recorded["metadata"]["review_base_commit"]
    changed = subprocess.check_output(["git", "diff", "--name-only", base, "--", *paths], cwd=root).decode().splitlines()
    if frozen_changes(root) or changed:
        raise ValueError("frozen WGA artifact changed during legal-map review")
    return {"map": recorded["map"], "map_version": recorded["metadata"]["map_version"],
        "map_git_blob_oid": recorded["map_git_blob_oid"],
        "artifact_state": recorded["metadata"]["artifact_state"],
        "requirement_rows": recorded["requirement_rows"], "status_counts": recorded["status_counts"],
        "source_count": len(recorded["sources"]), "frozen_changes": [], "unchanged_artifact_paths": paths,
        "frozen_manifest": pin(root, FROZEN_MANIFEST),
        "frozen_files_checked": len(json.loads((root / FROZEN_MANIFEST).read_bytes())),
        "paragraph_count": recorded["paragraph_count"], "paragraph_pins": recorded["paragraph_pins"],
        "artifact_hashes": [pin(root, name) for name in paths],
        "tournament_rerun": False, "pdf_rendered": False, "discrimination": "FAIL/TIE", "recorded_exit": 1,
        "effective_n_semantic": 360, "earlier_rejections": 180, "latency_verdict": "latency limb unstable",
        "X9": "NOT_RUN", "L3": "NOT_RUN", "legal_compliance_verified": False}


if __name__ == "__main__":
    root = Path.cwd()
    if not (root / MANIFEST).exists():
        (root / MANIFEST).write_text(json.dumps(describe(root), indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(verify(root), indent=2))
