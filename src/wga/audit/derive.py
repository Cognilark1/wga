"""Pure total classification; snapshot must be pinned outside the operator bundle."""

import argparse
import json
from pathlib import Path
from typing import Any

from harness.common import closure, decision_input
from wga.machine.decide import decide
from wga.witness.hash import canonical


def derive(packet: Any, snapshot: Any) -> str:
    try:
        if not isinstance(packet, dict) or not isinstance(snapshot, dict):
            return "MISMATCH"
        appraisal = closure(packet, snapshot)
        expected = decide(decision_input(snapshot, appraisal))
        ext = packet["record"]["action_detail"]["wga_ext"]
        if any(k not in ext or canonical(ext[k]) != canonical(v) for k, v in expected.items()):
            return "MISMATCH"
        return "STALE" if appraisal["stale"] else "VERIFIED"
    except (ValueError, KeyError, TypeError, OverflowError, AttributeError, IndexError, RecursionError):
        return "MISMATCH"


def load(raw: bytes) -> Any:
    if len(raw) > 1048576:
        raise ValueError("input exceeds one MiB")

    def pairs(items: list[tuple[str, Any]]) -> dict[str, Any]:
        result: dict[str, Any] = {}
        for key, value in items:
            if key in result:
                raise ValueError("duplicate JSON key")
            result[key] = value
        return result

    def reject(value: str) -> None:
        raise ValueError("nonfinite JSON constant: " + value)

    return json.loads(raw, object_pairs_hook=pairs, parse_constant=reject)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ledger", type=Path, required=True)
    parser.add_argument("--snapshot", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    with args.snapshot.open("rb") as stream:
        snapshot = load(stream.read(1048577))
    results = []
    with args.ledger.open("rb") as stream:
        while raw := stream.readline(1048577):
            oversized = len(raw) > 1048576
            if oversized:
                while raw and not raw.endswith(b"\n"):
                    raw = stream.readline(1048577)
                results.append("MISMATCH")
                continue
            try:
                result = derive(load(raw), snapshot)
            except (ValueError, UnicodeDecodeError, RecursionError):
                result = "MISMATCH"
            results.append(result)
    report = {"records": len(results), "VERIFIED": results.count("VERIFIED"),
        "STALE": results.count("STALE"), "MISMATCH": results.count("MISMATCH"),
        "outcomes": results, "scope": "Pinned synthetic snapshot; no live trust or L3 certificate."}
    args.out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
