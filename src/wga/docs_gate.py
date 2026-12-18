"""Exact claim text, existing tagged tests and WRITEUP source discipline."""

import json
import re
import unittest
from pathlib import Path
from typing import Any

import yaml

from wga.writeup import pagination


def ids(suite: unittest.TestSuite) -> set[str]:
    result: set[str] = set()
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            result.update(ids(item))
        elif isinstance(item, unittest.TestCase):
            result.add(item.id())
    return result


def evaluate(root: Path, ledger: dict[str, Any] | None = None) -> dict[str, Any]:
    if ledger is None:
        ledger = yaml.safe_load((root / "claims/claims.yaml").read_text(encoding="utf-8"))
    tests = ids(unittest.defaultTestLoader.discover(str(root / "tests"), top_level_dir=str(root)))
    failures = []
    used = set()
    try:
        pagination(root)
    except (ValueError, KeyError, OSError):
        failures.append("WRITEUP.md: missing, stale or excessive PDF pagination")
    for name in ("README.md", "SPEC.md", "WRITEUP.md"):
        text = (root / name).read_text(encoding="utf-8")
        for block in text.split("\n\n"):
            if not block.strip() or block.startswith("#"):
                continue
            match = re.fullmatch(r"<!-- claim:([A-Z0-9]+) -->\n(.+)", block.strip(), re.S)
            if not match:
                failures.append(name + ": prose without claim")
                continue
            key, body = match.groups()
            claim = ledger.get(key)
            used.add(key)
            if claim is None:
                failures.append(name + ": orphan " + key)
                continue
            if " ".join(body.split()) != " ".join(claim["text"].split()):
                failures.append(name + ": text drift " + key)
            if claim["test_id"] not in tests:
                failures.append(name + ": missing test " + key)
            if key in ("F01", "F03"):
                register = (root / "VERIFY.md").read_text(encoding="utf-8")
                row = next((s for s in register.splitlines() if s.startswith("| " + key + " |")), "")
                if "| CONFIRMED_2PLUS |" not in row:
                    failures.append(name + ": source register does not corroborate " + key)
            if name == "WRITEUP.md" and claim["source_status"] in ("SINGLE_SOURCE", "RECALL_ONLY", "CONTRADICTED"):
                failures.append(name + ": banned source status " + key)
    return {"status": "FAIL" if failures else "PASS", "claims_used": len(used),
        "tests_available": len(tests), "failures": failures,
        "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."}


if __name__ == "__main__":
    result = evaluate(Path.cwd())
    print(json.dumps(result, indent=2))
    if result["status"] != "PASS":
        raise SystemExit(1)
