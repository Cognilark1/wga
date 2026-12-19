"""Check the frozen inspection set, evidence bindings and expanded counts."""

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

BITS = ("has_external_anchor", "has_typed_deferral", "has_hostile_rederive")
TARGETS = frozenset(("rfc9943", "rfc9942", "c2sp_cosign", "rfc3161", "aat11",
    "aat_standard", "hooks_verdict", "acs_verdict", "acs_contract", "fixedkey",
    "claimreceipt", "acp", "opa_log", "slsa", "spiffe", "otel4499", "kosli",
    "trace_platforms", "camel_mcp"))


def evaluate(matrix: dict[str, Any], root: Path) -> dict[str, Any]:
    failures: list[str] = []
    targets = matrix.get("inspection_targets", [])
    if {t["target_id"] for t in targets} != TARGETS or len(targets) != len(TARGETS):
        failures.append("frozen nineteen-target inventory differs")
    collisions: list[str] = []
    distances: dict[str, list[int]] = {}
    inspected_members = 0
    unknown = 0
    for target in targets:
        members = target.get("members", [])
        if target.get("scope") != "IN_SCOPE" or target.get("inspection_status") != "INSPECTED" or not members:
            failures.append(target["target_id"] + ": uninspected in-scope target")
        for member in members:
            inspected_members += 1
            values = [member.get(b) for b in BITS]
            unknown += sum(v is None for v in values)
            if any(type(v) is not bool for v in values):
                failures.append(target["target_id"] + ": unknown/nonboolean operational bit")
            elif all(values):
                collisions.append(target["target_id"] + ":" + member["system_id"])
            evidence = member.get("inspection_evidence", [])
            if not evidence or any(not e.get("section") or not e.get("rationale") for e in evidence):
                failures.append(target["target_id"] + ": missing inspection section/rationale")
            for item in evidence:
                path = (root / item["path"]).resolve()
                if not path.is_relative_to((root / "data/sources").resolve()) or not path.is_file():
                    failures.append(target["target_id"] + ": evidence path unavailable")
                elif hashlib.sha256(path.read_bytes()).hexdigest() != item["sha256"]:
                    failures.append(target["target_id"] + ": inspection evidence changed")
            low = sum(v is False for v in values)
            distances[target["target_id"] + ":" + member["system_id"]] = [low, low + sum(v is None for v in values)]
    counts = {v: 0 for v in ("ADOPT", "BEAT", "INHERIT", "ORTHO")}
    expanded = 0
    for row in matrix["rows"]:
        if row.get("scope") not in ("IN_SCOPE", "OUT_OF_SCOPE", "UNINSPECTED"):
            failures.append(row["row_id"] + ": missing scope")
        if row.get("scope") == "OUT_OF_SCOPE" and not row.get("scope_reason"):
            failures.append(row["row_id"] + ": missing exclusion reason")
        members = row.get("members", [])
        if not members or row.get("group_size") != len(members) or len(set(members)) != len(members):
            failures.append(row["row_id"] + ": inconsistent expansion")
        counts[row["supplied_verdict"]] += len(members)
        expanded += len(members)
    if matrix.get("expanded_summary") != {"member_occurrences": expanded, **counts}:
        failures.append("expanded tally differs")
    if collisions:
        failures.append("in-scope prior object satisfies all three definitions")
    return {"status": "FAIL" if failures else "PASS", "targets": len(targets),
        "member_inspections": inspected_members, "unknown_bits": unknown, "collisions": collisions,
        "group_rows": len(matrix["rows"]), "expanded_summary": matrix.get("expanded_summary"),
        "distances": distances, "failures": failures,
        "scope": "Human-reviewed pinned documents for nineteen frozen targets; not global product absence or universal novelty."}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--matrix", type=Path, default=Path("data/matrix.json"))
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    report = evaluate(json.loads(args.matrix.read_text(encoding="utf-8")), Path.cwd())
    text = json.dumps(report, indent=2) + "\n"
    if args.out:
        args.out.write_text(text, encoding="utf-8")
    print(text, end="")
    if report["status"] != "PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
