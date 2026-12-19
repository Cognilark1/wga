"""Capture exact command output in fresh logs and RESULTS; preserve its exit code."""

import argparse
import os
import subprocess
import sys
from pathlib import Path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase", required=True)
    parser.add_argument("--label", required=True)
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    tail = args.command[1:] if args.command[:1] == ["--"] else args.command
    command = [sys.executable, *tail]
    folder = Path("runs") / args.phase
    folder.mkdir(parents=True, exist_ok=True)
    with (folder / (args.label + ".txt")).open("x", encoding="utf-8", newline="\n") as output, \
            Path("RESULTS.md").open("a", encoding="utf-8", newline="\n") as results:
        results.write("\n## Recorded command: " + args.phase + " / " + args.label + "\n\n```text\n"
            + subprocess.list2cmdline(command) + "\n")
        results.flush()
        with subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                encoding="utf-8", errors="replace", env={**os.environ, "PYTHONIOENCODING": "utf-8"}) as process:
            assert process.stdout is not None
            for line in process.stdout:
                print(line, end="", flush=True)
                output.write(line)
                results.write(line)
                results.flush()
            code = process.wait()
        results.write("exit: " + str(code) + "\n```\n")
    raise SystemExit(code)
