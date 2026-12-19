"""Render with Chrome/Edge, atomically publish complete PDF, verify pagination."""

import hashlib
import json
import os
import re
import subprocess
import threading
import time
import uuid
from collections.abc import Callable
from pathlib import Path
from typing import Any

import markdown
import yaml
from pypdf import PdfReader
from pypdf.errors import PdfReadError

TIMEOUT_S = 30
SAMPLE_S = 0.25
CONTENT_CONTRACT = "stable content, unstable bytes, source hash pinned"


def document(text: str) -> tuple[dict[str, Any], str]:
    match = re.match(r"\A---\n(.*?)\n---\n\n", text, re.S)
    if match is None:
        raise ValueError("WRITEUP requires external page-budget front matter")
    metadata = yaml.safe_load(match[1])
    if not isinstance(metadata, dict):
        raise ValueError("WRITEUP front matter must be an object")
    budget = metadata.get("page_budget")
    if not isinstance(budget, dict) or budget.get("limit") != 4 or budget.get("external") is not True or not budget.get("authority"):
        raise ValueError("WRITEUP must retain the external four-page limit")
    if not isinstance(metadata.get("table_only_claims"), list):
        raise ValueError("WRITEUP front matter must enumerate table-only claims")
    return metadata, text[match.end():]


def source_sections(body: str) -> list[str]:
    sections = [part for part in body.split("\n# ") if part.strip()]
    sections = [section if section.startswith("# ") else "# " + section for section in sections]
    if len(sections) != 4:
        raise ValueError("expected the four requested WRITEUP sections")
    return sections


def claim_density(text: str) -> list[dict[str, Any]]:
    metadata, body = document(text)
    rows = []
    seen: set[str] = set()
    tables = []
    for index, section in enumerate(source_sections(body), 1):
        blocks = re.findall(r"<!-- claim:([A-Z0-9]+) -->\n(.*?)(?=\n\n|\Z)", section, re.S)
        claims = [key for key, _ in blocks]
        if len(set(claims)) != len(claims) or seen & set(claims):
            raise ValueError("duplicate WRITEUP claim")
        seen.update(claims)
        table_only = [key for key, block in blocks if block.startswith("|")]
        tables.extend(table_only)
        rows.append({"page": index, "title": section.splitlines()[0].removeprefix("# "),
            "claim_ids": claims, "claim_count": len(claims), "table_only_claims": table_only,
            "source_word_count": sum(len(block.split()) for _, block in blocks)})
    if sorted(tables) != sorted(metadata["table_only_claims"]):
        raise ValueError("table-only claim inventory drift")
    return rows


def content_fingerprint(path: Path) -> str:
    """Fingerprint normalized extracted text and geometry, not pixels or bytes."""
    pages = [{"text": " ".join((page.extract_text() or "").split()),
        "media_box": [float(value) for value in page.mediabox],
        "crop_box": [float(value) for value in page.cropbox], "rotation": page.rotation}
        for page in PdfReader(path, strict=True).pages]
    return hashlib.sha256(json.dumps(pages, ensure_ascii=False,
        sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()


def browsers() -> list[Path]:
    override = os.environ.get("WGA_PRINT_BROWSER")
    if override:
        path = Path(override)
        if not path.is_file():
            raise ValueError("WGA_PRINT_BROWSER does not exist")
        return [path]
    candidates = ["C:/Program Files/Google/Chrome/Application/chrome.exe",
        "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe",
        "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
        "C:/Program Files/Microsoft/Edge/Application/msedge.exe"]
    found = [Path(p) for p in candidates if Path(p).is_file()]
    if not found:
        raise ValueError("Chrome and Edge unavailable")
    return found


def stable_pdf(temporary: Path, target: Path, deadline: float,
        now: Callable[[], float] = time.monotonic,
        wait: Callable[[float], object] = threading.Event().wait) -> None:
    last = -1
    stable = 0
    while now() < deadline:
        try:
            size = temporary.stat().st_size
            with temporary.open("rb") as stream:
                header = stream.read(5)
            stable = stable + 1 if size == last and header == b"%PDF-" else 0
            last = size
            if stable >= 2:
                # Stable partial bytes are insufficient: the trailer/xref must parse.
                PdfReader(temporary, strict=True)
                temporary.replace(target)
                return
        except (OSError, PdfReadError, ValueError):
            pass
        wait(min(SAMPLE_S, max(0.0, deadline - now())))
    raise TimeoutError("PDF did not become complete/stable within 30 seconds")


def stop_owned_browser(process: subprocess.Popen[bytes], profile: Path) -> None:
    if os.name == "nt":
        # The unique profile belongs exclusively to this render. Edge's launcher
        # may already be gone; inspect exact command-line arguments, not names.
        escaped = str(profile).replace("'", "''")
        script = "$profileArgument = '--user-data-dir=" + escaped + "'; "
        script += "Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -and $_.CommandLine.Contains($profileArgument) } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }"
        import base64
        subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-EncodedCommand",
            base64.b64encode(script.encode("utf-16le")).decode("ascii")],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=10,
            creationflags=subprocess.CREATE_NO_WINDOW)
    elif process.poll() is None:
        process.terminate()
    if process.poll() is None:
        process.wait(timeout=5)


def pagination(root: Path) -> dict[str, Any]:
    report = json.loads((root / "data/writeup_pages.json").read_text(encoding="utf-8"))
    for name, key in (("WRITEUP.md", "writeup_source_sha256"), ("data/WRITEUP.pdf", "pdf_sha256")):
        if hashlib.sha256((root / name).read_bytes()).hexdigest() != report[key]:
            raise ValueError("stale pagination evidence: " + name)
    pages = PdfReader(root / "data/WRITEUP.pdf").pages
    text = (root / "WRITEUP.md").read_text(encoding="utf-8")
    metadata, _ = document(text)
    if report["page_budget"] != metadata["page_budget"] or report["page_claim_density"] != claim_density(text):
        raise ValueError("WRITEUP page-budget or claim density drift")
    if content_fingerprint(root / "data/WRITEUP.pdf") != report["content_sha256"]:
        raise ValueError("PDF extracted content or geometry drifted")
    if len(pages) != report["page_count"] or not 1 <= len(pages) <= 4:
        raise ValueError("WRITEUP exceeds the four-page bound or page count drifted")
    return dict(report)


def render(root: Path) -> dict[str, Any]:
    source = root / "WRITEUP.md"
    text = source.read_text(encoding="utf-8")
    metadata, source_body = document(text)
    sections = source_sections(source_body)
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
    pdf = root / "data/WRITEUP.pdf"
    temporary = root / "data/tmp/WRITEUP.pdf.tmp"
    temporary.parent.mkdir(parents=True, exist_ok=True)
    lock = temporary.parent / "WRITEUP.lock"
    descriptor = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    deadline = time.monotonic() + TIMEOUT_S
    stderr = temporary.parent / "WRITEUP.stderr.txt"
    command: list[str] = []
    process: subprocess.Popen[bytes] | None = None
    profile = root / ".tools" / ("writeup-browser-" + str(uuid.uuid4()))
    try:
        temporary.unlink(missing_ok=True)
        for browser in browsers():
            command = [str(browser), "--headless=new", "--disable-gpu", "--no-first-run",
                "--no-default-browser-check", "--no-pdf-header-footer",
                "--user-data-dir=" + str(profile), "--print-to-pdf=" + str(temporary), html.as_uri()]
            with stderr.open("wb") as log:
                process = subprocess.Popen(command, stdout=subprocess.DEVNULL, stderr=log,
                    creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0)
                try:
                    process.wait(timeout=min(2, max(0.01, deadline - time.monotonic())))
                except subprocess.TimeoutExpired:
                    pass
            if process.poll() not in (None, 0) and not temporary.exists():
                stop_owned_browser(process, profile)
                continue
            stable_pdf(temporary, pdf, deadline)
            break
        else:
            raise TimeoutError("No PDF from Chrome or Edge within the shared 30-second deadline")
    except (TimeoutError, OSError, ValueError) as exc:
        if process is not None:
            stop_owned_browser(process, profile)
        temporary.unlink(missing_ok=True)
        launcher_stderr = stderr.read_text(encoding="utf-8", errors="replace") if stderr.exists() else ""
        failure = "\n## Rule22 PDF failure\n\n" + str(exc) + "\n\n```text\n" + subprocess.list2cmdline(command) + "\n" + launcher_stderr + "\n```\n\nNo partial temporary PDF retained; old completed PDF is not a new PASS.\n"
        with (root / "GATE_FAIL.md").open("a", encoding="utf-8", newline="\n") as log:
            log.write(failure)
        with (root / "RESULTS.md").open("a", encoding="utf-8", newline="\n") as log:
            log.write(failure)
        raise
    finally:
        os.close(descriptor)
        lock.unlink(missing_ok=True)
    pages = PdfReader(pdf).pages
    if len(pages) != 4:
        raise ValueError("rendered pagination differs from four requested pages")
    for index, page in enumerate(pages):
        title = sections[index].splitlines()[0].removeprefix("# ")
        if title not in (page.extract_text() or ""):
            raise ValueError("WRITEUP section overflow or missing page heading")
    report = {"page_count": len(pages), "writeup_source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "page_budget": metadata["page_budget"], "page_claim_density": claim_density(text),
        "pdf_sha256": hashlib.sha256(pdf.read_bytes()).hexdigest(), "command": command,
        "content_sha256": content_fingerprint(pdf), "byte_determinism": False,
        "content_contract": CONTENT_CONTRACT,
        "stable_samples": 2, "sample_interval_ms": 250, "timeout_s": TIMEOUT_S,
        "atomic_publish": True, "status": "PASS", "scope": "Actual A4 PDF page count; no scientific or L3 claim."}
    (root / "data/writeup_pages.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return pagination(root)


if __name__ == "__main__":
    print(json.dumps(render(Path.cwd()), indent=2))
