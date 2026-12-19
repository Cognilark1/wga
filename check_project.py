"""Retain exact check output in RESULTS.md before publishing a gate result."""

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase", required=True)
    parser.add_argument("--tournament", action="store_true")
    parser.add_argument("--b1-only", action="store_true")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    commands = [
        ["-m", "ruff", "check", "."],
        ["-m", "mypy", "src", "tests", "check_project.py"],
        ["-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"],
        ["-m", "wga.probe.novelty", "--out", "data/novelty_rules15.json"],
    ]
    if (root / "harness").is_dir():
        commands[1].append("harness")
    if args.tournament:
        tournament = ["-m", "harness.tournament", "--out", "data/tournament_b1_current.json" if args.b1_only else "data/tournament_current.json"]
        if args.b1_only:
            tournament.append("--b1-only")
        commands.append(tournament)
    if (root / "WRITEUP.md").is_file():
        commands.insert(2, ["-m", "wga.writeup"])
    if (root / "claims/claims.yaml").is_file():
        commands.append(["-m", "wga.docs_gate"])
    if (root / "harness/xseries.py").is_file():
        commands.append(["-m", "harness.xseries"])
    results = []
    directory = root / "verification" / args.phase
    if directory.exists():
        raise ValueError("verification phase already exists; use a fresh label")
    directory.mkdir(parents=True)
    with (root / "RESULTS.md").open("a", encoding="utf-8", newline="\n") as log:
        log.write(f"\n## Exact checks: {args.phase}\n\n")
        for position, command in enumerate(commands):
            actual_command = [sys.executable, *command]
            process = subprocess.run(actual_command, cwd=root,
                env={**os.environ, "PYTHONIOENCODING": "utf-8"},
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=300)
            output = process.stdout.decode("utf-8", errors="replace")
            entry = {"command": actual_command, "exit": process.returncode}
            results.append(entry)
            (directory / f"{position}.txt").write_text(output, encoding="utf-8")
            log.write("```text\n" + subprocess.list2cmdline(actual_command) + "\n" + output
                + f"exit: {process.returncode}\n```\n\n")
            log.flush()
            print(json.dumps(entry), flush=True)
            if process.returncode != 0:
                break
        report = {"phase": args.phase, "commands": results,
            "status": "PASS" if len(results) == len(commands) and all(r["exit"] == 0 for r in results) else "FAIL",
            "scope": "Local engineering checks; no L3 certification or global novelty claim."}
        log.write("```json\n" + json.dumps(report, indent=2) + "\n```\n")
    (directory / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"phase": args.phase, "status": report["status"]}), flush=True)
    if report["status"] != "PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
