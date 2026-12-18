# Recorded results

This is a pre-build source/design review, not an execution benchmark or a
conformance result. Rule0 and Rule1 artifacts exist. Code has not been written
in this repository. Source facts and numerical examples remain outside WRITEUP.

## Exact pre-build gate command

Run from `D:\code\wga` in native PowerShell:

```powershell
$env:PYTHONIOENCODING='utf-8'; @'
import hashlib, json, sys
from pathlib import Path
root = Path.cwd()
index = json.loads((root / 'data/sources/index.json').read_text(encoding='utf-8'))
changed = [e['source_id'] for e in index if 'path' in e and hashlib.sha256((root / e['path']).read_bytes()).hexdigest() != e['sha256']]
matrix = json.loads((root / 'data/matrix.json').read_text(encoding='utf-8'))
rows = matrix['rows']
fields = ('has_external_anchor', 'has_typed_deferral', 'has_hostile_rederive')
unknown = [r['row_id'] for r in rows if any(r[f] is None for f in fields)]
assert len({r['row_id'] for r in rows}) == len(rows)
assert all(r[f] is None or type(r[f]) is bool for r in rows for f in fields)
register = (root / 'VERIFY.md').read_text(encoding='utf-8')
f17 = next(line for line in register.splitlines() if line.startswith('| F17 |'))
assert '| SINGLE_SOURCE |' in f17
reasons = ['F17: required -3.0-day WRITEUP opening remains SINGLE_SOURCE; Rule0 forbids it.', 'NOVELTY: operational booleans remain unknown in '+str(len(unknown))+' reviewed rows; unknown is not false.']
report = {'source_hashes_checked': sum('path' in e for e in index), 'source_hash_mismatches': changed, 'fetch_attempts': len(index), 'usable_http200': sum(e['usable_primary_text'] for e in index), 'matrix': matrix['transcribed_summary'], 'unknown_operational_rows': len(unknown), 'opening_fact_status': 'SINGLE_SOURCE', 'TLC': 'unrun: no tla2tools', 'TLC_search_scope': 'No command on PATH; no jar in wga. Broad workspace scan cancelled without claiming an exhaustive search.', 'X1_X9': 'NOT_RUN', 'L0_L3': 'NOT_RUN', 'novelty': 'NOT_RUN: unresolved inputs', 'prebuild_gate': 'FAIL', 'causes': reasons}
if changed:
    reasons.append('Source hashes changed: '+','.join(changed))
output = json.dumps(report, indent=2)+'\n'
(root / 'data/prebuild_gate.json').write_text(output, encoding='utf-8')
(root / 'data/source_artifacts.json').write_text(json.dumps({p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((root / 'data/sources').iterdir()) if p.is_file()}, indent=2)+'\n', encoding='utf-8')
print(output, end='')
sys.exit(1)
'@ | & 'D:\code\agent-detection-latency\.venv\Scripts\python.exe' -
```

Observed output, exit1:

```json
{
  "source_hashes_checked": 36,
  "source_hash_mismatches": [],
  "fetch_attempts": 44,
  "usable_http200": 31,
  "matrix": {
    "rows": 67,
    "families": 10,
    "ADOPT": 19,
    "BEAT": 15,
    "INHERIT": 21,
    "ORTHO": 12
  },
  "unknown_operational_rows": 67,
  "opening_fact_status": "SINGLE_SOURCE",
  "TLC": "unrun: no tla2tools",
  "TLC_search_scope": "No command on PATH; no jar in wga. Broad workspace scan cancelled without claiming an exhaustive search.",
  "X1_X9": "NOT_RUN",
  "L0_L3": "NOT_RUN",
  "novelty": "NOT_RUN: unresolved inputs",
  "prebuild_gate": "FAIL",
  "causes": [
    "F17: required -3.0-day WRITEUP opening remains SINGLE_SOURCE; Rule0 forbids it.",
    "NOVELTY: operational booleans remain unknown in 67 reviewed rows; unknown is not false."
  ]
}
```

The matrix counts are transcription checks, not verified ADOPT/BEAT verdicts.
“Reviewed rows” in the command denotes rows inspected for unknown bits, not67
complete system audits. Usable HTTP200 means retrieved candidate source text,
not independent corroboration or truth. Source-hash equality establishes byte
preservation only.

## Concrete source findings

| source id | observed finding | downstream consequence |
| --- | --- | --- |
| aat11 | Draft-11 date21November2026; §§3.2,8.5,13.6,14.7 contain anchoring, completeness, attestation closure and false completeness claims. | Remove those blanket missing-feature premises. |
| hooks_verdict / acs_verdict | Escalation is deny+approval; evidence metadata exists. | Compare WGA with the actual host contract, not an untyped straw man. |
| fixedkey / fixedkey_html |2610.00327 is Fixed-Key Typed Audit Programs; AppendixD.1/TableS21 already measures malicious-packet acceptance. | Correct paper identity and scope the proposed false-accept endpoint. |
| ai_act_service / ai_act_independent | Art12 §1 general logs, §2(a–c) purposes, §3(a–d) specified biometric fields. | Replace the incorrect Art12(1)(a–d) map. |
| otel4499 | Open issue proposes receiver verdict, human closure and evidence_ref. | Treat as a proposal, not a merged standard or absent evidence concept. |
| vllm_v1_output | Current source passes metrics=copy.copy(self.stats). | Do not infer universal historical metrics=None behavior from a nullable constructor. |
| hf_incident / lab_incident | HFJuly16 publication and labJuly19 credential alert have different scopes; lab endpoint lacks independent corroboration. | Keep nominal -3.0-calendar-day comparison outside WRITEUP. |

These are source-specific findings, not proofs of broad system superiority or
legal compliance. Full source statuses and failure bodies are retained in VERIFY.

## Not executed

| item | status |
| --- | --- |
| Python implementation, ruff, strict mypy, tagged unit/property/conformance suites | NOT_RUN: no implementation before failed source gate |
| X1–X9 and corruption sweeps | NOT_RUN |
| L0–L3 and second-machine WGA audit | NOT_RUN |
| Novelty probe and docs-gate | NOT_RUN: unresolved inputs / no implementation |
| TLC | unrun: no tla2tools; no formal verification claimed |
| WRITEUP page count and40-second demo | NOT_RUN |
| Post-X circulation pass | NOT_RUN; Rule1 is a separate pre-build review |

The stop follows Rule13. GATE_FAIL.md states the outstanding conditions.

## Exact checks: rule15

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy src tests check_project.py
check_project.py:42: error: Argument 1 to "list2cmdline" has incompatible type "object"; expected "Iterable[str | bytes | PathLike[str] | PathLike[bytes]]"  [arg-type]
Found 1 error in 1 file (checked 8 source files)
exit: 1
```

```json
{
  "phase": "rule15",
  "commands": [
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "ruff",
        "check",
        "."
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "mypy",
        "src",
        "tests",
        "check_project.py"
      ],
      "exit": 1
    }
  ],
  "status": "FAIL",
  "scope": "Local engineering checks; no L3 certification or global novelty claim."
}
```

## Exact checks: rule15-fixed

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy src tests check_project.py
Success: no issues found in 8 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.100s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.probe.novelty --out data/novelty_rules15.json
{
  "status": "PASS",
  "targets": 19,
  "member_inspections": 21,
  "unknown_bits": 0,
  "collisions": [],
  "group_rows": 67,
  "expanded_summary": {
    "member_occurrences": 126,
    "ADOPT": 31,
    "BEAT": 26,
    "INHERIT": 42,
    "ORTHO": 27
  },
  "distances": {
    "rfc9943:RFC9943": [
      3,
      3
    ],
    "rfc9942:RFC9942": [
      3,
      3
    ],
    "c2sp_cosign:C2SP": [
      3,
      3
    ],
    "rfc3161:RFC3161": [
      2,
      2
    ],
    "aat11:AAT-11": [
      3,
      3
    ],
    "aat_standard:AAT website": [
      3,
      3
    ],
    "hooks_verdict:Agent Hooks": [
      3,
      3
    ],
    "acs_verdict:ACS": [
      3,
      3
    ],
    "acs_contract:ACS": [
      3,
      3
    ],
    "fixedkey:Fixed-Key Typed Audit Programs": [
      2,
      2
    ],
    "claimreceipt:ClaimReceipt": [
      2,
      2
    ],
    "acp:ACP": [
      3,
      3
    ],
    "opa_log:OPA": [
      3,
      3
    ],
    "slsa:SLSA": [
      3,
      3
    ],
    "spiffe:SPIFFE": [
      3,
      3
    ],
    "otel4499:OpenTelemetry": [
      3,
      3
    ],
    "kosli:Kosli": [
      3,
      3
    ],
    "camel_mcp:CaMeL": [
      3,
      3
    ],
    "trace_platforms:Langfuse": [
      3,
      3
    ],
    "trace_platforms:Phoenix": [
      3,
      3
    ],
    "trace_platforms:LangSmith": [
      3,
      3
    ]
  },
  "failures": [],
  "scope": "Human-reviewed pinned documents for nineteen frozen targets; not global product absence or universal novelty."
}
exit: 0
```

```json
{
  "phase": "rule15-fixed",
  "commands": [
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "ruff",
        "check",
        "."
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "mypy",
        "src",
        "tests",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "unittest",
        "discover",
        "-s",
        "tests",
        "-t",
        ".",
        "-v"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.probe.novelty",
        "--out",
        "data/novelty_rules15.json"
      ],
      "exit": 0
    }
  ],
  "status": "PASS",
  "scope": "Local engineering checks; no L3 certification or global novelty claim."
}
```
