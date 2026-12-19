"""Record the full chain; expected TIE is kept as a failed research gate."""

import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

from harness.phase_check import frozen_changes


def diagnostic_is_tie(root: Path) -> bool:
    report = json.loads((root / "data/semantic_repeat_phase_f.json").read_bytes())
    return report["repeat"] == 5 and report["discrimination"] == "FAIL/TIE" \
        and report["contribution_status"] == "DOCUMENTED_EXTENSION_TO_OPA_BOUND_LOGS" \
        and not report["kill_b1_beats_b0"] and set(report["comparisons"].values()) == {"TIE"} \
        and all(s["scored"] and s["false_accept"] == 0 and s["effective_n_semantic"] == 360
            for s in report["scores"].values()) \
        and all(s["scored"] and s["original_verified"] == 540 and s["positive_admits"] == 540
            for r in report["repetitions"] for s in r["scores"].values())


def main() -> None:
    root = Path.cwd()
    folder = root / "runs/phase_F_full"
    folder.mkdir()
    outputs = ("data/novelty_phase_f.json", "data/x_series_phase_f.json", "data/semantic_repeat_phase_f.json")
    if any((root / name).exists() for name in outputs):
        raise ValueError("full chain requires fresh output paths")
    commands = [["-m", "ruff", "check", "."],
        ["-m", "mypy", "--strict", "src", "tests", "harness", "check_project.py"],
        ["-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"],
        ["-m", "wga.writeup"], ["-m", "wga.probe.novelty", "--out", outputs[0]],
        ["-m", "wga.docs_gate"], ["-m", "harness.xseries", "--out", outputs[1]],
        ["-m", "harness.tournament", "--semantic", "--require-discrimination", "--repeat", "5", "--out", outputs[2]]]
    results: list[dict[str, Any]] = []
    with (root / "RESULTS.md").open("a", encoding="utf-8", newline="\n") as log:
        log.write("\n## Phase F: full verification chain (raw output)\n\n")
        for index, tail in enumerate(commands):
            command = [sys.executable, *tail]
            print(subprocess.list2cmdline(command), flush=True)
            log.write("```text\n" + subprocess.list2cmdline(command) + "\n")
            log.flush()
            lines = []
            with subprocess.Popen(command, cwd=root, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                    text=True, encoding="utf-8", errors="replace",
                    env={**os.environ, "PYTHONIOENCODING": "utf-8"}) as process:
                assert process.stdout is not None
                for line in process.stdout:
                    print(line, end="", flush=True)
                    lines.append(line)
                    log.write(line)
                    log.flush()
                code = process.wait()
            (folder / f"check_{index}.txt").write_text("".join(lines), encoding="utf-8", newline="\n")
            log.write("exit: " + str(code) + "\n```\n\n")
            expected = index == 7 and code == 1 and diagnostic_is_tie(root)
            results.append({"command": command, "exit": code, "expected_failed_diagnostic": expected})
            if code != 0 and not expected:
                failure = "\n## Phase F unexpected gate failure\n\n" + subprocess.list2cmdline(command) \
                    + "\n\n```text\n" + "".join(lines) + "\nexit: " + str(code) + "\n```\n"
                with (root / "GATE_FAIL.md").open("a", encoding="utf-8", newline="\n") as failed:
                    failed.write(failure)
                raise SystemExit(code or 1)
        changes = frozen_changes(root)
        report = {"commands": results, "frozen_changes": changes,
            "engineering_checks": "PASS" if not changes and results[-1]["expected_failed_diagnostic"] else "FAIL",
            "discrimination": "FAIL/TIE", "research_gate": "FAIL", "X9": "NOT_RUN", "L3": "NOT_RUN"}
        log.write("```json\n" + json.dumps(report, indent=2) + "\n```\n")
    (root / "data/final_gate_phase_f.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(report, indent=2), flush=True)
    if report["engineering_checks"] != "PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
