"""Record two real renders with pinned source and extracted-content fingerprints."""

import hashlib
import json
import shutil
from pathlib import Path
from typing import Any

from wga.writeup import CONTENT_CONTRACT, render


def run(root: Path) -> dict[str, Any]:
    folder = root / "data/pdf_content_phase_d"
    folder.mkdir()  # A recorded experiment must not be overwritten.
    source = (root / "WRITEUP.md").read_bytes()
    (folder / "WRITEUP.md").write_bytes(source)
    rows = []
    for index in (1, 2):
        report = render(root)
        target = folder / f"render_{index}.pdf"
        shutil.copyfile(root / "data/WRITEUP.pdf", target)
        rows.append({**report, "path": target.relative_to(root).as_posix()})
        if (root / "WRITEUP.md").read_bytes() != source:
            raise ValueError("WRITEUP changed between renders")
    pinned = hashlib.sha256(source).hexdigest()
    same = len({row["content_sha256"] for row in rows}) == 1
    result = {"contract": CONTENT_CONTRACT, "source_sha256": pinned, "renders": rows,
        "content_equal": same, "bytes_equal": rows[0]["pdf_sha256"] == rows[1]["pdf_sha256"],
        "byte_determinism": False, "status": "PASS" if same else "FAIL",
        "scope": "Normalized extracted page text and geometry only; no pixel or byte determinism claim."}
    (root / "data/pdf_content_phase_d.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    if not same or any(row["writeup_source_sha256"] != pinned for row in rows):
        raise ValueError("two-render pinned-source content check failed")
    return result


if __name__ == "__main__":
    print(json.dumps(run(Path.cwd()), indent=2))
