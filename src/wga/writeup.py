"""Render the claim-bound Markdown with Edge and verify actual PDF pagination."""

import hashlib
import json
import os
import subprocess
import uuid
from pathlib import Path
from typing import Any

import markdown
from pypdf import PdfReader


def pagination(root: Path) -> dict[str, Any]:
    report = json.loads((root / "data/writeup_pages.json").read_text(encoding="utf-8"))
    for name, key in (("WRITEUP.md", "source_sha256"), ("data/WRITEUP.pdf", "pdf_sha256")):
        if hashlib.sha256((root / name).read_bytes()).hexdigest() != report[key]:
            raise ValueError("stale pagination evidence: " + name)
    pages = PdfReader(root / "data/WRITEUP.pdf").pages
    if len(pages) != report["page_count"] or not 1 <= len(pages) <= 4:
        raise ValueError("WRITEUP exceeds the four-page bound or page count drifted")
    return dict(report)


def render(root: Path) -> dict[str, Any]:
    source = root / "WRITEUP.md"
    text = source.read_text(encoding="utf-8")
    sections = [part for part in text.split("\n# ") if part.strip()]
    sections = [section if section.startswith("# ") else "# " + section for section in sections]
    if len(sections) != 4:
        raise ValueError("expected the four requested WRITEUP sections")
    body = "".join('<section class="page">' + markdown.markdown(s, extensions=["tables"]) + "</section>" for s in sections)
    html = root / "data/WRITEUP.html"
    html.write_text("""<!doctype html><html lang="en"><meta charset="utf-8">
<title>WGA local tournament</title><style>
@page { size: A4; margin: 20mm; }
body { font: 11pt/1.5 Arial, sans-serif; color: #182130; }
h1 { font-size: 20pt; margin: 0 0 18pt; }
p { margin: 0 0 14pt; }
.page + .page { break-before: page; }
table { border-collapse: collapse; width: 100%; font-size: 9pt; margin: 18pt 0; }
th,td { border-bottom: 1px solid #ccd2db; padding: 7px 4px; text-align: left; }
th { background: #edf0f4; }
tr { break-inside: avoid; }
</style>""" + body + "</html>", encoding="utf-8")
    browser = Path(os.environ.get("WGA_PRINT_BROWSER", "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"))
    if not browser.is_file():
        raise ValueError("Edge unavailable; set WGA_PRINT_BROWSER to a Chromium executable")
    profile = root / ".tools" / ("writeup-edge-" + str(uuid.uuid4()))
    pdf = root / "data/WRITEUP.pdf"
    command = [str(browser), "--headless", "--disable-gpu", "--no-first-run",
        "--no-default-browser-check", "--no-pdf-header-footer",
        "--user-data-dir=" + str(profile), "--print-to-pdf=" + str(pdf), html.as_uri()]
    process = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        timeout=45, creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0)
    if process.returncode != 0:
        raise ValueError("PDF renderer failed: " + process.stdout.decode("utf-8", errors="replace"))
    pages = PdfReader(pdf).pages
    if len(pages) != 4:
        raise ValueError("rendered pagination differs from four requested pages")
    for index, page in enumerate(pages):
        title = sections[index].splitlines()[0].removeprefix("# ")
        if title not in (page.extract_text() or ""):
            raise ValueError("WRITEUP section overflow or missing page heading")
    report = {"page_count": len(pages), "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "pdf_sha256": hashlib.sha256(pdf.read_bytes()).hexdigest(), "command": command,
        "status": "PASS", "scope": "Actual A4 PDF page count; no scientific or L3 claim."}
    (root / "data/writeup_pages.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return pagination(root)


if __name__ == "__main__":
    print(json.dumps(render(Path.cwd()), indent=2))
