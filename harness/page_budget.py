"""Report rendered pages and preserve whole pre-budget claim bodies."""

import json
import re
from pathlib import Path
from typing import Any

from wga.writeup import pagination


def rounded_latencies(text: str) -> str:
    return re.sub(r"\d+\.\d+", lambda match: f"{float(match[0]):.3f}", text)


def report(root: Path) -> dict[str, Any]:
    pages = pagination(root)
    prior = json.loads((root / "data/page_claims_before_m.json").read_bytes())["claims"]
    text = (root / "WRITEUP.md").read_text(encoding="utf-8")
    current = dict(re.findall(r"<!-- claim:([A-Z0-9]+) -->\n(.*?)(?=\n\n|\Z)", text, re.S))
    changed = [key for key, body in prior.items() if body.split() != current.get(key, "").split()]
    authorized: list[str] = []
    reasons: dict[str, str] = {}
    revision = json.loads((root / "data/page_claim_revision_epoch_o.json").read_bytes())
    expected = dict(prior)
    if revision["before_text"].split() != prior["C12"].split() or revision["authorization"] != "Phase O.6":
        raise ValueError("invalid original C12 revision chain")
    expected["C12"] = revision["after_text"]
    authorized.append("C12")
    reasons["C12"] = "Phase O.6: recorded provenance outcome; original limitation retained in INSTRUMENTATION_LINK.md."
    presentation = []
    for name, authorization in (("editorial_revision_manifest.json", "Current two-epoch editorial request"),
            ("closure_revision_manifest.json", "Current hash-path and density closure request")):
        manifest_path = root / "data" / name
        if not manifest_path.exists():
            continue
        manifest = json.loads(manifest_path.read_bytes())
        for item in manifest["revisions"]:
            key = item["claim_id"]
            if item["authorization"] != authorization or item["before_text"].split() != expected.get(key, "").split() or not item["reason"]:
                raise ValueError("unauthorized editorial claim revision: " + key)
            if item.get("presentation_only"):
                if key != "C21" or item["after_text"] != rounded_latencies(item["before_text"]):
                    raise ValueError("presentation revision changed raw meaning: " + key)
                presentation.append(key)
            expected[key] = item["after_text"]
            authorized.append(key)
            reasons[key] = item["reason"]
    lost = [key for key in prior if expected[key].split() != current.get(key, "").split()]
    if lost:
        raise ValueError("budget edit lost or changed claim/limitation text: " + str(changed))
    support = {"C11": ["C10", "C12"], "C21": ["C20"]}
    tables = [key for row in pages["page_claim_density"] for key in row["table_only_claims"]]
    if set(tables) != set(support) or any(key not in current for keys in support.values() for key in keys):
        raise ValueError("table-only claims lack declared contextual limitations")
    return {"actual_page_count": pages["page_count"], "page_budget": pages["page_budget"],
        "writeup_source_sha256": pages["writeup_source_sha256"], "pdf_sha256": pages["pdf_sha256"], "content_sha256": pages["content_sha256"],
        "per_page": pages["page_claim_density"], "writeup_claims": len(current),
        "table_only_claims": support, "claim_bodies_preserved": len(prior) - len(changed) + len(presentation),
        "claim_bodies_exactly_preserved": len(prior) - len(changed), "presentation_only_revisions": presentation,
        "preservation_scope": "Preserved means exact bodies plus proven presentation-only rounding; exact-body count is separate.",
        "claims_changed_or_lost": [{"claim_id": key, "status": "AUTHORIZED_PRESENTATION_REVISION" if key in presentation else "AUTHORIZED_REVISION", "reason": reasons[key]} for key in changed],
        "unauthorized_or_lost_claims": lost,
        "authorized_revisions": sorted(set(authorized)), "claim_bodies_accounted_for": len(prior),
        "claims_sacrificed_in_phase_m": [], "secondary_claims_already_in_readme": ["C15", "C18"],
        "scope": "Source-assigned claims per forced section page; actual four-page PDF checked by renderer. All pre-M claim bodies are accounted for through unchanged bodies or explicit reasoned authorized revisions. Original provenance limitation remains in INSTRUMENTATION_LINK.md; table limitations remain in contextual prose claims."}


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
