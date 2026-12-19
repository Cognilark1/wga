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
        "risk": "readability density exceeds 350 source words; table markup is included; content was not re-cut"}
        for row in rows if row["source_word_count"] > 350]


def publish(root: Path) -> dict[str, Any]:
    historical_path = root / "data/page_claim_report_phase_m.json"
    historical = json.loads(historical_path.read_bytes())
    archived = root / "data/page_budget_phase_m/WRITEUP.pdf"
    if hashlib.sha256(archived.read_bytes()).hexdigest() != historical["pdf_sha256"]:
        raise ValueError("historical phase-M PDF bytes differ from report")
    historical.update(content_sha256=content_fingerprint(archived), state="HISTORICAL",
        pdf_path="data/page_budget_phase_m/WRITEUP.pdf", source_path="data/page_budget_phase_m/WRITEUP.md",
        density_flags=density_flags(historical["per_page"]), density_threshold_source_words=350,
        superseded_by="data/page_claim_report_epoch_o.json")
    current = report(root)
    snapshot = root / "data/page_claim_epoch_o"
    snapshot.mkdir(exist_ok=False)
    shutil.copyfile(root / "data/WRITEUP.pdf", snapshot / "WRITEUP.pdf")
    shutil.copyfile(root / "WRITEUP.md", snapshot / "WRITEUP.md")
    current.update(state="CURRENT", pdf_path="data/page_claim_epoch_o/WRITEUP.pdf", source_path="WRITEUP.md",
        density_flags=density_flags(current["per_page"]), density_threshold_source_words=350,
        supersedes="data/page_claim_report_phase_m.json")
    for path, value in ((historical_path, historical), (root / "data/page_claim_report_epoch_o.json", current)):
        path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8", newline="\n")
    lines = ["# Current WRITEUP content and density", "", "The external four-page budget is retained. Source and normalized extracted-content hashes are pinned; PDF byte hashes identify archived copies and need not reproduce across renders.", "",
        "| Page | Claims | Source words | Density flag |", "| --- | --- | --- | --- |"]
    for row in current["per_page"]:
        lines.append(f"| {row['page']} | {row['claim_count']} | {row['source_word_count']} | {'over 350' if row['source_word_count'] > 350 else 'none'} |")
    old_four = next(row["source_word_count"] for row in historical["per_page"] if row["page"] == 4)
    lines.extend(["", f"Historical phase-M page 4 had {old_four} source words plus its table and exceeds the 350-word density threshold. This is a readability risk, not a failing correctness gate. No content was re-cut in phase R.", "",
        "The current report accounts for 18 unchanged pre-M claim bodies and the one C12 provenance revision explicitly authorized by O.6. Its original limitation remains in INSTRUMENTATION_LINK.md. Historical M and current O reports point to distinct archived PDFs; current content is checked against subsequent renders."])
    (root / "PAGE_BUDGET_CURRENT.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return {"historical_content_sha256": historical["content_sha256"], "current_content_sha256": current["content_sha256"],
        "historical_density_flags": historical["density_flags"], "current_density_flags": current["density_flags"],
        "actual_page_count": current["actual_page_count"], "content_re_cut": False}


if __name__ == "__main__":
    print(json.dumps(publish(Path.cwd()), indent=2))
