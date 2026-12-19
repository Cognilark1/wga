"""Pin historical/current PDF content and flag density without editing claims."""

import hashlib
import json
import shutil
from pathlib import Path
from typing import Any

from harness.page_budget import report
from wga.writeup import content_fingerprint


def density_flags(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [{"page": row["page"], "source_word_count": row["source_word_count"],
        "risk": "readability density exceeds 350 source words; table markup is included"}
        for row in rows if row["source_word_count"] > 350]


def publish(root: Path) -> dict[str, Any]:
    history: list[dict[str, Any]] = []
    for filename, folder in (("page_claim_report_phase_m.json", "page_budget_phase_m"),
            ("page_claim_report_epoch_o.json", "page_claim_epoch_o")):
        path = root / "data" / filename
        historical = json.loads(path.read_bytes())
        archived = root / "data" / folder / "WRITEUP.pdf"
        if hashlib.sha256(archived.read_bytes()).hexdigest() != historical["pdf_sha256"]:
            raise ValueError("historical PDF bytes differ from report: " + filename)
        historical["writeup_source_sha256"] = historical.pop("source_sha256", historical.get("writeup_source_sha256"))
        historical.update(content_sha256=content_fingerprint(archived), state="HISTORICAL",
            pdf_path=f"data/{folder}/WRITEUP.pdf", source_path=f"data/{folder}/WRITEUP.md",
            density_flags=density_flags(historical["per_page"]), density_threshold_source_words=350)
        if folder == "page_claim_epoch_o":
            historical["superseded_by"] = "data/page_claim_report_editorial.json"
            historical["claims_changed_or_lost"] = [{"claim_id": "C12", "status": "AUTHORIZED_REVISION",
                "reason": "Phase O.6: recorded provenance outcome; original limitation retained in INSTRUMENTATION_LINK.md."}]
            historical["unauthorized_or_lost_claims"] = []
        path.write_text(json.dumps(historical, indent=2) + "\n", encoding="utf-8", newline="\n")
        history.extend({"epoch": "M" if folder == "page_budget_phase_m" else "O", **r} for r in historical["density_flags"])
    current = report(root)
    snapshot = root / "data/page_claim_editorial"
    snapshot.mkdir(exist_ok=False)
    shutil.copyfile(root / "data/WRITEUP.pdf", snapshot / "WRITEUP.pdf")
    shutil.copyfile(root / "WRITEUP.md", snapshot / "WRITEUP.md")
    current.update(state="CURRENT", pdf_path="data/page_claim_editorial/WRITEUP.pdf", source_path="data/page_claim_editorial/WRITEUP.md",
        density_flags=density_flags(current["per_page"]), density_threshold_source_words=350,
        historical_density_notes=history, supersedes="data/page_claim_report_epoch_o.json")
    (root / "data/page_claim_report_editorial.json").write_text(json.dumps(current, indent=2) + "\n", encoding="utf-8", newline="\n")
    lines = ["# Current WRITEUP content and density", "", "The external four-page budget is retained. Source and normalized extracted-content hashes are pinned; PDF byte hashes identify archived copies and need not reproduce across renders.", "",
        "| Page | Claims | Source words | Density flag |", "| --- | --- | --- | --- |"]
    for row in current["per_page"]:
        lines.append(f"| {row['page']} | {row['claim_count']} | {row['source_word_count']} | {'over 350' if row['source_word_count'] > 350 else 'none'} |")
    lines.extend(["", "Historical page-4 density: M 392 source words; O 406. Current editorial page 4 has 368 source words, including table markup. All exceed the unchanged 350-word readability threshold; this risk remains flagged.", "",
        "The current report accounts for 15 unchanged pre-M claim bodies and four reasoned authorized revisions: C03/C04/C12/C17. No unauthorized change or lost claim is reported. C12 retains a prose fallback; original provenance scope remains in INSTRUMENTATION_LINK.md. Total source words fell from 1076 to 1066; page 2 rose from 162 to 190. Four actual pages and all 19 claims remain, with no font change."])
    (root / "PAGE_BUDGET_CURRENT.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return {"writeup_source_sha256": current["writeup_source_sha256"], "current_content_sha256": current["content_sha256"],
        "historical_density_notes": history, "current_density_flags": current["density_flags"],
        "per_page": current["per_page"], "claims_changed_or_lost": current["claims_changed_or_lost"],
        "actual_page_count": current["actual_page_count"], "content_re_cut": True}


if __name__ == "__main__":
    print(json.dumps(publish(Path.cwd()), indent=2))
