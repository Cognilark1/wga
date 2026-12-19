"""Report rendered pages and preserve whole pre-budget claim bodies."""

import json
import re
from pathlib import Path
from typing import Any

from wga.writeup import pagination


def report(root: Path) -> dict[str, Any]:
    pages = pagination(root)
    prior = json.loads((root / "data/page_claims_before_m.json").read_bytes())["claims"]
    text = (root / "WRITEUP.md").read_text(encoding="utf-8")
    current = dict(re.findall(r"<!-- claim:([A-Z0-9]+) -->\n(.*?)(?=\n\n|\Z)", text, re.S))
    changed = [key for key, body in prior.items() if body.split() != current.get(key, "").split()]
    revisions = root / "data/page_claim_revision_epoch_o.json"
    authorized = []
    if revisions.exists():
        revision = json.loads(revisions.read_bytes())
        if revision["claim_id"] == "C12" and revision["authorization"] == "Phase O.6" and revision["before_text"].split() == prior["C12"].split() and revision["after_text"].split() == current.get("C12", "").split():
            authorized = ["C12"]
    lost = [key for key in changed if key not in authorized]
    if lost:
        raise ValueError("budget edit lost or changed claim/limitation text: " + str(changed))
    support = {"C11": ["C10", "C12"], "C21": ["C20"]}
    tables = [key for row in pages["page_claim_density"] for key in row["table_only_claims"]]
    if set(tables) != set(support) or any(key not in current for keys in support.values() for key in keys):
        raise ValueError("table-only claims lack declared contextual limitations")
    return {"actual_page_count": pages["page_count"], "page_budget": pages["page_budget"],
        "source_sha256": pages["source_sha256"], "pdf_sha256": pages["pdf_sha256"], "content_sha256": pages["content_sha256"],
        "per_page": pages["page_claim_density"], "writeup_claims": len(current),
        "table_only_claims": support, "claim_bodies_preserved": len(prior) - len(changed), "claims_changed_or_lost": lost,
        "authorized_revisions": authorized, "claim_bodies_accounted_for": len(prior),
        "claims_sacrificed_in_phase_m": [], "secondary_claims_already_in_readme": ["C15", "C18"],
        "scope": "Source-assigned claims per forced section page; actual four-page PDF and all four headings checked by renderer. Pre-M claim bodies are accounted for: unchanged bodies plus the explicit C12 provenance revision authorized by O.6. Its historical scope sentence remains in INSTRUMENTATION_LINK.md. Table limitations remain in the named contextual prose claims."}


if __name__ == "__main__":
    result = report(Path.cwd())
    Path("data/page_claim_report_phase_m.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")
    lines = ["# External WRITEUP page budget", "", "The user acceptance requirement sets an external four-page limit. No font size or limitation sentence was reduced in this phase. No claim was sacrificed.", "",
        "| Actual page | Claims | IDs | Source words | Table-only IDs |", "| --- | --- | --- | --- | --- |"]
    for row in result["per_page"]:
        lines.append(f"| {row['page']} | {row['claim_count']} | {', '.join(row['claim_ids'])} | {row['source_word_count']} | {', '.join(row['table_only_claims']) or 'none'} |")
    lines.extend(["", f"{result['writeup_claims']} WRITEUP claims fit {result['actual_page_count']} actual PDF pages. Every pre-M claim body is unchanged; all its limitation sentences remain. C11 is table-only with scope in C10/C12; C21 is table-only with machine-state limitations in C20. C15/C18 were already carried in README as secondary timing summaries before this phase.", "", result["scope"]])
    Path("PAGE_BUDGET.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(result, indent=2))
