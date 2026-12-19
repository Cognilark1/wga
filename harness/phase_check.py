"""Record fresh phase checks without changing frozen verification or reports."""

import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

FROZEN_MANIFEST = "data/frozen_evidence_phase_a.json"


def frozen_changes(root: Path) -> list[str]:
    manifest = json.loads((root / FROZEN_MANIFEST).read_text(encoding="utf-8"))
    return [name for name, expected in manifest.items()
        if not (root / name).is_file() or hashlib.sha256((root / name).read_bytes()).hexdigest() != expected]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase", required=True)
    args = parser.parse_args()
    root = Path.cwd()
    folder = root / "runs" / args.phase
    folder.mkdir(parents=True, exist_ok=True)
    if (folder / "checks.json").exists():
        raise ValueError("phase checks already recorded; choose a fresh phase")
    commands = [["-m", "ruff", "check", "."],
        ["-m", "mypy", "--strict", "src", "tests", "harness", "check_project.py"],
        ["-m", "wga.writeup"],
        ["-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"],
        ["-m", "wga.docs_gate"]]
    results = []
    with (root / "RESULTS.md").open("a", encoding="utf-8", newline="\n") as log:
        log.write("\n## Phase checks: " + args.phase + "\n\n")
        for index, tail in enumerate(commands):
            command = [sys.executable, *tail]
            process = subprocess.run(command, cwd=root, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                env={**os.environ, "PYTHONIOENCODING": "utf-8"}, timeout=180)
            output = process.stdout.decode("utf-8", errors="replace").replace("\r\n", "\n")
            (folder / ("check_" + str(index) + ".txt")).write_text(output, encoding="utf-8", newline="\n")
            log.write("```text\n" + subprocess.list2cmdline(command) + "\n" + output
                + "exit: " + str(process.returncode) + "\n```\n\n")
            results.append({"command": command, "exit": process.returncode})
            print(json.dumps(results[-1]), flush=True)
            if process.returncode:
                break
        changed = frozen_changes(root)
        report = {"phase": args.phase, "commands": results, "frozen_changes": changed,
            "engineering_status": "PASS" if len(results) == len(commands) and not changed
                and all(r["exit"] == 0 for r in results) else "FAIL",
            "discrimination": "FAIL/TIE (unchanged)", "X9": "NOT_RUN", "L3": "NOT_RUN"}
        log.write("```json\n" + json.dumps(report, indent=2) + "\n```\n")
    (folder / "checks.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(report), flush=True)
    if report["engineering_status"] != "PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
