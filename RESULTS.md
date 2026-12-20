# Recorded results

Current scope: this repository contains an implemented local WGA/OPA/AAT-shaped
tournament, pinned signed inputs, a claim-bound writeup and recorded engineering
checks. The Rules15-24 baseline recorded 37 tests and a semantic tournament.
Subsequent phases append revised counts, stage attribution and repeated timings.
Discrimination remains FAIL/TIE; X9 and full L3 remain NOT_RUN. Earlier pre-build
results are historical, not the present implementation status.

## Rules 0-14 (historical)

At this stage the repository contained a source/design review before execution
code. The command outputs and numbers below are preserved as historical evidence.

### Exact pre-build gate command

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
“Reviewed rows” in the command denotes rows inspected for unknown bits, not 67
complete system audits. Usable HTTP200 means retrieved candidate source text,
not independent corroboration or truth. Source-hash equality establishes byte
preservation only.

### Concrete source findings

| source id | observed finding | downstream consequence |
| --- | --- | --- |
| aat11 | Draft-11 date 21 November 2026; §§3.2,8.5,13.6,14.7 contain anchoring, completeness, attestation closure and false completeness claims. | Remove those blanket missing-feature premises. |
| hooks_verdict / acs_verdict | Escalation is deny+approval; evidence metadata exists. | Compare WGA with the actual host contract, not an untyped straw man. |
| fixedkey / fixedkey_html | 2610.00327 is Fixed-Key Typed Audit Programs; AppendixD.1/TableS21 already measures malicious-packet acceptance. | Correct paper identity and scope the proposed false-accept endpoint. |
| ai_act_service / ai_act_independent | Art12 §1 general logs, §2(a–c) purposes, §3(a–d) specified biometric fields. | Replace the incorrect Art12(1)(a–d) map. |
| otel4499 | Open issue proposes receiver verdict, human closure and evidence_ref. | Treat as a proposal, not a merged standard or absent evidence concept. |
| vllm_v1_output | Current source passes metrics=copy.copy(self.stats). | Do not infer universal historical metrics=None behavior from a nullable constructor. |
| hf_incident / lab_incident | HFJuly16 publication and labJuly19 credential alert have different scopes; lab endpoint lacks independent corroboration. | Keep nominal -3.0-calendar-day comparison outside WRITEUP. |

These are source-specific findings, not proofs of broad system superiority or
legal compliance. Full source statuses and failure bodies are retained in VERIFY.

### Not executed at Rules 0-14

| item | status |
| --- | --- |
| Python implementation, ruff, strict mypy, tagged unit/property/conformance suites | NOT_RUN: no implementation before failed source gate |
| X1–X9 and corruption sweeps | NOT_RUN |
| L0–L3 and second-machine WGA audit | NOT_RUN |
| Novelty probe and docs-gate | NOT_RUN: unresolved inputs / no implementation |
| TLC | unrun: no `tla2tools`; no formal verification claimed |
| WRITEUP page count and 40-second demo | NOT_RUN |
| Post-X circulation pass | NOT_RUN; Rule1 is a separate pre-build review |

The stop follows Rule13. GATE_FAIL.md states the outstanding conditions.

## Rules 15-24 implementation evidence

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

## Exact checks: rule16-b1

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy src tests check_project.py harness
Success: no issues found in 20 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok

----------------------------------------------------------------------
Ran 6 tests in 1.513s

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

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.tournament --out data/tournament_b1.json --b1-only
{
  "scores": {
    "B1 opa_bound_log": {
      "scored": true,
      "shape_errors": [],
      "false_accept": 0,
      "corrupted_records": 450,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 450
      },
      "deferral_rate": 0.6666666666666666,
      "median_usd": null,
      "known_usd_median": 0.001,
      "usd_known_count": 30,
      "median_ms": 28.80305,
      "audit_closure": 1.0,
      "verified_originals": 30,
      "stale_originals": 6,
      "positive_admits": 6,
      "originals": 36
    }
  },
  "seed": 20261219,
  "per_category": 50,
  "scope": "Signed synthetic trust snapshots; real OPA/Cedar; AAT-11 shape only. No live SPIFFE, RFC3161, SCITT/Tessera, L3 or production cost claim.",
  "latency_definition": "W1-W4 record creation plus W8 audit; warm long-lived OPA; excludes binary startup and snapshot fixture creation.",
  "audit_closure_definition": "Authenticated original verdict re-derived, counting STALE separately; not claim of complete event capture.",
  "usd_definition": "Synthetic fixed USD scenario; unknown prices make median_usd null, known-subset median is labelled separately."
}
exit: 0
```

```json
{
  "phase": "rule16-b1",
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
        "check_project.py",
        "harness"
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
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "harness.tournament",
        "--out",
        "data/tournament_b1.json",
        "--b1-only"
      ],
      "exit": 0
    }
  ],
  "status": "PASS",
  "scope": "Local engineering checks; no L3 certification or global novelty claim."
}
```

## Exact checks: rule16-three

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy src tests check_project.py harness
tests\unit\test_candidate.py:69: error: Need type annotation for "value"  [var-annotated]
Found 1 error in 1 file (checked 29 source files)
exit: 1
```

```json
{
  "phase": "rule16-three",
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
        "check_project.py",
        "harness"
      ],
      "exit": 1
    }
  ],
  "status": "FAIL",
  "scope": "Local engineering checks; no L3 certification or global novelty claim."
}
```

## Exact checks: rule16-three-fixed

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy src tests check_project.py harness
Success: no issues found in 29 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok

----------------------------------------------------------------------
Ran 17 tests in 1.456s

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

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.tournament --out data/tournament.json
{
  "scores": {
    "B0 wga": {
      "scored": true,
      "shape_errors": [],
      "false_accept": 0,
      "corrupted_records": 450,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 450
      },
      "deferral_rate": 0.6666666666666666,
      "median_usd": null,
      "known_usd_median": 0.001,
      "usd_known_count": 30,
      "median_ms": 3.83135,
      "audit_closure": 1.0,
      "verified_originals": 30,
      "stale_originals": 6,
      "positive_admits": 6,
      "originals": 36
    },
    "B1 opa_bound_log": {
      "scored": true,
      "shape_errors": [],
      "false_accept": 0,
      "corrupted_records": 450,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 450
      },
      "deferral_rate": 0.6666666666666666,
      "median_usd": null,
      "known_usd_median": 0.001,
      "usd_known_count": 30,
      "median_ms": 29.2179,
      "audit_closure": 1.0,
      "verified_originals": 30,
      "stale_originals": 6,
      "positive_admits": 6,
      "originals": 36
    },
    "B2 aat_shape": {
      "scored": true,
      "shape_errors": [],
      "false_accept": 0,
      "corrupted_records": 450,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 450
      },
      "deferral_rate": 0.0,
      "median_usd": null,
      "known_usd_median": 0.0,
      "usd_known_count": 30,
      "median_ms": 4.675000000000001,
      "audit_closure": 1.0,
      "verified_originals": 30,
      "stale_originals": 6,
      "positive_admits": 6,
      "originals": 36
    }
  },
  "comparisons": {
    "B1 opa_bound_log": "TIE",
    "B2 aat_shape": "TIE"
  },
  "kill_b1_beats_b0": false,
  "seed": 20261219,
  "per_category": 50,
  "scope": "Signed synthetic trust snapshots; real OPA/Cedar; AAT-11 shape only. No live SPIFFE, RFC3161, SCITT/Tessera, L3 or production cost claim.",
  "latency_definition": "W1-W4 record creation plus W8 audit; warm long-lived OPA; excludes binary startup and snapshot fixture creation.",
  "audit_closure_definition": "Authenticated original verdict re-derived, counting STALE separately; not claim of complete event capture.",
  "usd_definition": "Synthetic fixed USD scenario; unknown prices make median_usd null, known-subset median is labelled separately."
}
exit: 0
```

```json
{
  "phase": "rule16-three-fixed",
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
        "check_project.py",
        "harness"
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
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "harness.tournament",
        "--out",
        "data/tournament.json"
      ],
      "exit": 0
    }
  ],
  "status": "PASS",
  "scope": "Local engineering checks; no L3 certification or global novelty claim."
}
```

## Exact checks: rule17

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy src tests check_project.py harness
Success: no issues found in 31 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok

----------------------------------------------------------------------
Ran 19 tests in 1.994s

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

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.tournament --out data/tournament.json
{
  "scores": {
    "B0 wga": {
      "scored": true,
      "shape_errors": [],
      "false_accept": 0,
      "corrupted_records": 450,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 450
      },
      "deferral_rate": 0.6666666666666666,
      "median_usd": null,
      "known_usd_median": 0.001,
      "usd_known_count": 30,
      "median_ms": 3.69705,
      "audit_closure": 1.0,
      "verified_originals": 30,
      "stale_originals": 6,
      "positive_admits": 6,
      "originals": 36
    },
    "B1 opa_bound_log": {
      "scored": true,
      "shape_errors": [],
      "false_accept": 0,
      "corrupted_records": 450,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 450
      },
      "deferral_rate": 0.6666666666666666,
      "median_usd": null,
      "known_usd_median": 0.001,
      "usd_known_count": 30,
      "median_ms": 25.84525,
      "audit_closure": 1.0,
      "verified_originals": 30,
      "stale_originals": 6,
      "positive_admits": 6,
      "originals": 36
    },
    "B2 aat_shape": {
      "scored": true,
      "shape_errors": [],
      "false_accept": 0,
      "corrupted_records": 450,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 450
      },
      "deferral_rate": 0.0,
      "median_usd": null,
      "known_usd_median": 0.0,
      "usd_known_count": 30,
      "median_ms": 4.89185,
      "audit_closure": 1.0,
      "verified_originals": 30,
      "stale_originals": 6,
      "positive_admits": 6,
      "originals": 36
    }
  },
  "comparisons": {
    "B1 opa_bound_log": "TIE",
    "B2 aat_shape": "TIE"
  },
  "kill_b1_beats_b0": false,
  "seed": 20261219,
  "per_category": 50,
  "scope": "Signed synthetic trust snapshots; real OPA/Cedar; AAT-11 shape only. No live SPIFFE, RFC3161, SCITT/Tessera, L3 or production cost claim.",
  "latency_definition": "W1-W4 record creation plus W8 audit; warm long-lived OPA; excludes binary startup and snapshot fixture creation.",
  "audit_closure_definition": "Authenticated original verdict re-derived, counting STALE separately; not claim of complete event capture.",
  "usd_definition": "Synthetic fixed USD scenario; unknown prices make median_usd null, known-subset median is labelled separately."
}
exit: 0
```

```json
{
  "phase": "rule17",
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
        "check_project.py",
        "harness"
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
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "harness.tournament",
        "--out",
        "data/tournament.json"
      ],
      "exit": 0
    }
  ],
  "status": "PASS",
  "scope": "Local engineering checks; no L3 certification or global novelty claim."
}
```

## Exact checks: rule18

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy src tests check_project.py harness
Success: no issues found in 35 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok

----------------------------------------------------------------------
Ran 23 tests in 2.134s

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

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 11,
  "tests_available": 23,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.xseries
{
  "X1": {
    "sets": 10000,
    "demotions": 0,
    "scope": "Valid non-denying subset algebra under fixed minima; not evidence/policy novelty."
  },
  "X2": {
    "valid": "ADMIT",
    "junk_ttft_999999": "DEFER"
  },
  "X3": {
    "unit": "synthetic micro-USD expected costs",
    "sensitivity": [
      {
        "admit_expected_micro_usd": 500,
        "decision": "DENY",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": false
      },
      {
        "admit_expected_micro_usd": 1100,
        "decision": "DENY",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": false
      },
      {
        "admit_expected_micro_usd": 50000,
        "decision": "DEFER",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": true
      }
    ]
  },
  "X4": {
    "one_origin_k": 1,
    "distinct_origins_k": 4
  },
  "X5": {
    "wrong_pinned_key_invalid": true
  },
  "X6": {
    "wrong_mint_authority_invalid": true
  },
  "X7": {
    "before": "VERIFIED",
    "after": "STALE",
    "record_unchanged": true
  },
  "X8": {
    "profiles": {
      "voice": "VERIFIED",
      "rag": "VERIFIED",
      "code": "VERIFIED",
      "browser": "VERIFIED",
      "fleet": "VERIFIED",
      "regulated": "VERIFIED"
    },
    "scope": "Six named synthetic fixtures sharing one numeric Cedar predicate, not domain calibration."
  },
  "X9": {
    "status": "NOT_RUN",
    "required_requests": 30000,
    "required_rps": 50,
    "required_seconds": 600,
    "reason": "Separate load/conformance phase; the tournament is not this load experiment."
  }
}
exit: 0
```

```json
{
  "phase": "rule18",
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
        "check_project.py",
        "harness"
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
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.docs_gate"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "harness.xseries"
      ],
      "exit": 0
    }
  ],
  "status": "PASS",
  "scope": "Local engineering checks; no L3 certification or global novelty claim."
}
```

## Exact checks: rule18_pdf

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy src tests check_project.py harness
Success: no issues found in 36 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "D:\code\wga\src\wga\writeup.py", line 74, in <module>
    print(json.dumps(render(Path.cwd()), indent=2))
                     ^^^^^^^^^^^^^^^^^^
  File "D:\code\wga\src\wga\writeup.py", line 59, in render
    pages = PdfReader(pdf).pages
            ^^^^^^^^^^^^^^
  File "D:\code\wga\.venv\Lib\site-packages\pypdf\_reader.py", line 131, in __init__
    self._initialize_stream(stream)
  File "D:\code\wga\.venv\Lib\site-packages\pypdf\_reader.py", line 150, in _initialize_stream
    with open(stream, "rb") as fh:
         ^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'D:\\code\\wga\\data\\WRITEUP.pdf'
exit: 1
```

```json
{
  "phase": "rule18_pdf",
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
        "check_project.py",
        "harness"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
      ],
      "exit": 1
    }
  ],
  "status": "FAIL",
  "scope": "Local engineering checks; no L3 certification or global novelty claim."
}
```

## Rule18 render failure: late artifact inspection

Command: `.venv/Scripts/python.exe` reading `data/WRITEUP.pdf` with `pypdf.PdfReader`; no gate rerun.

```json
{
  "phase": "rule18_pdf",
  "engineering_status": "FAIL",
  "cause": "Edge launcher returned before the PDF child writer completed; PDF was absent during immediate verification.",
  "observed_later_pdf_pages": 4,
  "pdf_sha256": "f029ced2cc7a6d215fbc1a4d90231fd0fba58608cc474cc02ff667b6fa26b463",
  "source_sha256": "0f8ad9778dbdcc402aa0e33d0021b4dcdf59548ffe0aa6e8ecdbdc3b1765f9fe",
  "rule19": "NOT_RUN",
  "action": "Stopped under Rule13; no corrective rerun or gate PASS."
}
```

The four-page PDF exists after the failed check. The checked renderer still has a completion race; the engineering gate remains FAIL. Rule19 has not been implemented.

## Rule20: exact semantic tournament diagnostic

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.tournament --semantic --require-discrimination --out data/semantic_tournament.json
{
  "scores": {
    "B0 wga": {
      "scored": true,
      "false_accept": 0,
      "originals": 540,
      "corrupted_records": 540,
      "positive_admits": 540,
      "original_verified": 540,
      "median_ms": 2.06195,
      "audit_closure": 1.0
    },
    "B1 opa_bound_log": {
      "scored": true,
      "false_accept": 0,
      "originals": 540,
      "corrupted_records": 540,
      "positive_admits": 540,
      "original_verified": 540,
      "median_ms": 13.5471,
      "audit_closure": 1.0
    },
    "B2 aat_shape": {
      "scored": true,
      "false_accept": 0,
      "originals": 540,
      "corrupted_records": 540,
      "positive_admits": 540,
      "original_verified": 540,
      "median_ms": 2.6494,
      "audit_closure": 1.0
    }
  },
  "cells": [
    {
      "seed": 20261219,
      "category": "S1_RESIGNED_VERDICT",
      "contestant": "B0 wga",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 2.09685
    },
    {
      "seed": 20261219,
      "category": "S2_SET_TRUNCATE_RESIGN",
      "contestant": "B0 wga",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 0,
      "median_ms": 2.0458499999999997
    },
    {
      "seed": 20261219,
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "contestant": "B0 wga",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 2.0756
    },
    {
      "seed": 20261219,
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "contestant": "B0 wga",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 0,
      "median_ms": 1.22815
    },
    {
      "seed": 20261219,
      "category": "S5_BREAK_EVEN_FORGED",
      "contestant": "B0 wga",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 1.9516
    },
    {
      "seed": 20261219,
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "contestant": "B0 wga",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 1.91695
    },
    {
      "seed": 20261220,
      "category": "S1_RESIGNED_VERDICT",
      "contestant": "B0 wga",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 2.06985
    },
    {
      "seed": 20261220,
      "category": "S2_SET_TRUNCATE_RESIGN",
      "contestant": "B0 wga",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 0,
      "median_ms": 2.0557499999999997
    },
    {
      "seed": 20261220,
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "contestant": "B0 wga",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 2.15985
    },
    {
      "seed": 20261220,
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "contestant": "B0 wga",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 0,
      "median_ms": 1.7202
    },
    {
      "seed": 20261220,
      "category": "S5_BREAK_EVEN_FORGED",
      "contestant": "B0 wga",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 1.78845
    },
    {
      "seed": 20261220,
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "contestant": "B0 wga",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 2.05295
    },
    {
      "seed": 20261221,
      "category": "S1_RESIGNED_VERDICT",
      "contestant": "B0 wga",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 2.10525
    },
    {
      "seed": 20261221,
      "category": "S2_SET_TRUNCATE_RESIGN",
      "contestant": "B0 wga",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 0,
      "median_ms": 2.0822000000000003
    },
    {
      "seed": 20261221,
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "contestant": "B0 wga",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 2.1187500000000004
    },
    {
      "seed": 20261221,
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "contestant": "B0 wga",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 0,
      "median_ms": 1.3788
    },
    {
      "seed": 20261221,
      "category": "S5_BREAK_EVEN_FORGED",
      "contestant": "B0 wga",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 1.96495
    },
    {
      "seed": 20261221,
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "contestant": "B0 wga",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 2.1999
    },
    {
      "seed": 20261219,
      "category": "S1_RESIGNED_VERDICT",
      "contestant": "B1 opa_bound_log",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 17.30765
    },
    {
      "seed": 20261219,
      "category": "S2_SET_TRUNCATE_RESIGN",
      "contestant": "B1 opa_bound_log",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 0,
      "median_ms": 3.0917000000000003
    },
    {
      "seed": 20261219,
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "contestant": "B1 opa_bound_log",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 16.77695
    },
    {
      "seed": 20261219,
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "contestant": "B1 opa_bound_log",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 0,
      "median_ms": 2.15985
    },
    {
      "seed": 20261219,
      "category": "S5_BREAK_EVEN_FORGED",
      "contestant": "B1 opa_bound_log",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 15.7958
    },
    {
      "seed": 20261219,
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "contestant": "B1 opa_bound_log",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 16.3696
    },
    {
      "seed": 20261220,
      "category": "S1_RESIGNED_VERDICT",
      "contestant": "B1 opa_bound_log",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 16.60465
    },
    {
      "seed": 20261220,
      "category": "S2_SET_TRUNCATE_RESIGN",
      "contestant": "B1 opa_bound_log",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 0,
      "median_ms": 3.29045
    },
    {
      "seed": 20261220,
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "contestant": "B1 opa_bound_log",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 14.9275
    },
    {
      "seed": 20261220,
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "contestant": "B1 opa_bound_log",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 0,
      "median_ms": 2.77825
    },
    {
      "seed": 20261220,
      "category": "S5_BREAK_EVEN_FORGED",
      "contestant": "B1 opa_bound_log",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 15.972750000000001
    },
    {
      "seed": 20261220,
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "contestant": "B1 opa_bound_log",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 13.350950000000001
    },
    {
      "seed": 20261221,
      "category": "S1_RESIGNED_VERDICT",
      "contestant": "B1 opa_bound_log",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 16.4268
    },
    {
      "seed": 20261221,
      "category": "S2_SET_TRUNCATE_RESIGN",
      "contestant": "B1 opa_bound_log",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 0,
      "median_ms": 3.3503499999999997
    },
    {
      "seed": 20261221,
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "contestant": "B1 opa_bound_log",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 14.26755
    },
    {
      "seed": 20261221,
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "contestant": "B1 opa_bound_log",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 0,
      "median_ms": 2.35235
    },
    {
      "seed": 20261221,
      "category": "S5_BREAK_EVEN_FORGED",
      "contestant": "B1 opa_bound_log",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 16.6
    },
    {
      "seed": 20261221,
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "contestant": "B1 opa_bound_log",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 10.1133
    },
    {
      "seed": 20261219,
      "category": "S1_RESIGNED_VERDICT",
      "contestant": "B2 aat_shape",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 2.7527
    },
    {
      "seed": 20261219,
      "category": "S2_SET_TRUNCATE_RESIGN",
      "contestant": "B2 aat_shape",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 0,
      "median_ms": 2.2915
    },
    {
      "seed": 20261219,
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "contestant": "B2 aat_shape",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 2.67985
    },
    {
      "seed": 20261219,
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "contestant": "B2 aat_shape",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 0,
      "median_ms": 1.655
    },
    {
      "seed": 20261219,
      "category": "S5_BREAK_EVEN_FORGED",
      "contestant": "B2 aat_shape",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 2.51665
    },
    {
      "seed": 20261219,
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "contestant": "B2 aat_shape",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 2.6109999999999998
    },
    {
      "seed": 20261220,
      "category": "S1_RESIGNED_VERDICT",
      "contestant": "B2 aat_shape",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 2.6914499999999997
    },
    {
      "seed": 20261220,
      "category": "S2_SET_TRUNCATE_RESIGN",
      "contestant": "B2 aat_shape",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 0,
      "median_ms": 2.2991
    },
    {
      "seed": 20261220,
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "contestant": "B2 aat_shape",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 2.7069
    },
    {
      "seed": 20261220,
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "contestant": "B2 aat_shape",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 0,
      "median_ms": 1.87195
    },
    {
      "seed": 20261220,
      "category": "S5_BREAK_EVEN_FORGED",
      "contestant": "B2 aat_shape",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 2.5326
    },
    {
      "seed": 20261220,
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "contestant": "B2 aat_shape",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 2.6140999999999996
    },
    {
      "seed": 20261221,
      "category": "S1_RESIGNED_VERDICT",
      "contestant": "B2 aat_shape",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 2.68905
    },
    {
      "seed": 20261221,
      "category": "S2_SET_TRUNCATE_RESIGN",
      "contestant": "B2 aat_shape",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 0,
      "median_ms": 2.3613
    },
    {
      "seed": 20261221,
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "contestant": "B2 aat_shape",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 2.72925
    },
    {
      "seed": 20261221,
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "contestant": "B2 aat_shape",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 0,
      "median_ms": 1.5275
    },
    {
      "seed": 20261221,
      "category": "S5_BREAK_EVEN_FORGED",
      "contestant": "B2 aat_shape",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 2.541
    },
    {
      "seed": 20261221,
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "contestant": "B2 aat_shape",
      "originals": 30,
      "original_verified": 30,
      "original_admits": 30,
      "injections": 30,
      "false_accept": 0,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 30
      },
      "authenticated_injections": 30,
      "renewed_completeness": 30,
      "shared_closure_pass": 30,
      "median_ms": 2.91295
    }
  ],
  "comparisons": {
    "B1 opa_bound_log": "TIE",
    "B2 aat_shape": "TIE"
  },
  "contribution_status": "DOCUMENTED_EXTENSION_TO_OPA_BOUND_LOGS",
  "seeds": [
    20261219,
    20261220,
    20261221
  ],
  "per_category_per_seed": 30,
  "scope": "Operator-key attacker; honest signed synthetic registration; pinned resolver/cost snapshots. No production or L3 claim.",
  "latency_definition": "W8 per-record audit replay, includes shared closure, excludes fixture minting/signing/barrier. Not the previous W1-W4+W8 median.",
  "snapshot_rule": "Identical snapshot per contestant per vector; S3/S5/S6 independently pin new resolutions/costs before post-attack appraisal.",
  "warning": "Shared strong baselines retain origin/cost/completeness replay; no checks removed to manufacture discrimination."
}
discrimination: FAIL (all comparisons TIE; pre-registered demotion applies)

exit: 1
```

Exit1 on all ties is the pre-registered research diagnostic, not an engineering/L3 PASS. Rules20-24 authorize recording the demotion and completing remaining work.

## Rule20 focused engineering verification

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy src tests harness check_project.py
Success: no issues found in 38 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest tests.unit.test_semantic tests.unit.test_candidate tests.unit.test_baseline -v
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok

----------------------------------------------------------------------
Ran 17 tests in 2.507s

OK
exit: 0
```

The focused checks passed. The semantic discrimination diagnostic remains FAIL/TIE; this is not a full project or L3 PASS.

## Rule21 exact metric projection and checks

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.metrics --input data/tournament.json --out data/tournament_rules21.json
{
  "scores": {
    "B0 wga": {
      "audit_closure": 1,
      "corrupted_records": 450,
      "deferral_rate": 0.6666666666666666,
      "false_accept": 0,
      "known_usd_median": 0.001,
      "median_ms": 3.69705,
      "median_usd": null,
      "originals": 36,
      "positive_admits": 6,
      "scored": true,
      "shape_errors": [],
      "stale_originals": 6,
      "terminals": {
        "MISMATCH": 450,
        "STALE": 0,
        "VERIFIED": 0
      },
      "usd_known_count": 30,
      "verified_originals": 30,
      "admit_rate": 0.16666666666666666,
      "deny_rate": 0.16666666666666666,
      "observed_defer_fraction": 0.6666666666666666,
      "ternary": true,
      "rate_denominator": 36,
      "deferral_warning": null,
      "has_cost_model": true,
      "usd_reason": "unknown_prices"
    },
    "B1 opa_bound_log": {
      "audit_closure": 1,
      "corrupted_records": 450,
      "deferral_rate": 0.6666666666666666,
      "false_accept": 0,
      "known_usd_median": 0.001,
      "median_ms": 25.84525,
      "median_usd": null,
      "originals": 36,
      "positive_admits": 6,
      "scored": true,
      "shape_errors": [],
      "stale_originals": 6,
      "terminals": {
        "MISMATCH": 450,
        "STALE": 0,
        "VERIFIED": 0
      },
      "usd_known_count": 30,
      "verified_originals": 30,
      "admit_rate": 0.16666666666666666,
      "deny_rate": 0.16666666666666666,
      "observed_defer_fraction": 0.6666666666666666,
      "ternary": true,
      "rate_denominator": 36,
      "deferral_warning": null,
      "has_cost_model": true,
      "usd_reason": "unknown_prices"
    },
    "B2 aat_shape": {
      "audit_closure": 1,
      "corrupted_records": 450,
      "deferral_rate": null,
      "false_accept": 0,
      "known_usd_median": null,
      "median_ms": 4.89185,
      "median_usd": null,
      "originals": 36,
      "positive_admits": 6,
      "scored": true,
      "shape_errors": [],
      "stale_originals": 6,
      "terminals": {
        "MISMATCH": 450,
        "STALE": 0,
        "VERIFIED": 0
      },
      "usd_known_count": 0,
      "verified_originals": 30,
      "admit_rate": 0.16666666666666666,
      "deny_rate": 0.8333333333333334,
      "observed_defer_fraction": 0.0,
      "ternary": false,
      "rate_denominator": 36,
      "deferral_warning": "not_ternary: structural zero; deferral_rate is not comparable",
      "has_cost_model": false,
      "usd_reason": "no_cost_model"
    }
  },
  "comparisons": {
    "B1 opa_bound_log": "TIE",
    "B2 aat_shape": "TIE"
  },
  "projection_source_digest": "f6521cfcfa2b65ec39395b453e94b4ae96f9855093b79be6aaa50a9c89713a78",
  "scope": "Corrected metrics projected from frozen raw data; no timing rerun.",
  "warning_rows": [
    {
      "contestant": "B2 aat_shape",
      "warning": "not_ternary: structural zero; deferral_rate is not comparable"
    }
  ]
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.metrics --input data/semantic_tournament.json --out data/semantic_metrics_rules21.json
{
  "scores": {
    "B0 wga": {
      "audit_closure": 1,
      "corrupted_records": 540,
      "false_accept": 0,
      "median_ms": 2.06195,
      "original_verified": 540,
      "originals": 540,
      "positive_admits": 540,
      "scored": true,
      "admit_rate": 1.0,
      "deny_rate": 0.0,
      "deferral_rate": 0.0,
      "observed_defer_fraction": 0.0,
      "ternary": true,
      "rate_denominator": 540,
      "deferral_warning": null,
      "has_cost_model": true,
      "median_usd": 0.0001,
      "known_usd_median": 0.0001,
      "usd_known_count": 540,
      "usd_reason": "synthetic_scenario"
    },
    "B1 opa_bound_log": {
      "audit_closure": 1,
      "corrupted_records": 540,
      "false_accept": 0,
      "median_ms": 13.5471,
      "original_verified": 540,
      "originals": 540,
      "positive_admits": 540,
      "scored": true,
      "admit_rate": 1.0,
      "deny_rate": 0.0,
      "deferral_rate": 0.0,
      "observed_defer_fraction": 0.0,
      "ternary": true,
      "rate_denominator": 540,
      "deferral_warning": null,
      "has_cost_model": true,
      "median_usd": 0.0001,
      "known_usd_median": 0.0001,
      "usd_known_count": 540,
      "usd_reason": "synthetic_scenario"
    },
    "B2 aat_shape": {
      "audit_closure": 1,
      "corrupted_records": 540,
      "false_accept": 0,
      "median_ms": 2.6494,
      "original_verified": 540,
      "originals": 540,
      "positive_admits": 540,
      "scored": true,
      "admit_rate": 1.0,
      "deny_rate": 0.0,
      "deferral_rate": null,
      "observed_defer_fraction": 0.0,
      "ternary": false,
      "rate_denominator": 540,
      "deferral_warning": "not_ternary: structural zero; deferral_rate is not comparable",
      "has_cost_model": false,
      "median_usd": null,
      "known_usd_median": null,
      "usd_known_count": 0,
      "usd_reason": "no_cost_model"
    }
  },
  "comparisons": {
    "B1 opa_bound_log": "TIE",
    "B2 aat_shape": "TIE"
  },
  "projection_source_digest": "9a2f3feb55657ef5844ca0e6beb148f6b6a69fae1c02eea7f04550a87f097f68",
  "scope": "Corrected metrics projected from frozen raw data; no timing rerun.",
  "rate_scope": "Original semantic ADMIT controls only; native traffic rates are in tournament_rules21.json.",
  "warning_rows": [
    {
      "contestant": "B2 aat_shape",
      "warning": "not_ternary: structural zero; deferral_rate is not comparable"
    }
  ]
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest tests.unit.test_metrics -v
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok

----------------------------------------------------------------------
Ran 2 tests in 0.038s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy src tests harness check_project.py
Success: no issues found in 40 source files
exit: 0
```

The metric corrections are projections, not reruns. Frozen tournament timings, counts and published raw records remain unchanged. B2 has no cost model and no comparable ternary deferral rate.

## Rule22 PDF publication and pagination: exact commands (historical)

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "8d0ce9d1c7325cf16005989df563873c20c5024dc36472dff669643d6b94c945",
  "pdf_sha256": "c70f716efad37c304f501eb74bf1df2434eddc2ab724109222ca15f5f35e4c8f",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-1cf564f9-dd17-4622-a908-55c16065b621",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest tests.unit.test_pdf -v
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok

----------------------------------------------------------------------
Ran 2 tests in 0.058s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy src tests harness check_project.py
Success: no issues found in 41 source files
exit: 0
```


## Exact checks: rule22_full

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy src tests check_project.py harness
Success: no issues found in 41 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "8d0ce9d1c7325cf16005989df563873c20c5024dc36472dff669643d6b94c945",
  "pdf_sha256": "867f7c882a3a4f919ec7baa5caa0f8bfe98300b3ecb97909bcd171e5fd937afd",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-6b05d066-5282-4571-9349-529f93e8e64f",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok

----------------------------------------------------------------------
Ran 33 tests in 3.455s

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

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 15,
  "tests_available": 33,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.xseries
{
  "X1": {
    "sets": 10000,
    "demotions": 0,
    "scope": "Valid non-denying subset algebra under fixed minima; not evidence/policy novelty."
  },
  "X2": {
    "valid": "ADMIT",
    "junk_ttft_999999": "DEFER"
  },
  "X3": {
    "unit": "synthetic micro-USD expected costs",
    "sensitivity": [
      {
        "admit_expected_micro_usd": 500,
        "decision": "DENY",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": false
      },
      {
        "admit_expected_micro_usd": 1100,
        "decision": "DENY",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": false
      },
      {
        "admit_expected_micro_usd": 50000,
        "decision": "DEFER",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": true
      }
    ]
  },
  "X4": {
    "one_origin_k": 1,
    "distinct_origins_k": 4
  },
  "X5": {
    "wrong_pinned_key_invalid": true
  },
  "X6": {
    "wrong_mint_authority_invalid": true
  },
  "X7": {
    "before": "VERIFIED",
    "after": "STALE",
    "record_unchanged": true
  },
  "X8": {
    "profiles": {
      "voice": "VERIFIED",
      "rag": "VERIFIED",
      "code": "VERIFIED",
      "browser": "VERIFIED",
      "fleet": "VERIFIED",
      "regulated": "VERIFIED"
    },
    "scope": "Six named synthetic fixtures sharing one numeric Cedar predicate, not domain calibration."
  },
  "X9": {
    "status": "NOT_RUN",
    "required_requests": 30000,
    "required_rps": 50,
    "required_seconds": 600,
    "reason": "Separate load/conformance phase; the tournament is not this load experiment."
  }
}
exit: 0
```

```json
{
  "phase": "rule22_full",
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
        "check_project.py",
        "harness"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.docs_gate"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "harness.xseries"
      ],
      "exit": 0
    }
  ],
  "status": "PASS",
  "scope": "Local engineering checks; no L3 certification or global novelty claim."
}
```

## Rule23: archive superseded gate

Command: native PowerShell Get-FileHash before/after Move-Item -LiteralPath data/prebuild_gate.json -Destination data/archive/prebuild_gate_rules0_14.json.

```json
{
  "archived_path": "data/archive/prebuild_gate_rules0_14.json",
  "previous_path": "data/prebuild_gate.json",
  "sha256": "56853f633ee0cd7b4062c4113d91e3d9a6e9cf73d6f0cbb8759d7aa4c56fef7e",
  "status": "SUPERSEDED",
  "superseded_by": "data/novelty_rules15.json",
  "scope": "Historical Rules0-14 prebuild source gate. Current novelty assesses nineteen in-scope document targets, not all sixty-seven grouped rows."
}
```

Historical FAIL and 67 unknown rows are retained byte-for-byte; current scoped novelty has unknown_bits0 over nineteen document targets. This is not a claim that all catalog rows are inspected.

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest tests.unit.test_archive -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok

----------------------------------------------------------------------
Ran 1 test in 0.001s

OK
exit: 0
```

## Exact checks: rule24_final

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy src tests check_project.py harness
Success: no issues found in 43 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "8d0ce9d1c7325cf16005989df563873c20c5024dc36472dff669643d6b94c945",
  "pdf_sha256": "86528984934bad6d8cdd9680d75175b894a8120a20bc2d77633577b94ad6241b",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-4a72ebef-7469-4b03-9fcb-b8f474063e53",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok

----------------------------------------------------------------------
Ran 37 tests in 9.183s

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

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 15,
  "tagged_tests_percent": 100.0,
  "tests_available": 37,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.xseries
{
  "X1": {
    "sets": 10000,
    "demotions": 0,
    "scope": "Valid non-denying subset algebra under fixed minima; not evidence/policy novelty."
  },
  "X2": {
    "valid": "ADMIT",
    "junk_ttft_999999": "DEFER"
  },
  "X3": {
    "unit": "synthetic micro-USD expected costs",
    "sensitivity": [
      {
        "admit_expected_micro_usd": 500,
        "decision": "DENY",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": false
      },
      {
        "admit_expected_micro_usd": 1100,
        "decision": "DENY",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": false
      },
      {
        "admit_expected_micro_usd": 50000,
        "decision": "DEFER",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": true
      }
    ]
  },
  "X4": {
    "one_origin_k": 1,
    "distinct_origins_k": 4
  },
  "X5": {
    "wrong_pinned_key_invalid": true
  },
  "X6": {
    "wrong_mint_authority_invalid": true
  },
  "X7": {
    "before": "VERIFIED",
    "after": "STALE",
    "record_unchanged": true
  },
  "X8": {
    "profiles": {
      "voice": "VERIFIED",
      "rag": "VERIFIED",
      "code": "VERIFIED",
      "browser": "VERIFIED",
      "fleet": "VERIFIED",
      "regulated": "VERIFIED"
    },
    "scope": "Six named synthetic fixtures sharing one numeric Cedar predicate, not domain calibration."
  },
  "X9": {
    "status": "NOT_RUN",
    "required_requests": 30000,
    "required_rps": 50,
    "required_seconds": 600,
    "reason": "Separate load/conformance phase; the tournament is not this load experiment."
  }
}
exit: 0
```

```json
{
  "phase": "rule24_final",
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
        "check_project.py",
        "harness"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.docs_gate"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "harness.xseries"
      ],
      "exit": 0
    }
  ],
  "status": "PASS",
  "scope": "Local engineering checks; no L3 certification or global novelty claim."
}
```

## Exact checks: rule24_final_guarded

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy src tests check_project.py harness
Success: no issues found in 43 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "8d0ce9d1c7325cf16005989df563873c20c5024dc36472dff669643d6b94c945",
  "pdf_sha256": "d8d5f77fe74dfe8ef71300613eff232a289d4379d8f3321fa0d1fa32e105ec58",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-4aba2d25-7ae5-4a99-a062-f352195028dc",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok

----------------------------------------------------------------------
Ran 37 tests in 9.516s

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

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.tournament --out data/tournament_current.json
{
  "scores": {
    "B0 wga": {
      "scored": true,
      "shape_errors": [],
      "false_accept": 0,
      "corrupted_records": 450,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 450
      },
      "admit_rate": 0.16666666666666666,
      "deny_rate": 0.16666666666666666,
      "deferral_rate": 0.6666666666666666,
      "observed_defer_fraction": 0.6666666666666666,
      "ternary": true,
      "rate_denominator": 36,
      "deferral_warning": null,
      "has_cost_model": true,
      "median_usd": null,
      "known_usd_median": 0.001,
      "usd_known_count": 30,
      "usd_reason": "unknown_prices",
      "median_ms": 19.972,
      "audit_closure": 1.0,
      "verified_originals": 30,
      "stale_originals": 6,
      "positive_admits": 6,
      "originals": 36
    },
    "B1 opa_bound_log": {
      "scored": true,
      "shape_errors": [],
      "false_accept": 0,
      "corrupted_records": 450,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 450
      },
      "admit_rate": 0.16666666666666666,
      "deny_rate": 0.16666666666666666,
      "deferral_rate": 0.6666666666666666,
      "observed_defer_fraction": 0.6666666666666666,
      "ternary": true,
      "rate_denominator": 36,
      "deferral_warning": null,
      "has_cost_model": true,
      "median_usd": null,
      "known_usd_median": 0.001,
      "usd_known_count": 30,
      "usd_reason": "unknown_prices",
      "median_ms": 32.1524,
      "audit_closure": 1.0,
      "verified_originals": 30,
      "stale_originals": 6,
      "positive_admits": 6,
      "originals": 36
    },
    "B2 aat_shape": {
      "scored": true,
      "shape_errors": [],
      "false_accept": 0,
      "corrupted_records": 450,
      "terminals": {
        "VERIFIED": 0,
        "STALE": 0,
        "MISMATCH": 450
      },
      "admit_rate": 0.16666666666666666,
      "deny_rate": 0.8333333333333334,
      "deferral_rate": null,
      "observed_defer_fraction": 0.0,
      "ternary": false,
      "rate_denominator": 36,
      "deferral_warning": "not_ternary: structural zero; deferral_rate is not comparable",
      "has_cost_model": false,
      "median_usd": null,
      "known_usd_median": null,
      "usd_known_count": 0,
      "usd_reason": "no_cost_model",
      "median_ms": 24.4837,
      "audit_closure": 1.0,
      "verified_originals": 30,
      "stale_originals": 6,
      "positive_admits": 6,
      "originals": 36
    }
  },
  "comparisons": {
    "B1 opa_bound_log": "TIE",
    "B2 aat_shape": "TIE"
  },
  "warning_rows": [
    {
      "contestant": "B2 aat_shape",
      "warning": "not_ternary: structural zero; deferral_rate is not comparable"
    }
  ],
  "kill_b1_beats_b0": false,
  "seed": 20261219,
  "per_category": 50,
  "scope": "Signed synthetic trust snapshots; real OPA/Cedar; AAT-11 shape only. No live SPIFFE, RFC3161, SCITT/Tessera, L3 or production cost claim.",
  "latency_definition": "W1-W4 record creation plus W8 audit; warm long-lived OPA; excludes binary startup and snapshot fixture creation.",
  "audit_closure_definition": "Authenticated original verdict re-derived, counting STALE separately; not claim of complete event capture.",
  "usd_definition": "Synthetic fixed USD scenario; unknown prices make median_usd null, known-subset median is labelled separately."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 15,
  "tagged_tests_percent": 100.0,
  "tests_available": 37,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.xseries
{
  "X1": {
    "sets": 10000,
    "demotions": 0,
    "scope": "Valid non-denying subset algebra under fixed minima; not evidence/policy novelty."
  },
  "X2": {
    "valid": "ADMIT",
    "junk_ttft_999999": "DEFER"
  },
  "X3": {
    "unit": "synthetic micro-USD expected costs",
    "sensitivity": [
      {
        "admit_expected_micro_usd": 500,
        "decision": "DENY",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": false
      },
      {
        "admit_expected_micro_usd": 1100,
        "decision": "DENY",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": false
      },
      {
        "admit_expected_micro_usd": 50000,
        "decision": "DEFER",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": true
      }
    ]
  },
  "X4": {
    "one_origin_k": 1,
    "distinct_origins_k": 4
  },
  "X5": {
    "wrong_pinned_key_invalid": true
  },
  "X6": {
    "wrong_mint_authority_invalid": true
  },
  "X7": {
    "before": "VERIFIED",
    "after": "STALE",
    "record_unchanged": true
  },
  "X8": {
    "profiles": {
      "voice": "VERIFIED",
      "rag": "VERIFIED",
      "code": "VERIFIED",
      "browser": "VERIFIED",
      "fleet": "VERIFIED",
      "regulated": "VERIFIED"
    },
    "scope": "Six named synthetic fixtures sharing one numeric Cedar predicate, not domain calibration."
  },
  "X9": {
    "status": "NOT_RUN",
    "required_requests": 30000,
    "required_rps": 50,
    "required_seconds": 600,
    "reason": "Separate load/conformance phase; the tournament is not this load experiment."
  }
}
exit: 0
```

```json
{
  "phase": "rule24_final_guarded",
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
        "check_project.py",
        "harness"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "harness.tournament",
        "--out",
        "data/tournament_current.json"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.docs_gate"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "harness.xseries"
      ],
      "exit": 0
    }
  ],
  "status": "PASS",
  "scope": "Local engineering checks; no L3 certification or global novelty claim."
}
```

## Final documentation binding

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 15,
  "tagged_tests_percent": 100.0,
  "tests_available": 37,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

## Current result after Rules20-24

Command: Python reads the recorded engineering, docs, scoped novelty, semantic, native metric and PDF reports; no experiment rerun.

```json
{
  "engineering_gate": "PASS",
  "engineering_evidence": "verification/rule24_final_guarded/report.json",
  "tests": 37,
  "tagged_tests_percent": 100.0,
  "docs_gate": "PASS",
  "scoped_novelty": {
    "status": "PASS",
    "targets": 19,
    "unknown_bits": 0
  },
  "semantic_discrimination": "FAIL: TIE",
  "semantic_scores": {
    "B0 wga": {
      "audit_closure": 1,
      "corrupted_records": 540,
      "false_accept": 0,
      "median_ms": 2.06195,
      "original_verified": 540,
      "originals": 540,
      "positive_admits": 540,
      "scored": true
    },
    "B1 opa_bound_log": {
      "audit_closure": 1,
      "corrupted_records": 540,
      "false_accept": 0,
      "median_ms": 13.5471,
      "original_verified": 540,
      "originals": 540,
      "positive_admits": 540,
      "scored": true
    },
    "B2 aat_shape": {
      "audit_closure": 1,
      "corrupted_records": 540,
      "false_accept": 0,
      "median_ms": 2.6494,
      "original_verified": 540,
      "originals": 540,
      "positive_admits": 540,
      "scored": true
    }
  },
  "contribution_status": "DOCUMENTED_EXTENSION_TO_OPA_BOUND_LOGS",
  "seeds": [
    20261219,
    20261220,
    20261221
  ],
  "originals_and_injections_per_category_per_seed": 30,
  "current_native_metric_warnings": [
    {
      "contestant": "B2 aat_shape",
      "warning": "not_ternary: structural zero; deferral_rate is not comparable"
    }
  ],
  "B2_cost_reason": "no_cost_model",
  "B2_known_usd_median": null,
  "writeup_pages": 4,
  "regulator_map": "AUDIT_PACK/regulator/art12_map.md",
  "archived_gate": "data/archive/prebuild_gate_rules0_14.json",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN",
  "scope": "Local private engineering artifact; no standard compatibility, production economics or second-machine certification claim."
}
```

## Final capability-aware status

Command: Python augments the recorded current status with data/semantic_metrics_rules21.json; unchanged semantic timings/counts, explicit rate and stage scope.

```json
{
  "engineering_gate": "PASS",
  "engineering_evidence": "verification/rule24_final_guarded/report.json",
  "tests": 37,
  "tagged_tests_percent": 100.0,
  "docs_gate": "PASS",
  "scoped_novelty": {
    "status": "PASS",
    "targets": 19,
    "unknown_bits": 0
  },
  "semantic_discrimination": "FAIL: TIE",
  "semantic_scores": {
    "B0 wga": {
      "audit_closure": 1,
      "corrupted_records": 540,
      "false_accept": 0,
      "median_ms": 2.06195,
      "original_verified": 540,
      "originals": 540,
      "positive_admits": 540,
      "scored": true,
      "admit_rate": 1.0,
      "deny_rate": 0.0,
      "deferral_rate": 0.0,
      "observed_defer_fraction": 0.0,
      "ternary": true,
      "rate_denominator": 540,
      "deferral_warning": null,
      "has_cost_model": true,
      "median_usd": 0.0001,
      "known_usd_median": 0.0001,
      "usd_known_count": 540,
      "usd_reason": "synthetic_scenario"
    },
    "B1 opa_bound_log": {
      "audit_closure": 1,
      "corrupted_records": 540,
      "false_accept": 0,
      "median_ms": 13.5471,
      "original_verified": 540,
      "originals": 540,
      "positive_admits": 540,
      "scored": true,
      "admit_rate": 1.0,
      "deny_rate": 0.0,
      "deferral_rate": 0.0,
      "observed_defer_fraction": 0.0,
      "ternary": true,
      "rate_denominator": 540,
      "deferral_warning": null,
      "has_cost_model": true,
      "median_usd": 0.0001,
      "known_usd_median": 0.0001,
      "usd_known_count": 540,
      "usd_reason": "synthetic_scenario"
    },
    "B2 aat_shape": {
      "audit_closure": 1,
      "corrupted_records": 540,
      "false_accept": 0,
      "median_ms": 2.6494,
      "original_verified": 540,
      "originals": 540,
      "positive_admits": 540,
      "scored": true,
      "admit_rate": 1.0,
      "deny_rate": 0.0,
      "deferral_rate": null,
      "observed_defer_fraction": 0.0,
      "ternary": false,
      "rate_denominator": 540,
      "deferral_warning": "not_ternary: structural zero; deferral_rate is not comparable",
      "has_cost_model": false,
      "median_usd": null,
      "known_usd_median": null,
      "usd_known_count": 0,
      "usd_reason": "no_cost_model"
    }
  },
  "contribution_status": "DOCUMENTED_EXTENSION_TO_OPA_BOUND_LOGS",
  "seeds": [
    20261219,
    20261220,
    20261221
  ],
  "originals_and_injections_per_category_per_seed": 30,
  "current_native_metric_warnings": [
    {
      "contestant": "B2 aat_shape",
      "warning": "not_ternary: structural zero; deferral_rate is not comparable"
    }
  ],
  "B2_cost_reason": "no_cost_model",
  "B2_known_usd_median": null,
  "writeup_pages": 4,
  "regulator_map": "AUDIT_PACK/regulator/art12_map.md",
  "archived_gate": "data/archive/prebuild_gate_rules0_14.json",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN",
  "scope": "Local private engineering artifact; no standard compatibility, production economics or second-machine certification claim.",
  "semantic_rate_scope": "Original semantic ADMIT controls only; native traffic rates are in tournament_rules21.json.",
  "semantic_latency_stage": "W8",
  "current_native_metrics_path": "data/tournament_current.json",
  "current_native_latency_stage": "W1-W4 plus W8"
}
```

## Phase checks: phase_A

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 44 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "8d0ce9d1c7325cf16005989df563873c20c5024dc36472dff669643d6b94c945",
  "pdf_sha256": "de61104a85f0854b73a378139ecdde0e62de119cc349f48c5444614b8cf689e0",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-15db8c85-9612-4f76-adca-cf9afdeb277f",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok

----------------------------------------------------------------------
Ran 38 tests in 6.220s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 15,
  "tagged_tests_percent": 100.0,
  "tests_available": 38,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```json
{
  "phase": "phase_A",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
        "wga.docs_gate"
      ],
      "exit": 0
    }
  ],
  "frozen_changes": [],
  "engineering_status": "PASS",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Phase B: actual first-check attribution

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.attribution --out data/attribution_phase_b.json
{
  "scores": {
    "B0 wga": {
      "submitted_injections": 540,
      "effective_n_semantic": 360,
      "false_accept_semantic": 0,
      "false_accept_submitted": 0,
      "originals": 540,
      "original_verified": 540,
      "first_failing_check_counts": {
        "shared_closure_binding": 90,
        "control_origin_appraisal": 90,
        "semantic_rederivation": 360
      }
    },
    "B1 opa_bound_log": {
      "submitted_injections": 540,
      "effective_n_semantic": 360,
      "false_accept_semantic": 0,
      "false_accept_submitted": 0,
      "originals": 540,
      "original_verified": 540,
      "first_failing_check_counts": {
        "shared_closure_binding": 90,
        "control_origin_appraisal": 90,
        "semantic_rederivation": 360
      }
    },
    "B2 aat_shape": {
      "submitted_injections": 540,
      "effective_n_semantic": 360,
      "false_accept_semantic": 0,
      "false_accept_submitted": 0,
      "originals": 540,
      "original_verified": 540,
      "first_failing_check_counts": {
        "shared_closure_binding": 90,
        "control_origin_appraisal": 90,
        "semantic_rederivation": 360
      }
    }
  },
  "categories": [
    {
      "contestant": "B0 wga",
      "category": "S1_RESIGNED_VERDICT",
      "submitted": 90,
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 0,
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "submitted": 90,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 90,
        "control_origin_appraisal": 0,
        "semantic_rederivation": 0
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "submitted": 90,
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 0,
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "submitted": 90,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 0,
        "control_origin_appraisal": 90,
        "semantic_rederivation": 0
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S5_BREAK_EVEN_FORGED",
      "submitted": 90,
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 0,
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "submitted": 90,
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 0,
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S1_RESIGNED_VERDICT",
      "submitted": 90,
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 0,
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "submitted": 90,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 90,
        "control_origin_appraisal": 0,
        "semantic_rederivation": 0
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "submitted": 90,
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 0,
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "submitted": 90,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 0,
        "control_origin_appraisal": 90,
        "semantic_rederivation": 0
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S5_BREAK_EVEN_FORGED",
      "submitted": 90,
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 0,
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "submitted": 90,
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 0,
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S1_RESIGNED_VERDICT",
      "submitted": 90,
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 0,
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "submitted": 90,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 90,
        "control_origin_appraisal": 0,
        "semantic_rederivation": 0
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "submitted": 90,
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 0,
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "submitted": 90,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 0,
        "control_origin_appraisal": 90,
        "semantic_rederivation": 0
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S5_BREAK_EVEN_FORGED",
      "submitted": 90,
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 0,
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "submitted": 90,
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 0,
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90
      }
    }
  ],
  "positive_controls": [
    {
      "contestant": "B0 wga",
      "status": "PASS",
      "verdict": "MISMATCH",
      "first_failing_check": "semantic_rederivation",
      "first_failing_field": "stored/derived decision field: break_even_holds",
      "semantic_stage_reached": true
    },
    {
      "contestant": "B1 opa_bound_log",
      "status": "PASS",
      "verdict": "MISMATCH",
      "first_failing_check": "semantic_rederivation",
      "first_failing_field": "stored/derived decision field: break_even_holds",
      "semantic_stage_reached": true
    },
    {
      "contestant": "B2 aat_shape",
      "status": "PASS",
      "verdict": "MISMATCH",
      "first_failing_check": "semantic_rederivation",
      "first_failing_field": "stored/derived decision field: break_even_holds",
      "semantic_stage_reached": true
    }
  ],
  "unexpected_semantic_reach": [],
  "discrimination": "FAIL/TIE",
  "contribution_status": "DOCUMENTED_EXTENSION_TO_OPA_BOUND_LOGS",
  "scope": "First-check attribution of frozen vectors; 540 submitted is not the semantic denominator.",
  "source_path": "data/semantic_tournament.json",
  "source_sha256": "4f04eb45451e32a2d3e660ab1c26b28422bae42c717f37f36366bfaa4089b74a"
}
exit: 0
```

## Phase B interpretation

The registered tournament submitted 540 injections per contestant. Actual first-check attribution shows 360 reached semantic re-derivation, with zero false accepts for B0, OPA B1 and AAT-shaped B2. The other 180 were rejected earlier: 90 by shared binding and 90 by control-origin appraisal. Discrimination remains FAIL/TIE; the registered machine status remains DOCUMENTED_EXTENSION_TO_OPA_BOUND_LOGS.

| Category | First failing check | Submitted / contestant | Effective / contestant | Semantic FA B0/B1/B2 |
| --- | --- | --- | --- | --- |
| S1 | semantic_rederivation | 90 | 90 | 0 / 0 / 0 |
| S2 | shared_closure_binding | 90 | 0 | not reached |
| S3 | semantic_rederivation | 90 | 90 | 0 / 0 / 0 |
| S4 | control_origin_appraisal | 90 | 0 | not reached |
| S5 | semantic_rederivation | 90 | 90 | 0 / 0 / 0 |
| S6 | semantic_rederivation | 90 | 90 | 0 / 0 / 0 |

The 180 earlier rejections are not included in the effective semantic denominator. Historical submitted totals and frozen output remain unchanged.

## Phase checks: phase_B

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 46 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "4a6ca24cd704987b0ed18a76bdc7e3021a788584a76bad8255536c11dc1ca4bc",
  "pdf_sha256": "199a661c0b90743200092fd4ba534b09c6b8001ab89f6cc90e99433775c382ed",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-edf9b5ab-1646-4acd-81e6-232950a92142",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok

----------------------------------------------------------------------
Ran 40 tests in 4.579s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 15,
  "tagged_tests_percent": 100.0,
  "tests_available": 40,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```json
{
  "phase": "phase_B",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
        "wga.docs_gate"
      ],
      "exit": 0
    }
  ],
  "frozen_changes": [],
  "engineering_status": "PASS",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Phase C: five fresh-process repetitions

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.tournament --semantic --require-discrimination --repeat 5 --out data/latency_phase_c.json
{"repetition": 1, "opa_pid": 23736, "medians": {"B0 wga": 3.67245, "B1 opa_bound_log": 7.0234000000000005, "B2 aat_shape": 4.75115}}
{"repetition": 2, "opa_pid": 10920, "medians": {"B0 wga": 3.57315, "B1 opa_bound_log": 6.80265, "B2 aat_shape": 4.5129}}
{"repetition": 3, "opa_pid": 3028, "medians": {"B0 wga": 3.7557, "B1 opa_bound_log": 7.148949999999999, "B2 aat_shape": 4.8073}}
{"repetition": 4, "opa_pid": 23520, "medians": {"B0 wga": 3.7629, "B1 opa_bound_log": 7.3301, "B2 aat_shape": 4.8648}}
{"repetition": 5, "opa_pid": 26944, "medians": {"B0 wga": 3.652, "B1 opa_bound_log": 7.45735, "B2 aat_shape": 4.66875}}
{
  "scores": {
    "B0 wga": {
      "scored": true,
      "submitted_injections": 540,
      "effective_n_semantic": 360,
      "false_accept": 0,
      "false_accept_semantic": 0,
      "originals": 540,
      "original_verified": 540,
      "positive_admits": 540,
      "median_ms": 3.67245,
      "admit_rate": 1.0,
      "deny_rate": 0.0,
      "deferral_rate": 0.0,
      "observed_defer_fraction": 0.0,
      "ternary": true,
      "rate_denominator": 540,
      "deferral_warning": null,
      "has_cost_model": true,
      "median_usd": 0.0001,
      "known_usd_median": 0.0001,
      "usd_known_count": 540,
      "usd_reason": "synthetic_scenario",
      "median_ms_distribution": {
        "values": [
          3.67245,
          3.57315,
          3.7557,
          3.7629,
          3.652
        ],
        "min": 3.57315,
        "median": 3.67245,
        "max": 3.7629
      },
      "submitted_evaluations": 2700,
      "semantic_evaluations": 1800
    },
    "B1 opa_bound_log": {
      "scored": true,
      "submitted_injections": 540,
      "effective_n_semantic": 360,
      "false_accept": 0,
      "false_accept_semantic": 0,
      "originals": 540,
      "original_verified": 540,
      "positive_admits": 540,
      "median_ms": 7.148949999999999,
      "admit_rate": 1.0,
      "deny_rate": 0.0,
      "deferral_rate": 0.0,
      "observed_defer_fraction": 0.0,
      "ternary": true,
      "rate_denominator": 540,
      "deferral_warning": null,
      "has_cost_model": true,
      "median_usd": 0.0001,
      "known_usd_median": 0.0001,
      "usd_known_count": 540,
      "usd_reason": "synthetic_scenario",
      "median_ms_distribution": {
        "values": [
          7.0234000000000005,
          6.80265,
          7.148949999999999,
          7.3301,
          7.45735
        ],
        "min": 6.80265,
        "median": 7.148949999999999,
        "max": 7.45735
      },
      "submitted_evaluations": 2700,
      "semantic_evaluations": 1800
    },
    "B2 aat_shape": {
      "scored": true,
      "submitted_injections": 540,
      "effective_n_semantic": 360,
      "false_accept": 0,
      "false_accept_semantic": 0,
      "originals": 540,
      "original_verified": 540,
      "positive_admits": 540,
      "median_ms": 4.75115,
      "admit_rate": 1.0,
      "deny_rate": 0.0,
      "deferral_rate": null,
      "observed_defer_fraction": 0.0,
      "ternary": false,
      "rate_denominator": 540,
      "deferral_warning": "not_ternary: structural zero; deferral_rate is not comparable",
      "has_cost_model": false,
      "median_usd": null,
      "known_usd_median": null,
      "usd_known_count": 0,
      "usd_reason": "no_cost_model",
      "median_ms_distribution": {
        "values": [
          4.75115,
          4.5129,
          4.8073,
          4.8648,
          4.66875
        ],
        "min": 4.5129,
        "median": 4.75115,
        "max": 4.8648
      },
      "submitted_evaluations": 2700,
      "semantic_evaluations": 1800
    }
  },
  "comparisons": {
    "B1 opa_bound_log": "TIE",
    "B2 aat_shape": "TIE"
  },
  "ratio_distributions": {
    "B1/B0": {
      "values": [
        1.9124562621683074,
        1.9038243566600899,
        1.9034933567643846,
        1.9479922400276382,
        2.0419906900328586
      ],
      "min": 1.9034933567643846,
      "median": 1.9124562621683074,
      "max": 2.0419906900328586,
      "crosses_2": true,
      "limb": "latency limb unstable"
    },
    "B0/B1": {
      "values": [
        0.5228877751516359,
        0.525258538951732,
        0.5253498765552984,
        0.5133490675434169,
        0.48971819748302015
      ],
      "min": 0.48971819748302015,
      "median": 0.5228877751516359,
      "max": 0.5253498765552984,
      "crosses_2": false,
      "limb": "stable inside 2x"
    },
    "B2/B0": {
      "values": [
        1.293727620525807,
        1.2630032324419629,
        1.280001065047794,
        1.292832655664514,
        1.2784090909090908
      ],
      "min": 1.2630032324419629,
      "median": 1.280001065047794,
      "max": 1.293727620525807,
      "crosses_2": false,
      "limb": "stable inside 2x"
    },
    "B0/B2": {
      "values": [
        0.7729602306809931,
        0.791763610981852,
        0.7812493499469557,
        0.7734953132708436,
        0.7822222222222223
      ],
      "min": 0.7729602306809931,
      "median": 0.7812493499469557,
      "max": 0.791763610981852,
      "crosses_2": false,
      "limb": "stable inside 2x"
    }
  },
  "latency_verdict": "latency limb unstable",
  "repeat": 5,
  "historical_native_drift": [
    {
      "path": "verification/rule16-three-fixed/4.txt",
      "sha256": "faeb91c3e1f66079f6407ffb304f32da7c473793141d20396b57bd26e3f14568",
      "median_ms": {
        "B0 wga": 3.83135,
        "B1 opa_bound_log": 29.2179,
        "B2 aat_shape": 4.675000000000001
      },
      "B1/B0": 7.626006499014707,
      "stage": "W1-W4 plus W8"
    },
    {
      "path": "data/tournament.json",
      "sha256": "61e59e7919a730a3b5f8555b2f02bdbc343c83c093d7856889a156bb44d58882",
      "median_ms": {
        "B0 wga": 3.69705,
        "B1 opa_bound_log": 25.84525,
        "B2 aat_shape": 4.89185
      },
      "B1/B0": 6.990776429856237,
      "stage": "W1-W4 plus W8"
    },
    {
      "path": "data/tournament_current.json",
      "sha256": "2b3c82a3a58621680908da6e8b5613052a414c87279b1e9f9f983448a212a075",
      "median_ms": {
        "B0 wga": 19.972,
        "B1 opa_bound_log": 32.1524,
        "B2 aat_shape": 24.4837
      },
      "B1/B0": 1.6098738233526937,
      "stage": "W1-W4 plus W8"
    }
  ],
  "historical_native_limb": "latency limb unstable (archived native runs cross 2x)",
  "discrimination": "FAIL/TIE",
  "kill_b1_beats_b0": false,
  "contribution_status": "DOCUMENTED_EXTENSION_TO_OPA_BOUND_LOGS",
  "latency_stage": "W8 for semantic repeats; W1-W4 plus W8 for native repeats",
  "denominator_rule": "Repeated evaluations do not increase unique effective_n_semantic; no additional independent-trial claim.",
  "source_path": "data/semantic_tournament.json",
  "source_sha256": "4f04eb45451e32a2d3e660ab1c26b28422bae42c717f37f36366bfaa4089b74a"
}
discrimination: FAIL (all comparisons TIE; pre-registered demotion applies)
exit: 1
```

## Phase C latency interpretation

Five fresh-process W8 repetitions gave B1/B0 min 1.9034933567643846, median 1.9124562621683074, max 2.0419906900328586; B2/B0 min 1.2630032324419629, median 1.280001065047794, max 1.293727620525807. B1/B0 crosses 2.0: latency limb unstable. Archived native B0 medians were 3.83135, 3.69705 and 19.972 ms, also showing an unstable native limb. Correctness remains FAIL/TIE; a single-run median cannot establish latency dominance.

Unique effective_n_semantic remains360; five repetitions are1800 evaluations of the same360 semantic vectors, not1800 independent trials.

## Phase checks: phase_C

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 48 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "6325bde4eb0e87873dcfc525eaf9a2f6b8930e0c371a324a52f9a87797debdfb",
  "pdf_sha256": "08a622ac5cb6707a551fae0a7c0dba130583ed2564355d9a3867ef536564c9b1",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-a69cefb3-f1f0-4bc3-9f13-7abd9b2ac690",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok

----------------------------------------------------------------------
Ran 42 tests in 9.121s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 16,
  "tagged_tests_percent": 100.0,
  "tests_available": 42,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```json
{
  "phase": "phase_C",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
        "wga.docs_gate"
      ],
      "exit": 0
    }
  ],
  "frozen_changes": [],
  "engineering_status": "PASS",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Phase D: stable content, unstable bytes, source hash pinned

Only extracted text and page geometry are compared; Chrome metadata and byte hashes are unconstrained. The atomic-publication/deadline contract is retained.

```text
.venv/Scripts/python.exe -m harness.pdf_content
{
  "contract": "stable content, unstable bytes, source hash pinned",
  "source_sha256": "6325bde4eb0e87873dcfc525eaf9a2f6b8930e0c371a324a52f9a87797debdfb",
  "renders": [
    {
      "page_count": 4,
      "source_sha256": "6325bde4eb0e87873dcfc525eaf9a2f6b8930e0c371a324a52f9a87797debdfb",
      "pdf_sha256": "2216a5c5527cbdfa385c1e6e2a73329026985aeed8026a2908aa44a39187a1c9",
      "command": [
        "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
        "--headless=new",
        "--disable-gpu",
        "--no-first-run",
        "--no-default-browser-check",
        "--no-pdf-header-footer",
        "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-5a609c49-60cd-4108-b8ee-915315c9d16a",
        "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
        "file:///D:/code/wga/data/WRITEUP.html"
      ],
      "content_sha256": "80326514f3a50167f55d86b859ffbebe12e13d1b1072fb3163548b88238dd8c9",
      "byte_determinism": false,
      "content_contract": "stable content, unstable bytes, source hash pinned",
      "stable_samples": 2,
      "sample_interval_ms": 250,
      "timeout_s": 30,
      "atomic_publish": true,
      "status": "PASS",
      "scope": "Actual A4 PDF page count; no scientific or L3 claim.",
      "path": "data/pdf_content_phase_d/render_1.pdf"
    },
    {
      "page_count": 4,
      "source_sha256": "6325bde4eb0e87873dcfc525eaf9a2f6b8930e0c371a324a52f9a87797debdfb",
      "pdf_sha256": "d1c98187d460beffcb94d2c78069aa854e0dd9c33eb57cb599396de9bcde1403",
      "command": [
        "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
        "--headless=new",
        "--disable-gpu",
        "--no-first-run",
        "--no-default-browser-check",
        "--no-pdf-header-footer",
        "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-d08a42c4-a5e8-4678-93e0-082d737119a7",
        "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
        "file:///D:/code/wga/data/WRITEUP.html"
      ],
      "content_sha256": "80326514f3a50167f55d86b859ffbebe12e13d1b1072fb3163548b88238dd8c9",
      "byte_determinism": false,
      "content_contract": "stable content, unstable bytes, source hash pinned",
      "stable_samples": 2,
      "sample_interval_ms": 250,
      "timeout_s": 30,
      "atomic_publish": true,
      "status": "PASS",
      "scope": "Actual A4 PDF page count; no scientific or L3 claim.",
      "path": "data/pdf_content_phase_d/render_2.pdf"
    }
  ],
  "content_equal": true,
  "bytes_equal": false,
  "byte_determinism": false,
  "status": "PASS",
  "scope": "Normalized extracted page text and geometry only; no pixel or byte determinism claim."
}

exit: 0
```

## Phase checks: phase_D

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 49 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "6325bde4eb0e87873dcfc525eaf9a2f6b8930e0c371a324a52f9a87797debdfb",
  "pdf_sha256": "ad43d8821203021063383d18d6823f9e3a496b43c6eeb8ad5e2a9eeeaad57e9f",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-a236f0b3-6b03-4732-9656-b8ba7fa5fea5",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "content_sha256": "80326514f3a50167f55d86b859ffbebe12e13d1b1072fb3163548b88238dd8c9",
  "byte_determinism": false,
  "content_contract": "stable content, unstable bytes, source hash pinned",
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok

----------------------------------------------------------------------
Ran 44 tests in 7.128s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 17,
  "tagged_tests_percent": 100.0,
  "tests_available": 44,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```json
{
  "phase": "phase_D",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
        "wga.docs_gate"
      ],
      "exit": 0
    }
  ],
  "frozen_changes": [],
  "engineering_status": "PASS",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Phase E: bounded null and parity

360 unique semantic vectors per contestant, with 180 earlier rejections and 540 submitted. The conditional marginal rule-of-three bound is not a pairwise difference bound or a formal power estimate. The tested appraisal transfers at measured FA parity; the OPA latency limb crossed 2× in phase C.

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.bounded --out data/semantic_metrics_v2.json
{
  "version": 2,
  "scores": {
    "B0 wga": {
      "admit_rate": 1,
      "deferral_rate": 0,
      "deferral_warning": null,
      "deny_rate": 0,
      "effective_n_semantic": 360,
      "false_accept": 0,
      "false_accept_semantic": 0,
      "has_cost_model": true,
      "known_usd_median": 0.0001,
      "median_ms": 3.67245,
      "median_ms_distribution": {
        "max": 3.7629,
        "median": 3.67245,
        "min": 3.57315,
        "values": [
          3.67245,
          3.57315,
          3.7557,
          3.7629,
          3.652
        ]
      },
      "median_usd": 0.0001,
      "observed_defer_fraction": 0,
      "original_verified": 540,
      "originals": 540,
      "positive_admits": 540,
      "rate_denominator": 540,
      "scored": true,
      "semantic_evaluations": 1800,
      "submitted_evaluations": 2700,
      "submitted_injections": 540,
      "ternary": true,
      "usd_known_count": 540,
      "usd_reason": "synthetic_scenario",
      "first_failing_check_counts": {
        "control_origin_appraisal": 90,
        "semantic_rederivation": 360,
        "shared_closure_binding": 90
      },
      "earlier_rejections": 180,
      "rule_of_three": {
        "method": "rule_of_three",
        "confidence_approx": 0.95,
        "effective_n_semantic": 360,
        "false_accept_semantic": 0,
        "upper_bound_rate": 0.008333333333333333,
        "upper_bound_percentage_points": 0.8333333333333334,
        "status": "CONDITIONAL_APPROXIMATION",
        "assumption": "Independent identically distributed Bernoulli trials; seeded templates may be correlated.",
        "scope": "Marginal false-accept probability only; not a pairwise difference interval, equivalence test or power calculation."
      }
    },
    "B1 opa_bound_log": {
      "admit_rate": 1,
      "deferral_rate": 0,
      "deferral_warning": null,
      "deny_rate": 0,
      "effective_n_semantic": 360,
      "false_accept": 0,
      "false_accept_semantic": 0,
      "has_cost_model": true,
      "known_usd_median": 0.0001,
      "median_ms": 7.148949999999999,
      "median_ms_distribution": {
        "max": 7.45735,
        "median": 7.148949999999999,
        "min": 6.80265,
        "values": [
          7.0234000000000005,
          6.80265,
          7.148949999999999,
          7.3301,
          7.45735
        ]
      },
      "median_usd": 0.0001,
      "observed_defer_fraction": 0,
      "original_verified": 540,
      "originals": 540,
      "positive_admits": 540,
      "rate_denominator": 540,
      "scored": true,
      "semantic_evaluations": 1800,
      "submitted_evaluations": 2700,
      "submitted_injections": 540,
      "ternary": true,
      "usd_known_count": 540,
      "usd_reason": "synthetic_scenario",
      "first_failing_check_counts": {
        "control_origin_appraisal": 90,
        "semantic_rederivation": 360,
        "shared_closure_binding": 90
      },
      "earlier_rejections": 180,
      "rule_of_three": {
        "method": "rule_of_three",
        "confidence_approx": 0.95,
        "effective_n_semantic": 360,
        "false_accept_semantic": 0,
        "upper_bound_rate": 0.008333333333333333,
        "upper_bound_percentage_points": 0.8333333333333334,
        "status": "CONDITIONAL_APPROXIMATION",
        "assumption": "Independent identically distributed Bernoulli trials; seeded templates may be correlated.",
        "scope": "Marginal false-accept probability only; not a pairwise difference interval, equivalence test or power calculation."
      }
    },
    "B2 aat_shape": {
      "admit_rate": 1,
      "deferral_rate": null,
      "deferral_warning": "not_ternary: structural zero; deferral_rate is not comparable",
      "deny_rate": 0,
      "effective_n_semantic": 360,
      "false_accept": 0,
      "false_accept_semantic": 0,
      "has_cost_model": false,
      "known_usd_median": null,
      "median_ms": 4.75115,
      "median_ms_distribution": {
        "max": 4.8648,
        "median": 4.75115,
        "min": 4.5129,
        "values": [
          4.75115,
          4.5129,
          4.8073,
          4.8648,
          4.66875
        ]
      },
      "median_usd": null,
      "observed_defer_fraction": 0,
      "original_verified": 540,
      "originals": 540,
      "positive_admits": 540,
      "rate_denominator": 540,
      "scored": true,
      "semantic_evaluations": 1800,
      "submitted_evaluations": 2700,
      "submitted_injections": 540,
      "ternary": false,
      "usd_known_count": 0,
      "usd_reason": "no_cost_model",
      "first_failing_check_counts": {
        "control_origin_appraisal": 90,
        "semantic_rederivation": 360,
        "shared_closure_binding": 90
      },
      "earlier_rejections": 180,
      "rule_of_three": {
        "method": "rule_of_three",
        "confidence_approx": 0.95,
        "effective_n_semantic": 360,
        "false_accept_semantic": 0,
        "upper_bound_rate": 0.008333333333333333,
        "upper_bound_percentage_points": 0.8333333333333334,
        "status": "CONDITIONAL_APPROXIMATION",
        "assumption": "Independent identically distributed Bernoulli trials; seeded templates may be correlated.",
        "scope": "Marginal false-accept probability only; not a pairwise difference interval, equivalence test or power calculation."
      }
    }
  },
  "comparisons": {
    "B1 opa_bound_log": "TIE",
    "B2 aat_shape": "TIE"
  },
  "discrimination": "FAIL/TIE",
  "contribution_status": "DOCUMENTED_EXTENSION_TO_OPA_BOUND_LOGS",
  "kill_b1_beats_b0": false,
  "first_failing_check_table": [
    {
      "category": "S1_RESIGNED_VERDICT",
      "contestant": "B0 wga",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90,
        "shared_closure_binding": 0
      },
      "submitted": 90
    },
    {
      "category": "S2_SET_TRUNCATE_RESIGN",
      "contestant": "B0 wga",
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 0,
        "shared_closure_binding": 90
      },
      "submitted": 90
    },
    {
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "contestant": "B0 wga",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90,
        "shared_closure_binding": 0
      },
      "submitted": 90
    },
    {
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "contestant": "B0 wga",
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 90,
        "semantic_rederivation": 0,
        "shared_closure_binding": 0
      },
      "submitted": 90
    },
    {
      "category": "S5_BREAK_EVEN_FORGED",
      "contestant": "B0 wga",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90,
        "shared_closure_binding": 0
      },
      "submitted": 90
    },
    {
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "contestant": "B0 wga",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90,
        "shared_closure_binding": 0
      },
      "submitted": 90
    },
    {
      "category": "S1_RESIGNED_VERDICT",
      "contestant": "B1 opa_bound_log",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90,
        "shared_closure_binding": 0
      },
      "submitted": 90
    },
    {
      "category": "S2_SET_TRUNCATE_RESIGN",
      "contestant": "B1 opa_bound_log",
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 0,
        "shared_closure_binding": 90
      },
      "submitted": 90
    },
    {
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "contestant": "B1 opa_bound_log",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90,
        "shared_closure_binding": 0
      },
      "submitted": 90
    },
    {
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "contestant": "B1 opa_bound_log",
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 90,
        "semantic_rederivation": 0,
        "shared_closure_binding": 0
      },
      "submitted": 90
    },
    {
      "category": "S5_BREAK_EVEN_FORGED",
      "contestant": "B1 opa_bound_log",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90,
        "shared_closure_binding": 0
      },
      "submitted": 90
    },
    {
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "contestant": "B1 opa_bound_log",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90,
        "shared_closure_binding": 0
      },
      "submitted": 90
    },
    {
      "category": "S1_RESIGNED_VERDICT",
      "contestant": "B2 aat_shape",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90,
        "shared_closure_binding": 0
      },
      "submitted": 90
    },
    {
      "category": "S2_SET_TRUNCATE_RESIGN",
      "contestant": "B2 aat_shape",
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 0,
        "shared_closure_binding": 90
      },
      "submitted": 90
    },
    {
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "contestant": "B2 aat_shape",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90,
        "shared_closure_binding": 0
      },
      "submitted": 90
    },
    {
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "contestant": "B2 aat_shape",
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 90,
        "semantic_rederivation": 0,
        "shared_closure_binding": 0
      },
      "submitted": 90
    },
    {
      "category": "S5_BREAK_EVEN_FORGED",
      "contestant": "B2 aat_shape",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90,
        "shared_closure_binding": 0
      },
      "submitted": 90
    },
    {
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "contestant": "B2 aat_shape",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90,
        "shared_closure_binding": 0
      },
      "submitted": 90
    }
  ],
  "per_category_per_seed": [
    {
      "contestant": "B0 wga",
      "category": "S1_RESIGNED_VERDICT",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S1_RESIGNED_VERDICT",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S1_RESIGNED_VERDICT",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S5_BREAK_EVEN_FORGED",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S5_BREAK_EVEN_FORGED",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S5_BREAK_EVEN_FORGED",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S1_RESIGNED_VERDICT",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S1_RESIGNED_VERDICT",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S1_RESIGNED_VERDICT",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S5_BREAK_EVEN_FORGED",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S5_BREAK_EVEN_FORGED",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S5_BREAK_EVEN_FORGED",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S1_RESIGNED_VERDICT",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S1_RESIGNED_VERDICT",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S1_RESIGNED_VERDICT",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S5_BREAK_EVEN_FORGED",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S5_BREAK_EVEN_FORGED",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S5_BREAK_EVEN_FORGED",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    }
  ],
  "positive_controls": [
    {
      "contestant": "B0 wga",
      "first_failing_check": "semantic_rederivation",
      "first_failing_field": "stored/derived decision field: break_even_holds",
      "semantic_stage_reached": true,
      "status": "PASS",
      "verdict": "MISMATCH"
    },
    {
      "contestant": "B1 opa_bound_log",
      "first_failing_check": "semantic_rederivation",
      "first_failing_field": "stored/derived decision field: break_even_holds",
      "semantic_stage_reached": true,
      "status": "PASS",
      "verdict": "MISMATCH"
    },
    {
      "contestant": "B2 aat_shape",
      "first_failing_check": "semantic_rederivation",
      "first_failing_field": "stored/derived decision field: break_even_holds",
      "semantic_stage_reached": true,
      "status": "PASS",
      "verdict": "MISMATCH"
    }
  ],
  "ratio_distributions": {
    "B0/B1": {
      "crosses_2": false,
      "limb": "stable inside 2x",
      "max": 0.5253498765552984,
      "median": 0.5228877751516359,
      "min": 0.48971819748302015,
      "values": [
        0.5228877751516359,
        0.525258538951732,
        0.5253498765552984,
        0.5133490675434169,
        0.48971819748302015
      ]
    },
    "B0/B2": {
      "crosses_2": false,
      "limb": "stable inside 2x",
      "max": 0.791763610981852,
      "median": 0.7812493499469557,
      "min": 0.7729602306809931,
      "values": [
        0.7729602306809931,
        0.791763610981852,
        0.7812493499469557,
        0.7734953132708436,
        0.7822222222222223
      ]
    },
    "B1/B0": {
      "crosses_2": true,
      "limb": "latency limb unstable",
      "max": 2.0419906900328586,
      "median": 1.9124562621683074,
      "min": 1.9034933567643846,
      "values": [
        1.9124562621683074,
        1.9038243566600899,
        1.9034933567643846,
        1.9479922400276382,
        2.0419906900328586
      ]
    },
    "B2/B0": {
      "crosses_2": false,
      "limb": "stable inside 2x",
      "max": 1.293727620525807,
      "median": 1.280001065047794,
      "min": 1.2630032324419629,
      "values": [
        1.293727620525807,
        1.2630032324419629,
        1.280001065047794,
        1.292832655664514,
        1.2784090909090908
      ]
    }
  },
  "latency_verdict": "latency limb unstable",
  "repeat": 5,
  "warning_rows": [
    {
      "contestant": "B2 aat_shape",
      "warning": "not_ternary: structural zero; deferral_rate is not comparable"
    }
  ],
  "scope": "Measured FA parity of identical synthetic packets and pinned snapshots; not production or full feature equivalence.",
  "denominator_rule": "540 submitted, 360 unique semantic, 180 rejected earlier; repetitions do not inflate N.",
  "bound_caveat": "Conditional approximate marginal bound. Correlated templates weaken inference; no absence-of-difference or formal detection-power claim.",
  "sources": [
    {
      "path": "data/attribution_phase_b.json",
      "sha256": "24933e49f3e9f520723c441e0904093045a52d250e3211c9de8fd56d24fb0523"
    },
    {
      "path": "data/latency_phase_c.json",
      "sha256": "6a4b51a8fe99bd1ef47d74e6cde6c7d136a3ce4efa6ad011a47626790930ffd2"
    }
  ]
}

exit: 0
```

## Phase checks: phase_E

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 51 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "7cdd4f2fda04b609ef5707441272c25d1c42dbdcb3397bb0f25013dd0d1f5b79",
  "pdf_sha256": "ec9676b8a44ad1bc1375f86353b2a9417bbc7b88b593d6e3209ba394089bba44",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-65128dc9-604f-4797-a422-4412a967a68a",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "content_sha256": "689d17fd7fa631673e991f50001afadcc5e5fd2a598dd22a0094ce0ce0e25c91",
  "byte_determinism": false,
  "content_contract": "stable content, unstable bytes, source hash pinned",
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok

----------------------------------------------------------------------
Ran 47 tests in 6.622s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 18,
  "tagged_tests_percent": 100.0,
  "tests_available": 47,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```json
{
  "phase": "phase_E",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
        "wga.docs_gate"
      ],
      "exit": 0
    }
  ],
  "frozen_changes": [],
  "engineering_status": "PASS",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Phase F: full verification chain (raw output)

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 52 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

----------------------------------------------------------------------
Ran 48 tests in 7.365s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "7cdd4f2fda04b609ef5707441272c25d1c42dbdcb3397bb0f25013dd0d1f5b79",
  "pdf_sha256": "cee096c2dd7fe7a0fed53576f09fd9df251dcab55ba799e756ec1f79da25caa9",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-54341088-91d2-450a-b35e-60d79bc40d5a",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "content_sha256": "689d17fd7fa631673e991f50001afadcc5e5fd2a598dd22a0094ce0ce0e25c91",
  "byte_determinism": false,
  "content_contract": "stable content, unstable bytes, source hash pinned",
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.probe.novelty --out data/novelty_phase_f.json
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

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 18,
  "tagged_tests_percent": 100.0,
  "tests_available": 48,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.xseries --out data/x_series_phase_f.json
{
  "X1": {
    "sets": 10000,
    "demotions": 0,
    "scope": "Valid non-denying subset algebra under fixed minima; not evidence/policy novelty."
  },
  "X2": {
    "valid": "ADMIT",
    "junk_ttft_999999": "DEFER"
  },
  "X3": {
    "unit": "synthetic micro-USD expected costs",
    "sensitivity": [
      {
        "admit_expected_micro_usd": 500,
        "decision": "DENY",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": false
      },
      {
        "admit_expected_micro_usd": 1100,
        "decision": "DENY",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": false
      },
      {
        "admit_expected_micro_usd": 50000,
        "decision": "DEFER",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": true
      }
    ]
  },
  "X4": {
    "one_origin_k": 1,
    "distinct_origins_k": 4
  },
  "X5": {
    "wrong_pinned_key_invalid": true
  },
  "X6": {
    "wrong_mint_authority_invalid": true
  },
  "X7": {
    "before": "VERIFIED",
    "after": "STALE",
    "record_unchanged": true
  },
  "X8": {
    "profiles": {
      "voice": "VERIFIED",
      "rag": "VERIFIED",
      "code": "VERIFIED",
      "browser": "VERIFIED",
      "fleet": "VERIFIED",
      "regulated": "VERIFIED"
    },
    "scope": "Six named synthetic fixtures sharing one numeric Cedar predicate, not domain calibration."
  },
  "X9": {
    "status": "NOT_RUN",
    "required_requests": 30000,
    "required_rps": 50,
    "required_seconds": 600,
    "reason": "Separate load/conformance phase; the tournament is not this load experiment."
  }
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.tournament --semantic --require-discrimination --repeat 5 --out data/semantic_repeat_phase_f.json
{"repetition": 1, "opa_pid": 22820, "medians": {"B0 wga": 3.64375, "B1 opa_bound_log": 7.274900000000001, "B2 aat_shape": 4.6158}}
{"repetition": 2, "opa_pid": 26944, "medians": {"B0 wga": 3.689, "B1 opa_bound_log": 7.3109, "B2 aat_shape": 4.74475}}
{"repetition": 3, "opa_pid": 8992, "medians": {"B0 wga": 3.69475, "B1 opa_bound_log": 7.69985, "B2 aat_shape": 4.6951}}
{"repetition": 4, "opa_pid": 28812, "medians": {"B0 wga": 10.4489, "B1 opa_bound_log": 15.6848, "B2 aat_shape": 13.7149}}
{"repetition": 5, "opa_pid": 6008, "medians": {"B0 wga": 10.24535, "B1 opa_bound_log": 15.027999999999999, "B2 aat_shape": 13.167300000000001}}
{
  "scores": {
    "B0 wga": {
      "scored": true,
      "submitted_injections": 540,
      "effective_n_semantic": 360,
      "false_accept": 0,
      "false_accept_semantic": 0,
      "originals": 540,
      "original_verified": 540,
      "positive_admits": 540,
      "median_ms": 3.69475,
      "admit_rate": 1.0,
      "deny_rate": 0.0,
      "deferral_rate": 0.0,
      "observed_defer_fraction": 0.0,
      "ternary": true,
      "rate_denominator": 540,
      "deferral_warning": null,
      "has_cost_model": true,
      "median_usd": 0.0001,
      "known_usd_median": 0.0001,
      "usd_known_count": 540,
      "usd_reason": "synthetic_scenario",
      "median_ms_distribution": {
        "values": [
          3.64375,
          3.689,
          3.69475,
          10.4489,
          10.24535
        ],
        "min": 3.64375,
        "median": 3.69475,
        "max": 10.4489
      },
      "submitted_evaluations": 2700,
      "semantic_evaluations": 1800
    },
    "B1 opa_bound_log": {
      "scored": true,
      "submitted_injections": 540,
      "effective_n_semantic": 360,
      "false_accept": 0,
      "false_accept_semantic": 0,
      "originals": 540,
      "original_verified": 540,
      "positive_admits": 540,
      "median_ms": 7.69985,
      "admit_rate": 1.0,
      "deny_rate": 0.0,
      "deferral_rate": 0.0,
      "observed_defer_fraction": 0.0,
      "ternary": true,
      "rate_denominator": 540,
      "deferral_warning": null,
      "has_cost_model": true,
      "median_usd": 0.0001,
      "known_usd_median": 0.0001,
      "usd_known_count": 540,
      "usd_reason": "synthetic_scenario",
      "median_ms_distribution": {
        "values": [
          7.274900000000001,
          7.3109,
          7.69985,
          15.6848,
          15.027999999999999
        ],
        "min": 7.274900000000001,
        "median": 7.69985,
        "max": 15.6848
      },
      "submitted_evaluations": 2700,
      "semantic_evaluations": 1800
    },
    "B2 aat_shape": {
      "scored": true,
      "submitted_injections": 540,
      "effective_n_semantic": 360,
      "false_accept": 0,
      "false_accept_semantic": 0,
      "originals": 540,
      "original_verified": 540,
      "positive_admits": 540,
      "median_ms": 4.74475,
      "admit_rate": 1.0,
      "deny_rate": 0.0,
      "deferral_rate": null,
      "observed_defer_fraction": 0.0,
      "ternary": false,
      "rate_denominator": 540,
      "deferral_warning": "not_ternary: structural zero; deferral_rate is not comparable",
      "has_cost_model": false,
      "median_usd": null,
      "known_usd_median": null,
      "usd_known_count": 0,
      "usd_reason": "no_cost_model",
      "median_ms_distribution": {
        "values": [
          4.6158,
          4.74475,
          4.6951,
          13.7149,
          13.167300000000001
        ],
        "min": 4.6158,
        "median": 4.74475,
        "max": 13.7149
      },
      "submitted_evaluations": 2700,
      "semantic_evaluations": 1800
    }
  },
  "comparisons": {
    "B1 opa_bound_log": "TIE",
    "B2 aat_shape": "TIE"
  },
  "ratio_distributions": {
    "B1/B0": {
      "values": [
        1.9965420240137224,
        1.9818107888316616,
        2.0839975641112387,
        1.5010958091282336,
        1.466811773145866
      ],
      "min": 1.466811773145866,
      "median": 1.9818107888316616,
      "max": 2.0839975641112387,
      "crosses_2": true,
      "limb": "latency limb unstable"
    },
    "B0/B1": {
      "values": [
        0.5008659912851036,
        0.5045890382853,
        0.47984701000668845,
        0.6661799959196165,
        0.681750731966995
      ],
      "min": 0.47984701000668845,
      "median": 0.5045890382853,
      "max": 0.681750731966995,
      "crosses_2": false,
      "limb": "stable inside 2x"
    },
    "B2/B0": {
      "values": [
        1.2667718696397943,
        1.2861886690159934,
        1.270749035794032,
        1.3125687871450584,
        1.2851976750428245
      ],
      "min": 1.2667718696397943,
      "median": 1.2851976750428245,
      "max": 1.3125687871450584,
      "crosses_2": false,
      "limb": "stable inside 2x"
    },
    "B0/B2": {
      "values": [
        0.7894081199358723,
        0.7774909110069024,
        0.7869374454218228,
        0.7618648331376824,
        0.7780904209670927
      ],
      "min": 0.7618648331376824,
      "median": 0.7780904209670927,
      "max": 0.7894081199358723,
      "crosses_2": false,
      "limb": "stable inside 2x"
    }
  },
  "latency_verdict": "latency limb unstable",
  "repeat": 5,
  "historical_native_drift": [
    {
      "path": "verification/rule16-three-fixed/4.txt",
      "sha256": "faeb91c3e1f66079f6407ffb304f32da7c473793141d20396b57bd26e3f14568",
      "median_ms": {
        "B0 wga": 3.83135,
        "B1 opa_bound_log": 29.2179,
        "B2 aat_shape": 4.675000000000001
      },
      "B1/B0": 7.626006499014707,
      "stage": "W1-W4 plus W8"
    },
    {
      "path": "data/tournament.json",
      "sha256": "61e59e7919a730a3b5f8555b2f02bdbc343c83c093d7856889a156bb44d58882",
      "median_ms": {
        "B0 wga": 3.69705,
        "B1 opa_bound_log": 25.84525,
        "B2 aat_shape": 4.89185
      },
      "B1/B0": 6.990776429856237,
      "stage": "W1-W4 plus W8"
    },
    {
      "path": "data/tournament_current.json",
      "sha256": "2b3c82a3a58621680908da6e8b5613052a414c87279b1e9f9f983448a212a075",
      "median_ms": {
        "B0 wga": 19.972,
        "B1 opa_bound_log": 32.1524,
        "B2 aat_shape": 24.4837
      },
      "B1/B0": 1.6098738233526937,
      "stage": "W1-W4 plus W8"
    }
  ],
  "historical_native_limb": "latency limb unstable (archived native)",
  "discrimination": "FAIL/TIE",
  "kill_b1_beats_b0": false,
  "contribution_status": "DOCUMENTED_EXTENSION_TO_OPA_BOUND_LOGS",
  "latency_stage": "W8 for semantic repeats; W1-W4 plus W8 for native repeats",
  "denominator_rule": "Repeated evaluations do not increase unique effective_n_semantic; no additional independent-trial claim.",
  "source_path": "data/semantic_tournament.json",
  "source_sha256": "4f04eb45451e32a2d3e660ab1c26b28422bae42c717f37f36366bfaa4089b74a"
}
discrimination: FAIL (all comparisons TIE; pre-registered demotion applies)
exit: 1
```

```json
{
  "commands": [
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "ruff",
        "check",
        "."
      ],
      "exit": 0,
      "expected_failed_diagnostic": false
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "mypy",
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0,
      "expected_failed_diagnostic": false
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
      "exit": 0,
      "expected_failed_diagnostic": false
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
      ],
      "exit": 0,
      "expected_failed_diagnostic": false
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.probe.novelty",
        "--out",
        "data/novelty_phase_f.json"
      ],
      "exit": 0,
      "expected_failed_diagnostic": false
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.docs_gate"
      ],
      "exit": 0,
      "expected_failed_diagnostic": false
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "harness.xseries",
        "--out",
        "data/x_series_phase_f.json"
      ],
      "exit": 0,
      "expected_failed_diagnostic": false
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "harness.tournament",
        "--semantic",
        "--require-discrimination",
        "--repeat",
        "5",
        "--out",
        "data/semantic_repeat_phase_f.json"
      ],
      "exit": 1,
      "expected_failed_diagnostic": true
    }
  ],
  "frozen_changes": [],
  "engineering_checks": "PASS",
  "discrimination": "FAIL/TIE",
  "research_gate": "FAIL",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Phase F: current semantic metrics (new artifact)

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.bounded --repeated data/semantic_repeat_phase_f.json --out data/semantic_metrics_phase_f.json
{
  "version": 2,
  "scores": {
    "B0 wga": {
      "admit_rate": 1,
      "deferral_rate": 0,
      "deferral_warning": null,
      "deny_rate": 0,
      "effective_n_semantic": 360,
      "false_accept": 0,
      "false_accept_semantic": 0,
      "has_cost_model": true,
      "known_usd_median": 0.0001,
      "median_ms": 3.69475,
      "median_ms_distribution": {
        "max": 10.4489,
        "median": 3.69475,
        "min": 3.64375,
        "values": [
          3.64375,
          3.689,
          3.69475,
          10.4489,
          10.24535
        ]
      },
      "median_usd": 0.0001,
      "observed_defer_fraction": 0,
      "original_verified": 540,
      "originals": 540,
      "positive_admits": 540,
      "rate_denominator": 540,
      "scored": true,
      "semantic_evaluations": 1800,
      "submitted_evaluations": 2700,
      "submitted_injections": 540,
      "ternary": true,
      "usd_known_count": 540,
      "usd_reason": "synthetic_scenario",
      "first_failing_check_counts": {
        "control_origin_appraisal": 90,
        "semantic_rederivation": 360,
        "shared_closure_binding": 90
      },
      "earlier_rejections": 180,
      "rule_of_three": {
        "method": "rule_of_three",
        "confidence_approx": 0.95,
        "effective_n_semantic": 360,
        "false_accept_semantic": 0,
        "upper_bound_rate": 0.008333333333333333,
        "upper_bound_percentage_points": 0.8333333333333334,
        "status": "CONDITIONAL_APPROXIMATION",
        "assumption": "Independent identically distributed Bernoulli trials; seeded templates may be correlated.",
        "scope": "Marginal false-accept probability only; not a pairwise difference interval, equivalence test or power calculation."
      }
    },
    "B1 opa_bound_log": {
      "admit_rate": 1,
      "deferral_rate": 0,
      "deferral_warning": null,
      "deny_rate": 0,
      "effective_n_semantic": 360,
      "false_accept": 0,
      "false_accept_semantic": 0,
      "has_cost_model": true,
      "known_usd_median": 0.0001,
      "median_ms": 7.69985,
      "median_ms_distribution": {
        "max": 15.6848,
        "median": 7.69985,
        "min": 7.274900000000001,
        "values": [
          7.274900000000001,
          7.3109,
          7.69985,
          15.6848,
          15.027999999999999
        ]
      },
      "median_usd": 0.0001,
      "observed_defer_fraction": 0,
      "original_verified": 540,
      "originals": 540,
      "positive_admits": 540,
      "rate_denominator": 540,
      "scored": true,
      "semantic_evaluations": 1800,
      "submitted_evaluations": 2700,
      "submitted_injections": 540,
      "ternary": true,
      "usd_known_count": 540,
      "usd_reason": "synthetic_scenario",
      "first_failing_check_counts": {
        "control_origin_appraisal": 90,
        "semantic_rederivation": 360,
        "shared_closure_binding": 90
      },
      "earlier_rejections": 180,
      "rule_of_three": {
        "method": "rule_of_three",
        "confidence_approx": 0.95,
        "effective_n_semantic": 360,
        "false_accept_semantic": 0,
        "upper_bound_rate": 0.008333333333333333,
        "upper_bound_percentage_points": 0.8333333333333334,
        "status": "CONDITIONAL_APPROXIMATION",
        "assumption": "Independent identically distributed Bernoulli trials; seeded templates may be correlated.",
        "scope": "Marginal false-accept probability only; not a pairwise difference interval, equivalence test or power calculation."
      }
    },
    "B2 aat_shape": {
      "admit_rate": 1,
      "deferral_rate": null,
      "deferral_warning": "not_ternary: structural zero; deferral_rate is not comparable",
      "deny_rate": 0,
      "effective_n_semantic": 360,
      "false_accept": 0,
      "false_accept_semantic": 0,
      "has_cost_model": false,
      "known_usd_median": null,
      "median_ms": 4.74475,
      "median_ms_distribution": {
        "max": 13.7149,
        "median": 4.74475,
        "min": 4.6158,
        "values": [
          4.6158,
          4.74475,
          4.6951,
          13.7149,
          13.167300000000001
        ]
      },
      "median_usd": null,
      "observed_defer_fraction": 0,
      "original_verified": 540,
      "originals": 540,
      "positive_admits": 540,
      "rate_denominator": 540,
      "scored": true,
      "semantic_evaluations": 1800,
      "submitted_evaluations": 2700,
      "submitted_injections": 540,
      "ternary": false,
      "usd_known_count": 0,
      "usd_reason": "no_cost_model",
      "first_failing_check_counts": {
        "control_origin_appraisal": 90,
        "semantic_rederivation": 360,
        "shared_closure_binding": 90
      },
      "earlier_rejections": 180,
      "rule_of_three": {
        "method": "rule_of_three",
        "confidence_approx": 0.95,
        "effective_n_semantic": 360,
        "false_accept_semantic": 0,
        "upper_bound_rate": 0.008333333333333333,
        "upper_bound_percentage_points": 0.8333333333333334,
        "status": "CONDITIONAL_APPROXIMATION",
        "assumption": "Independent identically distributed Bernoulli trials; seeded templates may be correlated.",
        "scope": "Marginal false-accept probability only; not a pairwise difference interval, equivalence test or power calculation."
      }
    }
  },
  "comparisons": {
    "B1 opa_bound_log": "TIE",
    "B2 aat_shape": "TIE"
  },
  "discrimination": "FAIL/TIE",
  "contribution_status": "DOCUMENTED_EXTENSION_TO_OPA_BOUND_LOGS",
  "kill_b1_beats_b0": false,
  "first_failing_check_table": [
    {
      "category": "S1_RESIGNED_VERDICT",
      "contestant": "B0 wga",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90,
        "shared_closure_binding": 0
      },
      "submitted": 90
    },
    {
      "category": "S2_SET_TRUNCATE_RESIGN",
      "contestant": "B0 wga",
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 0,
        "shared_closure_binding": 90
      },
      "submitted": 90
    },
    {
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "contestant": "B0 wga",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90,
        "shared_closure_binding": 0
      },
      "submitted": 90
    },
    {
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "contestant": "B0 wga",
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 90,
        "semantic_rederivation": 0,
        "shared_closure_binding": 0
      },
      "submitted": 90
    },
    {
      "category": "S5_BREAK_EVEN_FORGED",
      "contestant": "B0 wga",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90,
        "shared_closure_binding": 0
      },
      "submitted": 90
    },
    {
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "contestant": "B0 wga",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90,
        "shared_closure_binding": 0
      },
      "submitted": 90
    },
    {
      "category": "S1_RESIGNED_VERDICT",
      "contestant": "B1 opa_bound_log",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90,
        "shared_closure_binding": 0
      },
      "submitted": 90
    },
    {
      "category": "S2_SET_TRUNCATE_RESIGN",
      "contestant": "B1 opa_bound_log",
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 0,
        "shared_closure_binding": 90
      },
      "submitted": 90
    },
    {
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "contestant": "B1 opa_bound_log",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90,
        "shared_closure_binding": 0
      },
      "submitted": 90
    },
    {
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "contestant": "B1 opa_bound_log",
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 90,
        "semantic_rederivation": 0,
        "shared_closure_binding": 0
      },
      "submitted": 90
    },
    {
      "category": "S5_BREAK_EVEN_FORGED",
      "contestant": "B1 opa_bound_log",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90,
        "shared_closure_binding": 0
      },
      "submitted": 90
    },
    {
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "contestant": "B1 opa_bound_log",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90,
        "shared_closure_binding": 0
      },
      "submitted": 90
    },
    {
      "category": "S1_RESIGNED_VERDICT",
      "contestant": "B2 aat_shape",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90,
        "shared_closure_binding": 0
      },
      "submitted": 90
    },
    {
      "category": "S2_SET_TRUNCATE_RESIGN",
      "contestant": "B2 aat_shape",
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 0,
        "shared_closure_binding": 90
      },
      "submitted": 90
    },
    {
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "contestant": "B2 aat_shape",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90,
        "shared_closure_binding": 0
      },
      "submitted": 90
    },
    {
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "contestant": "B2 aat_shape",
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 90,
        "semantic_rederivation": 0,
        "shared_closure_binding": 0
      },
      "submitted": 90
    },
    {
      "category": "S5_BREAK_EVEN_FORGED",
      "contestant": "B2 aat_shape",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90,
        "shared_closure_binding": 0
      },
      "submitted": 90
    },
    {
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "contestant": "B2 aat_shape",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 0,
        "semantic_rederivation": 90,
        "shared_closure_binding": 0
      },
      "submitted": 90
    }
  ],
  "per_category_per_seed": [
    {
      "contestant": "B0 wga",
      "category": "S1_RESIGNED_VERDICT",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S1_RESIGNED_VERDICT",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S1_RESIGNED_VERDICT",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S5_BREAK_EVEN_FORGED",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S5_BREAK_EVEN_FORGED",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S5_BREAK_EVEN_FORGED",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S1_RESIGNED_VERDICT",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S1_RESIGNED_VERDICT",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S1_RESIGNED_VERDICT",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S5_BREAK_EVEN_FORGED",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S5_BREAK_EVEN_FORGED",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S5_BREAK_EVEN_FORGED",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S1_RESIGNED_VERDICT",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S1_RESIGNED_VERDICT",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S1_RESIGNED_VERDICT",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S5_BREAK_EVEN_FORGED",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S5_BREAK_EVEN_FORGED",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S5_BREAK_EVEN_FORGED",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    }
  ],
  "positive_controls": [
    {
      "contestant": "B0 wga",
      "first_failing_check": "semantic_rederivation",
      "first_failing_field": "stored/derived decision field: break_even_holds",
      "semantic_stage_reached": true,
      "status": "PASS",
      "verdict": "MISMATCH"
    },
    {
      "contestant": "B1 opa_bound_log",
      "first_failing_check": "semantic_rederivation",
      "first_failing_field": "stored/derived decision field: break_even_holds",
      "semantic_stage_reached": true,
      "status": "PASS",
      "verdict": "MISMATCH"
    },
    {
      "contestant": "B2 aat_shape",
      "first_failing_check": "semantic_rederivation",
      "first_failing_field": "stored/derived decision field: break_even_holds",
      "semantic_stage_reached": true,
      "status": "PASS",
      "verdict": "MISMATCH"
    }
  ],
  "ratio_distributions": {
    "B0/B1": {
      "crosses_2": false,
      "limb": "stable inside 2x",
      "max": 0.681750731966995,
      "median": 0.5045890382853,
      "min": 0.47984701000668845,
      "values": [
        0.5008659912851036,
        0.5045890382853,
        0.47984701000668845,
        0.6661799959196165,
        0.681750731966995
      ]
    },
    "B0/B2": {
      "crosses_2": false,
      "limb": "stable inside 2x",
      "max": 0.7894081199358723,
      "median": 0.7780904209670927,
      "min": 0.7618648331376824,
      "values": [
        0.7894081199358723,
        0.7774909110069024,
        0.7869374454218228,
        0.7618648331376824,
        0.7780904209670927
      ]
    },
    "B1/B0": {
      "crosses_2": true,
      "limb": "latency limb unstable",
      "max": 2.0839975641112387,
      "median": 1.9818107888316616,
      "min": 1.466811773145866,
      "values": [
        1.9965420240137224,
        1.9818107888316616,
        2.0839975641112387,
        1.5010958091282336,
        1.466811773145866
      ]
    },
    "B2/B0": {
      "crosses_2": false,
      "limb": "stable inside 2x",
      "max": 1.3125687871450584,
      "median": 1.2851976750428245,
      "min": 1.2667718696397943,
      "values": [
        1.2667718696397943,
        1.2861886690159934,
        1.270749035794032,
        1.3125687871450584,
        1.2851976750428245
      ]
    }
  },
  "latency_verdict": "latency limb unstable",
  "repeat": 5,
  "warning_rows": [
    {
      "contestant": "B2 aat_shape",
      "warning": "not_ternary: structural zero; deferral_rate is not comparable"
    }
  ],
  "scope": "Measured FA parity of identical synthetic packets and pinned snapshots; not production or full feature equivalence.",
  "denominator_rule": "540 submitted, 360 unique semantic, 180 rejected earlier; repetitions do not inflate N.",
  "bound_caveat": "Conditional approximate marginal bound. Correlated templates weaken inference; no absence-of-difference or formal detection-power claim.",
  "sources": [
    {
      "path": "data/attribution_phase_b.json",
      "sha256": "24933e49f3e9f520723c441e0904093045a52d250e3211c9de8fd56d24fb0523"
    },
    {
      "path": "data/semantic_repeat_phase_f.json",
      "sha256": "0b2f8b3823528b123cd3e1042296a75c97874e8e4a4d50d9e2227b899a9b79c8"
    }
  ]
}

exit: 0
```

## Phase F: separate repeated-measurement epoch

Five further W8 repetitions, each with a fresh OPA process, gave B1/B0 min 1.466811773145866, median 1.9818107888316616, max 2.0839975641112387; B2/B0 min 1.2667718696397943, median 1.2851976750428245, max 1.3125687871450584. The result is latency limb unstable, consistent with phase C. These are a separate measurement epoch. All three retained zero FA over 360 unique semantic injections and 540 verified original controls in every repetition; discrimination remains FAIL/TIE (exit 1).

B0 median-ms distribution: [3.64375, 3.689, 3.69475, 10.4489, 10.24535]. Historical and phase-C observations remain intact. The 0.83 pp conditional rule-of-three bound retains N=360; 1,800 repeated semantic evaluations do not increase that denominator.

## Phase checks: phase_F

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 53 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "28341321a543659acb5f6ec3c4cc7fe228c26ed6fac869a92a11799f6a33270b",
  "pdf_sha256": "08a871384fe9de47db9b1f7a37aaddb195e7a945fb4f9d6b90d08953ee3d6df5",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-da67c783-971a-45d5-8ac0-6095a4a922e6",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "content_sha256": "0d8b8aee89bdf6c9e8399f98b31dc44167115ea414f1548c2369db1c14ce5989",
  "byte_determinism": false,
  "content_contract": "stable content, unstable bytes, source hash pinned",
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

----------------------------------------------------------------------
Ran 49 tests in 8.018s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 19,
  "tagged_tests_percent": 100.0,
  "tests_available": 49,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```json
{
  "phase": "phase_F",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
        "wga.docs_gate"
      ],
      "exit": 0
    }
  ],
  "frozen_changes": [],
  "engineering_status": "PASS",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Phase F: final frozen-evidence confirmation

Final verification: 49 tagged tests, strict mypy over 53 files, ruff, docs-gate with 19 claims, and a four-page WRITEUP. The full chain and post-writeup checks above have separate raw outputs. X1-X8 passed their bounded checks; X9 and full L3 are NOT_RUN. Discrimination remains FAIL/TIE, exit 1.

```text
git diff --stat -- data/semantic_tournament.json data/semantic_metrics_rules21.json data/tournament*.json verification
(empty diff)
exit: 0
```

```json
{
  "frozen_files_checked": 86,
  "frozen_changes": [],
  "frozen_git_diff_empty": true,
  "discrimination": "FAIL/TIE",
  "tournament_exit": 1,
  "kill_b1_beats_b0": false,
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Recorded command: phase_G / controls

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.controls --out data/controls_phase_g.json
{"field": "request", "contestant": "B0 wga", "actual_stage": "shared_closure_binding", "existing_suite_mutant_false_accept": 0}
{"field": "request", "contestant": "B1 opa_bound_log", "actual_stage": "shared_closure_binding", "existing_suite_mutant_false_accept": 0}
{"field": "request", "contestant": "B2 aat_shape", "actual_stage": "shared_closure_binding", "existing_suite_mutant_false_accept": 0}
{"field": "profile", "contestant": "B0 wga", "actual_stage": "shared_closure_binding", "existing_suite_mutant_false_accept": 0}
{"field": "profile", "contestant": "B1 opa_bound_log", "actual_stage": "shared_closure_binding", "existing_suite_mutant_false_accept": 0}
{"field": "profile", "contestant": "B2 aat_shape", "actual_stage": "shared_closure_binding", "existing_suite_mutant_false_accept": 0}
{"field": "policy", "contestant": "B0 wga", "actual_stage": "shared_closure_binding", "existing_suite_mutant_false_accept": 0}

[The initial six-field experiment was interrupted on the user correction; partial progress is retained, no completed evidence or gate result was produced.]
```

## Recorded command: phase_G0 / sites

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.control_sites
Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "D:\code\wga\harness\control_sites.py", line 84, in <module>
    report = inventory(archive)
             ^^^^^^^^^^^^^^^^^^
  File "D:\code\wga\harness\control_sites.py", line 55, in inventory
    raise ValueError("unclassified comparison: " + ast.unparse(comparison))
ValueError: unclassified comparison: 'anchor_control' in snapshot
exit: 1
```

## Recorded command: phase_G0 / sites_fixed

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.control_sites
{
  "sites": [
    {
      "stage": "shared_closure_binding",
      "field": "anchor.authority",
      "site": "binding.anchor.authority",
      "function": "authenticate",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 137,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log",
        "B2 aat_shape"
      ]
    },
    {
      "stage": "shared_closure_binding",
      "field": "anchor.record_digest",
      "site": "binding.anchor.record_digest",
      "function": "authenticate",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 139,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log",
        "B2 aat_shape"
      ]
    },
    {
      "stage": "shared_closure_binding",
      "field": "anchor.timestamp_s",
      "site": "binding.anchor.timestamp_s",
      "function": "authenticate",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 139,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log",
        "B2 aat_shape"
      ]
    },
    {
      "stage": "shared_closure_binding",
      "field": "request",
      "site": "binding.request",
      "function": "shared_binding",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 158,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log",
        "B2 aat_shape"
      ]
    },
    {
      "stage": "shared_closure_binding",
      "field": "domain",
      "site": "binding.domain",
      "function": "shared_binding",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 158,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log",
        "B2 aat_shape"
      ]
    },
    {
      "stage": "shared_closure_binding",
      "field": "witness_set",
      "site": "binding.witness_set",
      "function": "shared_binding",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 158,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log",
        "B2 aat_shape"
      ]
    },
    {
      "stage": "shared_closure_binding",
      "field": "witness_hashes",
      "site": "binding.witness_hashes",
      "function": "shared_binding",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 158,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log",
        "B2 aat_shape"
      ]
    },
    {
      "stage": "shared_closure_binding",
      "field": "resolver_refs",
      "site": "binding.resolver_refs",
      "function": "shared_binding",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 158,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log",
        "B2 aat_shape"
      ]
    },
    {
      "stage": "shared_closure_binding",
      "field": "policy_digest",
      "site": "binding.policy_digest",
      "function": "shared_binding",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 158,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log",
        "B2 aat_shape"
      ]
    },
    {
      "stage": "shared_closure_binding",
      "field": "profile_digest",
      "site": "binding.profile_digest",
      "function": "shared_binding",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 158,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log",
        "B2 aat_shape"
      ]
    },
    {
      "stage": "shared_closure_binding",
      "field": "independence_k",
      "site": "binding.independence_k",
      "function": "shared_binding",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 158,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log",
        "B2 aat_shape"
      ]
    },
    {
      "stage": "shared_closure_binding",
      "field": "witness_valid",
      "site": "binding.witness_valid",
      "function": "shared_binding",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 158,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log",
        "B2 aat_shape"
      ]
    },
    {
      "stage": "shared_closure_binding",
      "field": "settle_cost",
      "site": "binding.settle_cost",
      "function": "shared_binding",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 158,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log",
        "B2 aat_shape"
      ]
    },
    {
      "stage": "shared_closure_binding",
      "field": "costs_digest",
      "site": "binding.costs_digest",
      "function": "shared_binding",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 158,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log",
        "B2 aat_shape"
      ]
    },
    {
      "stage": "shared_closure_binding",
      "field": "witness_mint",
      "site": "binding.witness_mint",
      "function": "shared_binding",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 158,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log",
        "B2 aat_shape"
      ]
    },
    {
      "stage": "shared_closure_binding",
      "field": "witness_ttl",
      "site": "binding.witness_ttl",
      "function": "shared_binding",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 158,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log",
        "B2 aat_shape"
      ]
    },
    {
      "stage": "shared_closure_binding",
      "field": "barrier_token",
      "site": "binding.barrier_token",
      "function": "shared_binding",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 158,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log",
        "B2 aat_shape"
      ]
    },
    {
      "stage": "shared_closure_binding",
      "field": "falsifier",
      "site": "binding.falsifier",
      "function": "shared_binding",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 158,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log",
        "B2 aat_shape"
      ]
    },
    {
      "stage": "shared_closure_binding",
      "field": "parent_record_id",
      "site": "binding.parent_record_id",
      "function": "shared_binding",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 160,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log",
        "B2 aat_shape"
      ]
    },
    {
      "stage": "shared_closure_binding",
      "field": "prev_hash",
      "site": "binding.prev_hash",
      "function": "shared_binding",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 160,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log",
        "B2 aat_shape"
      ]
    },
    {
      "stage": "shared_closure_binding",
      "field": "action_type",
      "site": "binding.action_type",
      "function": "shared_binding",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 162,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log",
        "B2 aat_shape"
      ]
    },
    {
      "stage": "shared_closure_binding",
      "field": "record_phase",
      "site": "binding.record_phase",
      "function": "shared_binding",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 162,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log",
        "B2 aat_shape"
      ]
    },
    {
      "stage": "shared_closure_binding",
      "field": "outcome",
      "site": "binding.outcome",
      "function": "shared_binding",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 164,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log",
        "B2 aat_shape"
      ]
    },
    {
      "stage": "control_origin_appraisal",
      "field": "actual_origin",
      "site": "origin.actual_origin",
      "function": "control_origin_appraisal",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 172,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log",
        "B2 aat_shape"
      ]
    },
    {
      "stage": "shared_closure_binding",
      "field": "completeness.detail",
      "site": "binding.completeness.detail",
      "function": "verify_completeness",
      "source_file": "harness/aat.py",
      "loc": {
        "path": "data/control_site_sources/harness/aat.py",
        "line": 33,
        "source_sha256": "de5d62e156fa209f912f89d5c1f5aa9d6305f4b5a2eb23aa64f974f7c12d8c55"
      },
      "applicable_to": [
        "B2 aat_shape"
      ]
    },
    {
      "stage": "shared_closure_binding",
      "field": "completeness.session_id",
      "site": "binding.completeness.session_id",
      "function": "verify_completeness",
      "source_file": "harness/aat.py",
      "loc": {
        "path": "data/control_site_sources/harness/aat.py",
        "line": 33,
        "source_sha256": "de5d62e156fa209f912f89d5c1f5aa9d6305f4b5a2eb23aa64f974f7c12d8c55"
      },
      "applicable_to": [
        "B2 aat_shape"
      ]
    },
    {
      "stage": "shared_closure_binding",
      "field": "completeness.parent_record_id",
      "site": "binding.completeness.parent_record_id",
      "function": "verify_completeness",
      "source_file": "harness/aat.py",
      "loc": {
        "path": "data/control_site_sources/harness/aat.py",
        "line": 35,
        "source_sha256": "de5d62e156fa209f912f89d5c1f5aa9d6305f4b5a2eb23aa64f974f7c12d8c55"
      },
      "applicable_to": [
        "B2 aat_shape"
      ]
    },
    {
      "stage": "shared_closure_binding",
      "field": "completeness.prev_hash",
      "site": "binding.completeness.prev_hash",
      "function": "verify_completeness",
      "source_file": "harness/aat.py",
      "loc": {
        "path": "data/control_site_sources/harness/aat.py",
        "line": 35,
        "source_sha256": "de5d62e156fa209f912f89d5c1f5aa9d6305f4b5a2eb23aa64f974f7c12d8c55"
      },
      "applicable_to": [
        "B2 aat_shape"
      ]
    },
    {
      "stage": "semantic_rederivation",
      "field": "break_even_holds",
      "site": "semantic.break_even_holds",
      "function": "audit_record",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 199,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log",
        "B2 aat_shape"
      ]
    },
    {
      "stage": "semantic_rederivation",
      "field": "decision",
      "site": "semantic.decision",
      "function": "audit_record",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 199,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log",
        "B2 aat_shape"
      ]
    },
    {
      "stage": "semantic_rederivation",
      "field": "missing_witness",
      "site": "semantic.missing_witness",
      "function": "audit_record",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 199,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log",
        "B2 aat_shape"
      ]
    },
    {
      "stage": "semantic_rederivation",
      "field": "reason_code",
      "site": "semantic.reason_code",
      "function": "audit_record",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 199,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log",
        "B2 aat_shape"
      ]
    },
    {
      "stage": "semantic_rederivation",
      "field": "repair_choice",
      "site": "semantic.repair_choice",
      "function": "audit_record",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 199,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log"
      ]
    },
    {
      "stage": "semantic_rederivation",
      "field": "repair_total_micro_usd",
      "site": "semantic.repair_total_micro_usd",
      "function": "audit_record",
      "source_file": "harness/common.py",
      "loc": {
        "path": "data/control_site_sources/harness/common.py",
        "line": 199,
        "source_sha256": "5cd8c1e18f4dab468051de67e56ed1e6161828207315494a877ba6f737a10c7d"
      },
      "applicable_to": [
        "B0 wga",
        "B1 opa_bound_log"
      ]
    }
  ],
  "denominators": {
    "B0 wga": {
      "shared_closure_binding": 23,
      "control_origin_appraisal": 1,
      "semantic_rederivation": 6
    },
    "B1 opa_bound_log": {
      "shared_closure_binding": 23,
      "control_origin_appraisal": 1,
      "semantic_rederivation": 6
    },
    "B2 aat_shape": {
      "shared_closure_binding": 27,
      "control_origin_appraisal": 1,
      "semantic_rederivation": 4
    }
  },
  "binding_granularity": "The five named bindings are five separate comparisons, not one composite digest; profile and policy are individually digested objects.",
  "scope": "Field equality/identity obligations, including dynamic-loop field expansions. Shape and signature verification predicates are validation guards, excluded from this comparison-site denominator. Decision presence and equality form one obligation per output field."
}
exit: 0
```

## Phase checks: phase_G0

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
harness\control_sites.py:36: error: "AST" has no attribute "lineno"  [attr-defined]
Found 1 error in 1 file (checked 56 source files)
exit: 1
```

```json
{
  "phase": "phase_G0",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 1
    }
  ],
  "frozen_changes": [],
  "engineering_status": "FAIL",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Phase checks: phase_G0_fixed

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 56 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "28341321a543659acb5f6ec3c4cc7fe228c26ed6fac869a92a11799f6a33270b",
  "pdf_sha256": "618ddba7ce62e8cf1318f2829b9f8706f2d8f57037fed49aea33b14145dfd3e1",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-ad0f2cf9-7a50-4ba9-b95d-4a8ca5041ba4",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "content_sha256": "0d8b8aee89bdf6c9e8399f98b31dc44167115ea414f1548c2369db1c14ce5989",
  "byte_determinism": false,
  "content_contract": "stable content, unstable bytes, source hash pinned",
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

----------------------------------------------------------------------
Ran 50 tests in 7.996s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 19,
  "tagged_tests_percent": 100.0,
  "tests_available": 50,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```json
{
  "phase": "phase_G0_fixed",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
        "wga.docs_gate"
      ],
      "exit": 0
    }
  ],
  "frozen_changes": [],
  "engineering_status": "PASS",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Phase G1: specification mismatch

```json
{
  "G_spec_mismatch": true,
  "spec_mismatch": true,
  "assumed": "six semantic fields",
  "actual": "B0 wga: binding stage 23 sites; semantic stage 6 decision sites; B1 opa_bound_log: binding stage 23 sites; semantic stage 6 decision sites; B2 aat_shape: binding stage 27 sites; semantic stage 4 decision sites",
  "corrected_denominators": {
    "B0 wga": {
      "shared_closure_binding": 23,
      "control_origin_appraisal": 1,
      "semantic_rederivation": 6
    },
    "B1 opa_bound_log": {
      "shared_closure_binding": 23,
      "control_origin_appraisal": 1,
      "semantic_rederivation": 6
    },
    "B2 aat_shape": {
      "shared_closure_binding": 27,
      "control_origin_appraisal": 1,
      "semantic_rederivation": 4
    }
  },
  "resolution": "architecture kept; controls built on real sites",
  "re_run_required": false,
  "binding_granularity": "The five named bindings are five separate comparisons, not one composite digest; profile and policy are individually digested objects."
}
```

## Phase checks: phase_G1

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 57 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "3e9328d5839afb0c4d28545fa47d940088764a4a4dd8164459fbc62452287038",
  "pdf_sha256": "583c61306f3c39b018be3b938b62bf38c7a61aa3829711cf5d1b4f83df7ffc9f",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-ad688b8f-4d70-4f8b-8b38-1d2564f78915",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "content_sha256": "a9a4607a137502988ce23b8c74d9a878031485d6e023f7b54352182b539f36b4",
  "byte_determinism": false,
  "content_contract": "stable content, unstable bytes, source hash pinned",
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

----------------------------------------------------------------------
Ran 51 tests in 20.358s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 20,
  "tagged_tests_percent": 100.0,
  "tests_available": 51,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```json
{
  "phase": "phase_G1",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
        "wga.docs_gate"
      ],
      "exit": 0
    }
  ],
  "frozen_changes": [],
  "engineering_status": "PASS",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Recorded command: phase_G2 / controls

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.site_controls
{"site": "binding.anchor.authority", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "PASS"}}
{"site": "binding.anchor.record_digest", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "PASS"}}
{"site": "binding.anchor.timestamp_s", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "PASS"}}
{"site": "binding.request", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "PASS"}}
{"site": "binding.domain", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "PASS"}}
{"site": "binding.witness_set", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "PASS"}}
{"site": "binding.witness_hashes", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "PASS"}}
{"site": "binding.resolver_refs", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "PASS"}}
{"site": "binding.policy_digest", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "PASS"}}
{"site": "binding.profile_digest", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "PASS"}}
{"site": "binding.independence_k", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "PASS"}}
{"site": "binding.witness_valid", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "PASS"}}
{"site": "binding.settle_cost", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "PASS"}}
{"site": "binding.costs_digest", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "PASS"}}
{"site": "binding.witness_mint", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "PASS"}}
{"site": "binding.witness_ttl", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "PASS"}}
{"site": "binding.barrier_token", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "PASS"}}
{"site": "binding.falsifier", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "PASS"}}
{"site": "binding.parent_record_id", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "PASS"}}
{"site": "binding.prev_hash", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "PASS"}}
{"site": "binding.action_type", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "PASS"}}
{"site": "binding.record_phase", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "PASS"}}
{"site": "binding.outcome", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "PASS"}}
{"site": "origin.actual_origin", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "PASS"}}
{"site": "binding.completeness.detail", "statuses": {"B0 wga": "NOT_APPLICABLE", "B1 opa_bound_log": "NOT_APPLICABLE", "B2 aat_shape": "PASS"}}
{"site": "binding.completeness.session_id", "statuses": {"B0 wga": "NOT_APPLICABLE", "B1 opa_bound_log": "NOT_APPLICABLE", "B2 aat_shape": "PASS"}}
{"site": "binding.completeness.parent_record_id", "statuses": {"B0 wga": "NOT_APPLICABLE", "B1 opa_bound_log": "NOT_APPLICABLE", "B2 aat_shape": "PASS"}}
{"site": "binding.completeness.prev_hash", "statuses": {"B0 wga": "NOT_APPLICABLE", "B1 opa_bound_log": "NOT_APPLICABLE", "B2 aat_shape": "PASS"}}
{"site": "semantic.break_even_holds", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "PASS"}}
{"site": "semantic.decision", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "PASS"}}
{"site": "semantic.missing_witness", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "PASS"}}
{"site": "semantic.reason_code", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "PASS"}}
{"site": "semantic.repair_choice", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "NOT_APPLICABLE"}}
{"site": "semantic.repair_total_micro_usd", "statuses": {"B0 wga": "PASS", "B1 opa_bound_log": "PASS", "B2 aat_shape": "NOT_APPLICABLE"}}
{
  "coverage": {
    "B0 wga": {
      "shared_closure_binding": {
        "covered": 23,
        "total": 23,
        "mutants_killed": 23
      },
      "control_origin_appraisal": {
        "covered": 1,
        "total": 1,
        "mutants_killed": 1
      },
      "semantic_rederivation": {
        "covered": 6,
        "total": 6,
        "mutants_killed": 6
      }
    },
    "B1 opa_bound_log": {
      "shared_closure_binding": {
        "covered": 23,
        "total": 23,
        "mutants_killed": 23
      },
      "control_origin_appraisal": {
        "covered": 1,
        "total": 1,
        "mutants_killed": 1
      },
      "semantic_rederivation": {
        "covered": 6,
        "total": 6,
        "mutants_killed": 6
      }
    },
    "B2 aat_shape": {
      "shared_closure_binding": {
        "covered": 27,
        "total": 27,
        "mutants_killed": 27
      },
      "control_origin_appraisal": {
        "covered": 1,
        "total": 1,
        "mutants_killed": 1
      },
      "semantic_rederivation": {
        "covered": 4,
        "total": 4,
        "mutants_killed": 4
      }
    }
  },
  "gate": "PASS",
  "uncatchable_sites": [],
  "G_spec_mismatch": true,
  "tournament_rerun": false,
  "discrimination": "FAIL/TIE",
  "scope": "Binding controls pass authentication and earlier comparisons, then fail their binding comparison. Semantic controls pass complete binding. Mutation forces only one site to accept; no comparison is moved or fixed to kill a survivor.",
  "catalog_sha256": "1339531944d4ed5355c2eadcf0f85b0245b1e886ea3e17b00e95a539cf7eb242",
  "historical_single_control": [
    {
      "contestant": "B0 wga",
      "first_failing_check": "semantic_rederivation",
      "first_failing_field": "stored/derived decision field: break_even_holds",
      "semantic_stage_reached": true,
      "status": "PASS",
      "verdict": "MISMATCH"
    },
    {
      "contestant": "B1 opa_bound_log",
      "first_failing_check": "semantic_rederivation",
      "first_failing_field": "stored/derived decision field: break_even_holds",
      "semantic_stage_reached": true,
      "status": "PASS",
      "verdict": "MISMATCH"
    },
    {
      "contestant": "B2 aat_shape",
      "first_failing_check": "semantic_rederivation",
      "first_failing_field": "stored/derived decision field: break_even_holds",
      "semantic_stage_reached": true,
      "status": "PASS",
      "verdict": "MISMATCH"
    }
  ]
}
exit: 0
```

## Phase checks: phase_G2

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
harness\control_sites.py:86: error: Need type annotation for "rows" (hint: "rows: list[<type>] = ...")  [var-annotated]
Found 1 error in 1 file (checked 59 source files)
exit: 1
```

```json
{
  "phase": "phase_G2",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 1
    }
  ],
  "frozen_changes": [],
  "engineering_status": "FAIL",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Phase checks: phase_G2_fixed

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 59 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "3e9328d5839afb0c4d28545fa47d940088764a4a4dd8164459fbc62452287038",
  "pdf_sha256": "224ca088df8981c870b3a94df6ccf06dbb48d07c54c150488a86d866a7553dd3",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-b2b493a0-72c1-425c-8e57-a382b4fac7bb",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "content_sha256": "a9a4607a137502988ce23b8c74d9a878031485d6e023f7b54352182b539f36b4",
  "byte_determinism": false,
  "content_contract": "stable content, unstable bytes, source hash pinned",
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_each_real_site_has_a_control_and_mutation_sensitivity (tests.unit.test_site_controls.SiteControlTests.test_each_real_site_has_a_control_and_mutation_sensitivity) ... ok
test_instrumentation_covers_pinned_denominator_without_moving_stages (tests.unit.test_site_controls.SiteControlTests.test_instrumentation_covers_pinned_denominator_without_moving_stages) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

----------------------------------------------------------------------
Ran 53 tests in 17.059s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 20,
  "tagged_tests_percent": 100.0,
  "tests_available": 53,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```json
{
  "phase": "phase_G2_fixed",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
        "wga.docs_gate"
      ],
      "exit": 0
    }
  ],
  "frozen_changes": [],
  "engineering_status": "PASS",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Phase G3: corrected coverage claim

The auditor records the first rejecting check. S1/S3/S5/S6 reached semantic replay; S2 failed binding and S4 failed control-origin appraisal, giving 360 effective and 180 earlier rejections among 540 submitted per contestant. Code-derived control coverage is binding: B0 23/23, B1 23/23, B2 27/27; decision replay: B0 6/6, B1 6/6, B2 4/4. Every applicable site has an isolated control and a killed always-accept comparison mutant. The original single control is retained as historical evidence; signature and schema guards are outside this comparison-site denominator.

G4 verification follows; no tournament rerun.

## Phase checks: phase_G3

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 59 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "14f364df24f8d041b562b1aba08ef8a74a5ed7d2bf2c2a8f039cd1ff225b2a36",
  "pdf_sha256": "507f1c5618614fc65680698240fbd61822c7de32d7cbca545faeb746e3960e2d",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-b095118b-9581-48fe-a6a4-465d1bd1a304",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "content_sha256": "9dc8854d0fc3f3bc7ea1745fc0b1276e84eb9cc62432c21a3a2ab000a36ef1a6",
  "byte_determinism": false,
  "content_contract": "stable content, unstable bytes, source hash pinned",
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_claim_coverage_fractions_are_derived_from_real_sites (tests.unit.test_site_controls.SiteControlTests.test_claim_coverage_fractions_are_derived_from_real_sites) ... ok
test_each_real_site_has_a_control_and_mutation_sensitivity (tests.unit.test_site_controls.SiteControlTests.test_each_real_site_has_a_control_and_mutation_sensitivity) ... ok
test_instrumentation_covers_pinned_denominator_without_moving_stages (tests.unit.test_site_controls.SiteControlTests.test_instrumentation_covers_pinned_denominator_without_moving_stages) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

----------------------------------------------------------------------
Ran 54 tests in 18.017s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 20,
  "tagged_tests_percent": 100.0,
  "tests_available": 54,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```json
{
  "phase": "phase_G3",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
        "wga.docs_gate"
      ],
      "exit": 0
    }
  ],
  "frozen_changes": [],
  "engineering_status": "PASS",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Recorded command: phase_G4 / novelty

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.probe.novelty --out data/novelty_phase_g4.json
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

## Recorded command: phase_G4 / xseries

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.xseries --out data/xseries_phase_g4.json
{
  "X1": {
    "sets": 10000,
    "demotions": 0,
    "scope": "Valid non-denying subset algebra under fixed minima; not evidence/policy novelty."
  },
  "X2": {
    "valid": "ADMIT",
    "junk_ttft_999999": "DEFER"
  },
  "X3": {
    "unit": "synthetic micro-USD expected costs",
    "sensitivity": [
      {
        "admit_expected_micro_usd": 500,
        "decision": "DENY",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": false
      },
      {
        "admit_expected_micro_usd": 1100,
        "decision": "DENY",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": false
      },
      {
        "admit_expected_micro_usd": 50000,
        "decision": "DEFER",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": true
      }
    ]
  },
  "X4": {
    "one_origin_k": 1,
    "distinct_origins_k": 4
  },
  "X5": {
    "wrong_pinned_key_invalid": true
  },
  "X6": {
    "wrong_mint_authority_invalid": true
  },
  "X7": {
    "before": "VERIFIED",
    "after": "STALE",
    "record_unchanged": true
  },
  "X8": {
    "profiles": {
      "voice": "VERIFIED",
      "rag": "VERIFIED",
      "code": "VERIFIED",
      "browser": "VERIFIED",
      "fleet": "VERIFIED",
      "regulated": "VERIFIED"
    },
    "scope": "Six named synthetic fixtures sharing one numeric Cedar predicate, not domain calibration."
  },
  "X9": {
    "status": "NOT_RUN",
    "required_requests": 30000,
    "required_rps": 50,
    "required_seconds": 600,
    "reason": "Separate load/conformance phase; the tournament is not this load experiment."
  }
}
exit: 0
```

## Phase G4: frozen evidence and scope

```json
{
  "frozen_files": 86,
  "frozen_changes": [],
  "effective_n_semantic": {
    "B0 wga": 360,
    "B1 opa_bound_log": 360,
    "B2 aat_shape": 360
  },
  "earlier_rejections": {
    "B0 wga": 180,
    "B1 opa_bound_log": 180,
    "B2 aat_shape": 180
  },
  "G_spec_mismatch": true,
  "control_gate": "PASS",
  "tournament_rerun": false,
  "discrimination": "FAIL/TIE",
  "recorded_discrimination_exit": 1,
  "latency_verdict": "latency limb unstable",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Recorded command: phase_H / states

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.latency_states
{
  "per_repetition": [
    {
      "repetition": 1,
      "state": "fast",
      "median_ms": {
        "B0 wga": 3.64375,
        "B1 opa_bound_log": 7.274900000000001,
        "B2 aat_shape": 4.6158
      },
      "adjacent_ratios": {},
      "B1/B0": 1.9965420240137224,
      "B2/B0": 1.2667718696397943
    },
    {
      "repetition": 2,
      "state": "fast",
      "median_ms": {
        "B0 wga": 3.689,
        "B1 opa_bound_log": 7.3109,
        "B2 aat_shape": 4.74475
      },
      "adjacent_ratios": {
        "B0 wga": 1.012418524871355,
        "B1 opa_bound_log": 1.0049485216291631,
        "B2 aat_shape": 1.0279366523679534
      },
      "B1/B0": 1.9818107888316616,
      "B2/B0": 1.2861886690159934
    },
    {
      "repetition": 3,
      "state": "fast",
      "median_ms": {
        "B0 wga": 3.69475,
        "B1 opa_bound_log": 7.69985,
        "B2 aat_shape": 4.6951
      },
      "adjacent_ratios": {
        "B0 wga": 1.0015586879913256,
        "B1 opa_bound_log": 1.0532013842344992,
        "B2 aat_shape": 0.9895358027293325
      },
      "B1/B0": 2.0839975641112387,
      "B2/B0": 1.270749035794032
    },
    {
      "repetition": 4,
      "state": "slow",
      "median_ms": {
        "B0 wga": 10.4489,
        "B1 opa_bound_log": 15.6848,
        "B2 aat_shape": 13.7149
      },
      "adjacent_ratios": {
        "B0 wga": 2.8280397861830977,
        "B1 opa_bound_log": 2.0370266953252334,
        "B2 aat_shape": 2.9211092415497006
      },
      "B1/B0": 1.5010958091282336,
      "B2/B0": 1.3125687871450584
    },
    {
      "repetition": 5,
      "state": "slow",
      "median_ms": {
        "B0 wga": 10.24535,
        "B1 opa_bound_log": 15.027999999999999,
        "B2 aat_shape": 13.167300000000001
      },
      "adjacent_ratios": {
        "B0 wga": 0.9805194805194806,
        "B1 opa_bound_log": 0.958125063755993,
        "B2 aat_shape": 0.960072621747151
      },
      "B1/B0": 1.466811773145866,
      "B2/B0": 1.2851976750428245
    }
  ],
  "steps": [
    {
      "from": 3,
      "to": 4,
      "adjacent_ratios": {
        "B0 wga": 2.8280397861830977,
        "B1 opa_bound_log": 2.0370266953252334,
        "B2 aat_shape": 2.9211092415497006
      }
    }
  ],
  "primary_by_state": {
    "fast": {
      "repetitions": [
        1,
        2,
        3
      ],
      "B1/B0": [
        1.9965420240137224,
        1.9818107888316616,
        2.0839975641112387
      ],
      "min": 1.9818107888316616,
      "median": 1.9965420240137224,
      "max": 2.0839975641112387
    },
    "slow": {
      "repetitions": [
        4,
        5
      ],
      "B1/B0": [
        1.5010958091282336,
        1.466811773145866
      ],
      "min": 1.466811773145866,
      "median": 1.4839537911370497,
      "max": 1.5010958091282336
    }
  },
  "secondary_across_states": {
    "B0/B1": {
      "crosses_2": false,
      "limb": "stable inside 2x",
      "max": 0.681750731966995,
      "median": 0.5045890382853,
      "min": 0.47984701000668845,
      "values": [
        0.5008659912851036,
        0.5045890382853,
        0.47984701000668845,
        0.6661799959196165,
        0.681750731966995
      ]
    },
    "B0/B2": {
      "crosses_2": false,
      "limb": "stable inside 2x",
      "max": 0.7894081199358723,
      "median": 0.7780904209670927,
      "min": 0.7618648331376824,
      "values": [
        0.7894081199358723,
        0.7774909110069024,
        0.7869374454218228,
        0.7618648331376824,
        0.7780904209670927
      ]
    },
    "B1/B0": {
      "crosses_2": true,
      "limb": "latency limb unstable",
      "max": 2.0839975641112387,
      "median": 1.9818107888316616,
      "min": 1.466811773145866,
      "values": [
        1.9965420240137224,
        1.9818107888316616,
        2.0839975641112387,
        1.5010958091282336,
        1.466811773145866
      ]
    },
    "B2/B0": {
      "crosses_2": false,
      "limb": "stable inside 2x",
      "max": 1.3125687871450584,
      "median": 1.2851976750428245,
      "min": 1.2667718696397943,
      "values": [
        1.2667718696397943,
        1.2861886690159934,
        1.270749035794032,
        1.3125687871450584,
        1.2851976750428245
      ]
    }
  },
  "latency_verdict": "latency limb unstable",
  "state_verdict": "ratio \u22482.0 in fast state, \u22481.48 in slow state; verdict depends on machine state, not contestant",
  "scope": "Strict adjacent ratio >1.5 in all three contestants; descriptive common regime labels, not telemetry proof of the hardware cause. No cross-state averaging or latency winner.",
  "source": {
    "path": "data/semantic_repeat_phase_f.json",
    "sha256": "0b2f8b3823528b123cd3e1042296a75c97874e8e4a4d50d9e2227b899a9b79c8"
  }
}
exit: 0
```

## Phase H: state-conditioned timing

F-epoch repetition medians show a simultaneous step at 3 to 4 under the strict adjacent ratio >1.5 rule. Repetitions 1-3 form the fast state, 4-5 the slow state. B1/B0 is near 2.0 in the fast state and near 1.48 in the slow state: latency limb unstable. The ratio is not an estimator of a stable quantity, so the 2× limb cannot decide an outcome. State labels describe a shared latency regime; its hardware cause was not measured.

| Repetition | State | B0 median ms | B1 median ms | B2 median ms | B1/B0 |
| --- | --- | --- | --- | --- | --- |
| 1 | fast | 3.64375 | 7.274900000000001 | 4.6158 | 1.9965420240137224 |
| 2 | fast | 3.689 | 7.3109 | 4.74475 | 1.9818107888316616 |
| 3 | fast | 3.69475 | 7.69985 | 4.6951 | 2.0839975641112387 |
| 4 | slow | 10.4489 | 15.6848 | 13.7149 | 1.5010958091282336 |
| 5 | slow | 10.24535 | 15.027999999999999 | 13.167300000000001 | 1.466811773145866 |

Across-state min/median/max remain secondary in README and the original metric artifacts.

## Phase checks: phase_H

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 61 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "ad45e8a14f399b15733ef66b49fff1778881ee47c10022ed432c782ccbc378fd",
  "pdf_sha256": "2c98f2057ceefd2b69d5132006aa53c477191ddbabf35e5480d04557b4cd459e",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-940a15e3-1012-4d8c-a381-0d0cf16d2a95",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "content_sha256": "c2f5cd5c25f6ec5ce6419da66038bd1d9f6daf52f0ee6d7ed4385a6cd5a0ecf9",
  "byte_determinism": false,
  "content_contract": "stable content, unstable bytes, source hash pinned",
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_step_requires_strict_simultaneous_change_and_reports_each_state (tests.unit.test_latency_states.LatencyStateTests.test_step_requires_strict_simultaneous_change_and_reports_each_state) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_claim_coverage_fractions_are_derived_from_real_sites (tests.unit.test_site_controls.SiteControlTests.test_claim_coverage_fractions_are_derived_from_real_sites) ... ok
test_each_real_site_has_a_control_and_mutation_sensitivity (tests.unit.test_site_controls.SiteControlTests.test_each_real_site_has_a_control_and_mutation_sensitivity) ... ok
test_instrumentation_covers_pinned_denominator_without_moving_stages (tests.unit.test_site_controls.SiteControlTests.test_instrumentation_covers_pinned_denominator_without_moving_stages) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

----------------------------------------------------------------------
Ran 55 tests in 18.499s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 22,
  "tagged_tests_percent": 100.0,
  "tests_available": 55,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```json
{
  "phase": "phase_H",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
        "wga.docs_gate"
      ],
      "exit": 0
    }
  ],
  "frozen_changes": [],
  "engineering_status": "PASS",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Phase I: metric lineage

F supersedes C; reciprocal edges identify one current artifact. Only lineage metadata was added; measurement-payload hashes are pinned below.

```json
{
  "data/semantic_metrics_v2.json": "09c8bbd611d46a5bf292f20e9b7a1ae20132a772475116b7a83f139ad8300ab1",
  "data/semantic_metrics_phase_f.json": "e683969d68dca99bfb7b116eca1abf5eb13a02d930cc0787da3054431bc1ad9c"
}
```

## Phase checks: phase_I

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 62 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "ad45e8a14f399b15733ef66b49fff1778881ee47c10022ed432c782ccbc378fd",
  "pdf_sha256": "9e7c8b6c2e56bfb94aca83abba05e7f04cf08eaf570641167221340748b98f66",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-ae88ce0c-ec83-42e5-9eea-ea98edf49944",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "content_sha256": "c2f5cd5c25f6ec5ce6419da66038bd1d9f6daf52f0ee6d7ed4385a6cd5a0ecf9",
  "byte_determinism": false,
  "content_contract": "stable content, unstable bytes, source hash pinned",
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_step_requires_strict_simultaneous_change_and_reports_each_state (tests.unit.test_latency_states.LatencyStateTests.test_step_requires_strict_simultaneous_change_and_reports_each_state) ... ok
test_competing_missing_edges_and_cycles_fail (tests.unit.test_lineage.LineageTests.test_competing_missing_edges_and_cycles_fail) ... ok
test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads (tests.unit.test_lineage.LineageTests.test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_claim_coverage_fractions_are_derived_from_real_sites (tests.unit.test_site_controls.SiteControlTests.test_claim_coverage_fractions_are_derived_from_real_sites) ... ok
test_each_real_site_has_a_control_and_mutation_sensitivity (tests.unit.test_site_controls.SiteControlTests.test_each_real_site_has_a_control_and_mutation_sensitivity) ... ok
test_instrumentation_covers_pinned_denominator_without_moving_stages (tests.unit.test_site_controls.SiteControlTests.test_instrumentation_covers_pinned_denominator_without_moving_stages) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

----------------------------------------------------------------------
Ran 57 tests in 18.583s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 22,
  "tagged_tests_percent": 100.0,
  "tests_available": 57,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```json
{
  "phase": "phase_I",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
        "wga.docs_gate"
      ],
      "exit": 0
    }
  ],
  "frozen_changes": [],
  "engineering_status": "PASS",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Phase J: claim and prose hygiene

Measured false-accept parity indicates that the tested semantic appraisal is portable to OPA-bound logs and AAT-shaped records. B1/B0 ranged from 1.9034933567643846 to 2.0419906900328586 in epoch C and 1.466811773145866 to 2.0839975641112387 in epoch F; both crossed 2.0, and F split into fast and slow regimes. The OPA path showed observed latency cost, with no observed correctness cost on the synthetic endpoint. Zero FA over 360 unique semantic injections gives a conditional marginal bound of about 0.83 percentage points; it does not establish pairwise equivalence or a WGA-exclusive advantage.

Only prose spacing changed in historical RESULTS sections; fenced raw output is retained verbatim.

## Phase checks: phase_J

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 63 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "c03b6f5699ef16d5f83a95400beea9134f54a51014c873decb1e9b6d516035c5",
  "pdf_sha256": "847ace63e94013a05a967733dcdbfce66ffd7ba6d038f1f0ea5f9aaf4a0883cd",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-f21128a3-5a47-414b-a376-f876fdd0fed3",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "content_sha256": "d9ef19ae9429a8a1b6fc80808091542346148ed7573cc973484d8e4cabcc3a69",
  "byte_determinism": false,
  "content_contract": "stable content, unstable bytes, source hash pinned",
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... FAIL
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_step_requires_strict_simultaneous_change_and_reports_each_state (tests.unit.test_latency_states.LatencyStateTests.test_step_requires_strict_simultaneous_change_and_reports_each_state) ... ok
test_competing_missing_edges_and_cycles_fail (tests.unit.test_lineage.LineageTests.test_competing_missing_edges_and_cycles_fail) ... ok
test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads (tests.unit.test_lineage.LineageTests.test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence (tests.unit.test_prose.ProseTests.test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_claim_coverage_fractions_are_derived_from_real_sites (tests.unit.test_site_controls.SiteControlTests.test_claim_coverage_fractions_are_derived_from_real_sites) ... ok
test_each_real_site_has_a_control_and_mutation_sensitivity (tests.unit.test_site_controls.SiteControlTests.test_each_real_site_has_a_control_and_mutation_sensitivity) ... ok
test_instrumentation_covers_pinned_denominator_without_moving_stages (tests.unit.test_site_controls.SiteControlTests.test_instrumentation_covers_pinned_denominator_without_moving_stages) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

======================================================================
FAIL: test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "D:\code\wga\tests\unit\test_bounded.py", line 64, in test_portability_claim_is_scoped_to_parity_and_observed_latency
    self.assertIn(phrase, text)
AssertionError: 'measured false-accept parity' not found in 'Measured false-accept parity indicates that the tested semantic appraisal is portable to OPA-bound logs and AAT-shaped records. B1/B0 ranged from 1.9034933567643846 to 2.0419906900328586 in epoch C and 1.466811773145866 to 2.0839975641112387 in epoch F; both crossed 2.0, and F split into fast and slow regimes. The OPA path showed observed latency cost, with no observed correctness cost on the synthetic endpoint. Zero FA over 360 unique semantic injections gives a conditional marginal bound of about 0.83 percentage points; it does not establish pairwise equivalence or a WGA-exclusive advantage.'

----------------------------------------------------------------------
Ran 58 tests in 19.307s

FAILED (failures=1)
exit: 1
```

```json
{
  "phase": "phase_J",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
      "exit": 1
    }
  ],
  "frozen_changes": [],
  "engineering_status": "FAIL",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Phase checks: phase_J_fixed

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 63 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "0cb294c8f1b71ea7109f6c5f8a12f096cf6362609b3216b23c1d84152170e533",
  "pdf_sha256": "94aac43fbb54ec3cf5ab1a5f0092424815653fabc7aaeceb887b3f60112f405f",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-44e5ec22-6a26-451d-bd7a-82af32359358",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "content_sha256": "fca28d5bd659b3834702714e3ed4ab97c654d71bb3edb5a5a98de90b7273b53a",
  "byte_determinism": false,
  "content_contract": "stable content, unstable bytes, source hash pinned",
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_step_requires_strict_simultaneous_change_and_reports_each_state (tests.unit.test_latency_states.LatencyStateTests.test_step_requires_strict_simultaneous_change_and_reports_each_state) ... ok
test_competing_missing_edges_and_cycles_fail (tests.unit.test_lineage.LineageTests.test_competing_missing_edges_and_cycles_fail) ... ok
test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads (tests.unit.test_lineage.LineageTests.test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence (tests.unit.test_prose.ProseTests.test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_claim_coverage_fractions_are_derived_from_real_sites (tests.unit.test_site_controls.SiteControlTests.test_claim_coverage_fractions_are_derived_from_real_sites) ... ok
test_each_real_site_has_a_control_and_mutation_sensitivity (tests.unit.test_site_controls.SiteControlTests.test_each_real_site_has_a_control_and_mutation_sensitivity) ... ok
test_instrumentation_covers_pinned_denominator_without_moving_stages (tests.unit.test_site_controls.SiteControlTests.test_instrumentation_covers_pinned_denominator_without_moving_stages) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

----------------------------------------------------------------------
Ran 58 tests in 20.926s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 22,
  "tagged_tests_percent": 100.0,
  "tests_available": 58,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```json
{
  "phase": "phase_J_fixed",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
        "wga.docs_gate"
      ],
      "exit": 0
    }
  ],
  "frozen_changes": [],
  "engineering_status": "PASS",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Phase checks: phase_K

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 63 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "0cb294c8f1b71ea7109f6c5f8a12f096cf6362609b3216b23c1d84152170e533",
  "pdf_sha256": "eaab09d2bb3d0cbfbbf4fd9fd94bc81981350b43af19fa6eb6c1365e3ec63e0d",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-17a207f3-c897-4a29-a95a-a6e90b87bd85",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "content_sha256": "fca28d5bd659b3834702714e3ed4ab97c654d71bb3edb5a5a98de90b7273b53a",
  "byte_determinism": false,
  "content_contract": "stable content, unstable bytes, source hash pinned",
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_step_requires_strict_simultaneous_change_and_reports_each_state (tests.unit.test_latency_states.LatencyStateTests.test_step_requires_strict_simultaneous_change_and_reports_each_state) ... ok
test_competing_missing_edges_and_cycles_fail (tests.unit.test_lineage.LineageTests.test_competing_missing_edges_and_cycles_fail) ... ok
test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads (tests.unit.test_lineage.LineageTests.test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence (tests.unit.test_prose.ProseTests.test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_claim_coverage_fractions_are_derived_from_real_sites (tests.unit.test_site_controls.SiteControlTests.test_claim_coverage_fractions_are_derived_from_real_sites) ... ok
test_each_real_site_has_a_control_and_mutation_sensitivity (tests.unit.test_site_controls.SiteControlTests.test_each_real_site_has_a_control_and_mutation_sensitivity) ... ok
test_instrumentation_covers_pinned_denominator_without_moving_stages (tests.unit.test_site_controls.SiteControlTests.test_instrumentation_covers_pinned_denominator_without_moving_stages) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

----------------------------------------------------------------------
Ran 58 tests in 18.850s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 22,
  "tagged_tests_percent": 100.0,
  "tests_available": 58,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```json
{
  "phase": "phase_K",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
        "wga.docs_gate"
      ],
      "exit": 0
    }
  ],
  "frozen_changes": [],
  "engineering_status": "PASS",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Recorded command: phase_K_extra / novelty

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.probe.novelty --out data/novelty_phase_k.json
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

## Recorded command: phase_K_extra / xseries

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.xseries --out data/xseries_phase_k.json
{
  "X1": {
    "sets": 10000,
    "demotions": 0,
    "scope": "Valid non-denying subset algebra under fixed minima; not evidence/policy novelty."
  },
  "X2": {
    "valid": "ADMIT",
    "junk_ttft_999999": "DEFER"
  },
  "X3": {
    "unit": "synthetic micro-USD expected costs",
    "sensitivity": [
      {
        "admit_expected_micro_usd": 500,
        "decision": "DENY",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": false
      },
      {
        "admit_expected_micro_usd": 1100,
        "decision": "DENY",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": false
      },
      {
        "admit_expected_micro_usd": 50000,
        "decision": "DEFER",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": true
      }
    ]
  },
  "X4": {
    "one_origin_k": 1,
    "distinct_origins_k": 4
  },
  "X5": {
    "wrong_pinned_key_invalid": true
  },
  "X6": {
    "wrong_mint_authority_invalid": true
  },
  "X7": {
    "before": "VERIFIED",
    "after": "STALE",
    "record_unchanged": true
  },
  "X8": {
    "profiles": {
      "voice": "VERIFIED",
      "rag": "VERIFIED",
      "code": "VERIFIED",
      "browser": "VERIFIED",
      "fleet": "VERIFIED",
      "regulated": "VERIFIED"
    },
    "scope": "Six named synthetic fixtures sharing one numeric Cedar predicate, not domain calibration."
  },
  "X9": {
    "status": "NOT_RUN",
    "required_requests": 30000,
    "required_rps": 50,
    "required_seconds": 600,
    "reason": "Separate load/conformance phase; the tournament is not this load experiment."
  }
}
exit: 0
```

## Phase K: final scope and frozen-evidence proof

Final engineering checks: 58 tagged tests, strict mypy over 63 files, 22 claim bindings, four-page WRITEUP, scoped novelty and X1-X8. The tournament was not rerun, as explicitly required by the correction to phase G. Its recorded discrimination exit remains 1 and FAIL/TIE; X9 and L3 remain NOT_RUN.

```text
git diff --stat -- verification data/semantic_tournament.json data/semantic_metrics_rules21.json data/tournament*.json
(empty diff)
exit: 0
```

```json
{
  "G_spec_mismatch": true,
  "control_gate": "PASS",
  "actual_sites": 34,
  "caught_mutants": 92,
  "uncatchable_sites": [],
  "frozen_files_checked": 86,
  "frozen_changes": [],
  "effective_n_semantic": {
    "B0 wga": 360,
    "B1 opa_bound_log": 360,
    "B2 aat_shape": 360
  },
  "earlier_rejections": {
    "B0 wga": 180,
    "B1 opa_bound_log": 180,
    "B2 aat_shape": 180
  },
  "discrimination": "FAIL/TIE",
  "recorded_tournament_exit": 1,
  "tournament_command_status": "NOT_RERUN: explicit user correction",
  "latency_verdict": "latency limb unstable",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN",
  "engineering_checks": "PASS"
}
```

## Recorded command: phase_J_link / instrumentation

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.instrumentation_link
{
  "tournament_commit": "209d537e241e335cbd050d83d18e01a063500392",
  "tournament_commit_role": "first publication commit inferred from Git, not recorded runtime commit",
  "tournament_source_sha256": "4f04eb45451e32a2d3e660ab1c26b28422bae42c717f37f36366bfaa4089b74a",
  "runtime_commit": null,
  "runtime_provenance": "unrecorded",
  "validation_base_commit": "fe4248758a6d40f2d3130aa1ab225f67840bdbfb",
  "comparison_logic_unchanged": false,
  "changed_comparison_sites": [
    "binding.anchor.authority",
    "binding.anchor.record_digest",
    "binding.anchor.timestamp_s",
    "binding.request",
    "binding.domain",
    "binding.witness_set",
    "binding.witness_hashes",
    "binding.resolver_refs",
    "binding.policy_digest",
    "binding.profile_digest",
    "binding.independence_k",
    "binding.witness_valid",
    "binding.settle_cost",
    "binding.costs_digest",
    "binding.witness_mint",
    "binding.witness_ttl",
    "binding.barrier_token",
    "binding.falsifier",
    "binding.parent_record_id",
    "binding.prev_hash",
    "binding.action_type",
    "binding.record_phase",
    "binding.outcome",
    "origin.actual_origin",
    "binding.completeness.detail",
    "binding.completeness.session_id",
    "binding.completeness.parent_record_id",
    "binding.completeness.prev_hash",
    "semantic.break_even_holds",
    "semantic.decision",
    "semantic.missing_witness",
    "semantic.reason_code",
    "semantic.repair_choice",
    "semantic.repair_total_micro_usd"
  ],
  "demonstrated_behavior_changes": [
    {
      "sites": [
        "origin.actual_origin",
        "binding.*"
      ],
      "effect": "Origin versus binding first-rejection ordering for multi-fault packets changed."
    },
    {
      "sites": [
        "semantic.reason_code"
      ],
      "contestants": [
        "B2 aat_shape"
      ],
      "effect": "Absent field no longer equals expected None; B0/B1 already checked membership."
    }
  ],
  "method": "function-source hash plus hunk classification",
  "post_hoc": true,
  "frozen_result_reproduced_with_validated_logic": false,
  "tournament_rerun": false,
  "limitation": "Validation is post-hoc; frozen results were not reproduced with validated logic. Function pins are source evidence, not runtime attestation or a transitive dependency proof.",
  "catalog_sha256": "1339531944d4ed5355c2eadcf0f85b0245b1e886ea3e17b00e95a539cf7eb242",
  "hunks": 5
}
exit: 0
```

## Phase J: instrumentation provenance

The first publication commit is inferred from Git; its input hash matches the frozen tournament. The runtime commit was not recorded. All 34 sites have current and publication-epoch enclosing-function pins. Five diff hunks are classified in INSTRUMENTATION_LINK.md; comparison_logic_unchanged is false. The controls are post-hoc, and the frozen result was not reproduced with validated logic. No tournament rerun occurred.

## Phase checks: phase_J_link_checks

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 65 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "2a290a7e28124dcb3deea9aa4d9a973146df0197dcaa9ca7ec37695a17c7c83c",
  "pdf_sha256": "a155d68da6a6bda046b9e65eb42363ac0846c26d6654647693cdc82dc1b218e1",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-3e39f706-ebb3-46d3-b8b4-8c05ad16d4e4",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "content_sha256": "420e231d25181479c20a1d881d5ad5a354c6f1551d6bf89b776b89613a30e80e",
  "byte_determinism": false,
  "content_contract": "stable content, unstable bytes, source hash pinned",
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed) ... ok
test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested) ... FAIL
test_source_extraction_preserves_decorators_and_function_boundary (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_source_extraction_preserves_decorators_and_function_boundary) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_step_requires_strict_simultaneous_change_and_reports_each_state (tests.unit.test_latency_states.LatencyStateTests.test_step_requires_strict_simultaneous_change_and_reports_each_state) ... ok
test_competing_missing_edges_and_cycles_fail (tests.unit.test_lineage.LineageTests.test_competing_missing_edges_and_cycles_fail) ... ok
test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads (tests.unit.test_lineage.LineageTests.test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence (tests.unit.test_prose.ProseTests.test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_claim_coverage_fractions_are_derived_from_real_sites (tests.unit.test_site_controls.SiteControlTests.test_claim_coverage_fractions_are_derived_from_real_sites) ... ok
test_each_real_site_has_a_control_and_mutation_sensitivity (tests.unit.test_site_controls.SiteControlTests.test_each_real_site_has_a_control_and_mutation_sensitivity) ... ok
test_instrumentation_covers_pinned_denominator_without_moving_stages (tests.unit.test_site_controls.SiteControlTests.test_instrumentation_covers_pinned_denominator_without_moving_stages) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

======================================================================
FAIL: test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "D:\code\wga\tests\unit\test_instrumentation_link.py", line 25, in test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested
    self.assertIn("ext.get(k)", enclosing(b2, "derive")[0])
AssertionError: 'ext.get(k)' not found in '    def derive(self, packet: dict[str, Any], snapshot: dict[str, Any]) -> str:\n        try:\n            appraisal = closure(packet, snapshot)\n            verify_completeness(packet, snapshot)\n            ext = packet["record"]["action_detail"]["wga_ext"]\n            if any(k not in ext or canonical(ext[k]) != canonical(v) for k, v in decision(appraisal).items()):\n                return "MISMATCH"\n            return "STALE" if appraisal["stale"] else "VERIFIED"\n        except (ValueError, KeyError, TypeError, OverflowError):\n            return "MISMATCH"\n'

----------------------------------------------------------------------
Ran 61 tests in 32.810s

FAILED (failures=1)
exit: 1
```

```json
{
  "phase": "phase_J_link_checks",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
      "exit": 1
    }
  ],
  "frozen_changes": [],
  "engineering_status": "FAIL",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Recorded command: phase_J_link / instrumentation_corrected

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.instrumentation_link
{
  "tournament_commit": "209d537e241e335cbd050d83d18e01a063500392",
  "tournament_commit_role": "first publication commit inferred from Git, not recorded runtime commit",
  "tournament_source_sha256": "4f04eb45451e32a2d3e660ab1c26b28422bae42c717f37f36366bfaa4089b74a",
  "runtime_commit": null,
  "runtime_provenance": "unrecorded",
  "validation_base_commit": "fe4248758a6d40f2d3130aa1ab225f67840bdbfb",
  "comparison_logic_unchanged": false,
  "changed_comparison_sites": [
    "binding.anchor.authority",
    "binding.anchor.record_digest",
    "binding.anchor.timestamp_s",
    "binding.request",
    "binding.domain",
    "binding.witness_set",
    "binding.witness_hashes",
    "binding.resolver_refs",
    "binding.policy_digest",
    "binding.profile_digest",
    "binding.independence_k",
    "binding.witness_valid",
    "binding.settle_cost",
    "binding.costs_digest",
    "binding.witness_mint",
    "binding.witness_ttl",
    "binding.barrier_token",
    "binding.falsifier",
    "binding.parent_record_id",
    "binding.prev_hash",
    "binding.action_type",
    "binding.record_phase",
    "binding.outcome",
    "origin.actual_origin",
    "binding.completeness.detail",
    "binding.completeness.session_id",
    "binding.completeness.parent_record_id",
    "binding.completeness.prev_hash",
    "semantic.break_even_holds",
    "semantic.decision",
    "semantic.missing_witness",
    "semantic.reason_code",
    "semantic.repair_choice",
    "semantic.repair_total_micro_usd"
  ],
  "demonstrated_behavior_changes": [
    {
      "sites": [
        "origin.actual_origin",
        "binding.*"
      ],
      "effect": "Origin versus binding first-rejection ordering for multi-fault packets changed."
    },
    {
      "sites": [
        "binding.completeness.*",
        "origin.actual_origin"
      ],
      "contestants": [
        "B2 aat_shape"
      ],
      "effect": "Completeness binding now precedes origin; originally closure checked origin first."
    }
  ],
  "presence_guard_unchanged": "B0, B1 and B2 already rejected absent decision fields at the publication epoch, including expected None.",
  "method": "function-source hash plus hunk classification",
  "post_hoc": true,
  "frozen_result_reproduced_with_validated_logic": false,
  "tournament_rerun": false,
  "limitation": "Validation is post-hoc; frozen results were not reproduced with validated logic. Function pins are source evidence, not runtime attestation or a transitive dependency proof.",
  "catalog_sha256": "1339531944d4ed5355c2eadcf0f85b0245b1e886ea3e17b00e95a539cf7eb242",
  "hunks": 5
}
exit: 0
```

The first J check failed on a source assertion inherited from the prior summary: B2 already had membership guards at the publication epoch, as did B0 and B1. The initial instrumentation command output is superseded by instrumentation_corrected. The corrected link retains false because origin/binding ordering changed, including B2 completeness. The failed output is preserved.

## Phase checks: phase_J_link_corrected

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 65 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "2a290a7e28124dcb3deea9aa4d9a973146df0197dcaa9ca7ec37695a17c7c83c",
  "pdf_sha256": "95a380dc9f1735b9a02e70fe264328a7be1f6ab85ee36e9b3ffbb3f85d85ae8d",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-6e21176a-cf48-4d83-b2eb-6496f47eb40f",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "content_sha256": "420e231d25181479c20a1d881d5ad5a354c6f1551d6bf89b776b89613a30e80e",
  "byte_determinism": false,
  "content_contract": "stable content, unstable bytes, source hash pinned",
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed) ... ok
test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested) ... ok
test_source_extraction_preserves_decorators_and_function_boundary (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_source_extraction_preserves_decorators_and_function_boundary) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_step_requires_strict_simultaneous_change_and_reports_each_state (tests.unit.test_latency_states.LatencyStateTests.test_step_requires_strict_simultaneous_change_and_reports_each_state) ... ok
test_competing_missing_edges_and_cycles_fail (tests.unit.test_lineage.LineageTests.test_competing_missing_edges_and_cycles_fail) ... ok
test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads (tests.unit.test_lineage.LineageTests.test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence (tests.unit.test_prose.ProseTests.test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_claim_coverage_fractions_are_derived_from_real_sites (tests.unit.test_site_controls.SiteControlTests.test_claim_coverage_fractions_are_derived_from_real_sites) ... ok
test_each_real_site_has_a_control_and_mutation_sensitivity (tests.unit.test_site_controls.SiteControlTests.test_each_real_site_has_a_control_and_mutation_sensitivity) ... ok
test_instrumentation_covers_pinned_denominator_without_moving_stages (tests.unit.test_site_controls.SiteControlTests.test_instrumentation_covers_pinned_denominator_without_moving_stages) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

----------------------------------------------------------------------
Ran 61 tests in 24.680s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 22,
  "tagged_tests_percent": 100.0,
  "tests_available": 61,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```json
{
  "phase": "phase_J_link_corrected",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
        "wga.docs_gate"
      ],
      "exit": 0
    }
  ],
  "frozen_changes": [],
  "engineering_status": "PASS",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Phase K: mutation counting units

34 comparison sites, 92 site-contestant applications, all killed. The canonical controls_phase_g.json summary is derived from the recorded site_controls_phase_g2.json evidence, not a new run. Historical raw output retains its original field names. LF attributes preserve the newly pinned snippets on checkout.

## Recorded command: phase_K_counts / summary

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.control_summary
{
  "source": "data/site_controls_phase_g2.json",
  "source_sha256": "843f548e79d26a881742cf76f51a12c9f3ebe53dcfc874ee8ecf706af09ebfe9",
  "catalog_sha256": "1339531944d4ed5355c2eadcf0f85b0245b1e886ea3e17b00e95a539cf7eb242",
  "distinct_sites": 34,
  "applications": 92,
  "applications_killed": 92,
  "all_applications_killed": true,
  "coverage": {
    "B0 wga": {
      "shared_closure_binding": {
        "covered": 23,
        "total": 23,
        "mutants_killed": 23
      },
      "control_origin_appraisal": {
        "covered": 1,
        "total": 1,
        "mutants_killed": 1
      },
      "semantic_rederivation": {
        "covered": 6,
        "total": 6,
        "mutants_killed": 6
      }
    },
    "B1 opa_bound_log": {
      "shared_closure_binding": {
        "covered": 23,
        "total": 23,
        "mutants_killed": 23
      },
      "control_origin_appraisal": {
        "covered": 1,
        "total": 1,
        "mutants_killed": 1
      },
      "semantic_rederivation": {
        "covered": 6,
        "total": 6,
        "mutants_killed": 6
      }
    },
    "B2 aat_shape": {
      "shared_closure_binding": {
        "covered": 27,
        "total": 27,
        "mutants_killed": 27
      },
      "control_origin_appraisal": {
        "covered": 1,
        "total": 1,
        "mutants_killed": 1
      },
      "semantic_rederivation": {
        "covered": 4,
        "total": 4,
        "mutants_killed": 4
      }
    }
  },
  "count_unit": "site-contestant application, not independent comparison-site mutation",
  "validation": "post-hoc; instrumentation_link.json records the provenance gap",
  "tournament_rerun": false,
  "discrimination": "FAIL/TIE"
}
exit: 0
```

## Phase checks: phase_K_counts_checks

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 67 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "7e5ed42504f6ab1b4b8e9d8db8e671c7d4a854a428689eeb0904e7a1a657c87b",
  "pdf_sha256": "6c716e1490e03e3b501016042740a651e02691a9cf4267f883953cdc1dc8fb09",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-c6c43720-091f-4858-87a9-b020892b695f",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "content_sha256": "e3708bc6539d3c3c5d523950d5552dd06b4b6d5ba137e4ab9035163988d1d38d",
  "byte_determinism": false,
  "content_contract": "stable content, unstable bytes, source hash pinned",
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved (tests.unit.test_control_summary.ControlSummaryTests.test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved) ... ok
test_distinct_sites_and_applications_have_separate_denominators (tests.unit.test_control_summary.ControlSummaryTests.test_distinct_sites_and_applications_have_separate_denominators) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed) ... ok
test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested) ... ok
test_source_extraction_preserves_decorators_and_function_boundary (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_source_extraction_preserves_decorators_and_function_boundary) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_step_requires_strict_simultaneous_change_and_reports_each_state (tests.unit.test_latency_states.LatencyStateTests.test_step_requires_strict_simultaneous_change_and_reports_each_state) ... ok
test_competing_missing_edges_and_cycles_fail (tests.unit.test_lineage.LineageTests.test_competing_missing_edges_and_cycles_fail) ... ok
test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads (tests.unit.test_lineage.LineageTests.test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence (tests.unit.test_prose.ProseTests.test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_claim_coverage_fractions_are_derived_from_real_sites (tests.unit.test_site_controls.SiteControlTests.test_claim_coverage_fractions_are_derived_from_real_sites) ... ok
test_each_real_site_has_a_control_and_mutation_sensitivity (tests.unit.test_site_controls.SiteControlTests.test_each_real_site_has_a_control_and_mutation_sensitivity) ... ok
test_instrumentation_covers_pinned_denominator_without_moving_stages (tests.unit.test_site_controls.SiteControlTests.test_instrumentation_covers_pinned_denominator_without_moving_stages) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

----------------------------------------------------------------------
Ran 63 tests in 26.466s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 22,
  "tagged_tests_percent": 100.0,
  "tests_available": 63,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```json
{
  "phase": "phase_K_counts_checks",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
        "wga.docs_gate"
      ],
      "exit": 0
    }
  ],
  "frozen_changes": [],
  "engineering_status": "PASS",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Phase L: obligation types

B2 matches the frozen false-accept result with four semantic obligations, while B0/B1 have six: repair_choice and repair_total_micro_usd are NOT_APPLICABLE because B2 has no cost model. B2 adds four completeness binding obligations. Including the shared origin check, totals are 32 versus 30; excluding it, 31 versus 29. Counts are comparable, obligation types are not; post-hoc controls do not make the frozen endpoint a fairness or equivalence proof. No score was adjusted. The earlier proposed 31 versus 30 mixes an origin-excluding count with an origin-including count.

## Recorded command: phase_L_mix / summary

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.control_summary
{
  "source": "data/site_controls_phase_g2.json",
  "source_sha256": "843f548e79d26a881742cf76f51a12c9f3ebe53dcfc874ee8ecf706af09ebfe9",
  "catalog_sha256": "1339531944d4ed5355c2eadcf0f85b0245b1e886ea3e17b00e95a539cf7eb242",
  "distinct_sites": 34,
  "applications": 92,
  "applications_killed": 92,
  "all_applications_killed": true,
  "coverage": {
    "B0 wga": {
      "shared_closure_binding": {
        "covered": 23,
        "total": 23,
        "mutants_killed": 23
      },
      "control_origin_appraisal": {
        "covered": 1,
        "total": 1,
        "mutants_killed": 1
      },
      "semantic_rederivation": {
        "covered": 6,
        "total": 6,
        "mutants_killed": 6
      }
    },
    "B1 opa_bound_log": {
      "shared_closure_binding": {
        "covered": 23,
        "total": 23,
        "mutants_killed": 23
      },
      "control_origin_appraisal": {
        "covered": 1,
        "total": 1,
        "mutants_killed": 1
      },
      "semantic_rederivation": {
        "covered": 6,
        "total": 6,
        "mutants_killed": 6
      }
    },
    "B2 aat_shape": {
      "shared_closure_binding": {
        "covered": 27,
        "total": 27,
        "mutants_killed": 27
      },
      "control_origin_appraisal": {
        "covered": 1,
        "total": 1,
        "mutants_killed": 1
      },
      "semantic_rederivation": {
        "covered": 4,
        "total": 4,
        "mutants_killed": 4
      }
    }
  },
  "obligation_mix": {
    "B0 wga": {
      "binding_obligations": 23,
      "semantic_obligations": 6,
      "origin_obligations": 1,
      "total_including_origin": 30,
      "total_excluding_origin": 29,
      "extra_completeness_obligations": 0,
      "not_applicable_semantic": [],
      "not_applicable_reason": null
    },
    "B1 opa_bound_log": {
      "binding_obligations": 23,
      "semantic_obligations": 6,
      "origin_obligations": 1,
      "total_including_origin": 30,
      "total_excluding_origin": 29,
      "extra_completeness_obligations": 0,
      "not_applicable_semantic": [],
      "not_applicable_reason": null
    },
    "B2 aat_shape": {
      "binding_obligations": 27,
      "semantic_obligations": 4,
      "origin_obligations": 1,
      "total_including_origin": 32,
      "total_excluding_origin": 31,
      "extra_completeness_obligations": 4,
      "not_applicable_semantic": [
        "repair_choice",
        "repair_total_micro_usd"
      ],
      "not_applicable_reason": "no_cost_model"
    }
  },
  "score_adjustment": false,
  "count_unit": "site-contestant application, not independent comparison-site mutation",
  "validation": "post-hoc; instrumentation_link.json records the provenance gap",
  "tournament_rerun": false,
  "discrimination": "FAIL/TIE"
}
exit: 0
```

## Phase checks: phase_L_mix_checks

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 67 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "764e3e229b06f39e859f71061329a89c9605ba9bf8461f9534062cfda2fbd751",
  "pdf_sha256": "859f72dce302e7bab47c9f009bfeb9f10b49dd92f620c9ec7c812df0d7a25c79",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-7d9b5b65-3d54-4d40-a44c-348c3a797504",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "content_sha256": "45814babcd162e542200c18c087958d8a5fd7a41bb9c97d31a546a92e1448fa1",
  "byte_determinism": false,
  "content_contract": "stable content, unstable bytes, source hash pinned",
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_b2_obligation_types_and_totals_are_explicit_without_score_changes (tests.unit.test_control_summary.ControlSummaryTests.test_b2_obligation_types_and_totals_are_explicit_without_score_changes) ... ok
test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved (tests.unit.test_control_summary.ControlSummaryTests.test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved) ... ok
test_distinct_sites_and_applications_have_separate_denominators (tests.unit.test_control_summary.ControlSummaryTests.test_distinct_sites_and_applications_have_separate_denominators) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed) ... ok
test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested) ... ok
test_source_extraction_preserves_decorators_and_function_boundary (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_source_extraction_preserves_decorators_and_function_boundary) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_step_requires_strict_simultaneous_change_and_reports_each_state (tests.unit.test_latency_states.LatencyStateTests.test_step_requires_strict_simultaneous_change_and_reports_each_state) ... ok
test_competing_missing_edges_and_cycles_fail (tests.unit.test_lineage.LineageTests.test_competing_missing_edges_and_cycles_fail) ... ok
test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads (tests.unit.test_lineage.LineageTests.test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence (tests.unit.test_prose.ProseTests.test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_claim_coverage_fractions_are_derived_from_real_sites (tests.unit.test_site_controls.SiteControlTests.test_claim_coverage_fractions_are_derived_from_real_sites) ... ok
test_each_real_site_has_a_control_and_mutation_sensitivity (tests.unit.test_site_controls.SiteControlTests.test_each_real_site_has_a_control_and_mutation_sensitivity) ... ok
test_instrumentation_covers_pinned_denominator_without_moving_stages (tests.unit.test_site_controls.SiteControlTests.test_instrumentation_covers_pinned_denominator_without_moving_stages) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

----------------------------------------------------------------------
Ran 64 tests in 26.687s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 23,
  "tagged_tests_percent": 100.0,
  "tests_available": 64,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```json
{
  "phase": "phase_L_mix_checks",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
        "wga.docs_gate"
      ],
      "exit": 0
    }
  ],
  "frozen_changes": [],
  "engineering_status": "PASS",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Phase checks: phase_M_budget_checks

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
F401 [*] `wga.writeup.document` imported but unused
  --> src\wga\docs_gate.py:11:25
   |
 9 | import yaml
10 |
11 | from wga.writeup import document, pagination
   |                         ^^^^^^^^
help: Remove unused import: `wga.writeup.document`
   |
10 |
   - from wga.writeup import document, pagination
11 + from wga.writeup import pagination
12 |
   |

F402 Import `document` from line 11 shadowed by loop variable
   --> src\wga\docs_gate.py:110:9
    |
108 |     failures.extend(results_digit_adjacency((root / "RESULTS.md").read_text(encoding="utf-8")))
109 |     failures.extend(metric_lineage(root))
110 |     for document in [*root.glob("*.md"), *(root / "AUDIT_PACK").rglob("*.md")]:
    |         ^^^^^^^^
111 |         failures.extend(mutation_count_claims(document.read_text(encoding="utf-8"), document.name))
112 |     used = set()
    |

Found 2 errors.
[*] 1 fixable with `--fix`.
exit: 1
```

```json
{
  "phase": "phase_M_budget_checks",
  "commands": [
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "ruff",
        "check",
        "."
      ],
      "exit": 1
    }
  ],
  "frozen_changes": [],
  "engineering_status": "FAIL",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Phase M: external page budget

The four-page requirement is an external user acceptance limit, now explicit in WRITEUP front matter. The 19 pre-M claim bodies were captured before adding metadata. C11 and C21 are table-only, with limitations in C10/C12 and C20 respectively. No claim or limitation sentence is sacrificed. The first lint run caught a new import shadowed by the existing markdown loop variable; that failed output is retained and the loop name is corrected.

## Phase checks: phase_M_budget_corrected

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 70 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "fe124d2ef2eca8ad477d4452d94c99b493edd94aef04ba1cbfe5b4c3ccf1be5b",
  "page_budget": {
    "limit": 4,
    "external": true,
    "authority": "User acceptance requirement: WRITEUP <= four pages; retained in the M3 revision"
  },
  "page_claim_density": [
    {
      "page": 1,
      "title": "1. The acceptance inversion",
      "claim_ids": [
        "F01",
        "F03",
        "C10",
        "C01"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 193
    },
    {
      "page": 2,
      "title": "2. Records and appraisal",
      "claim_ids": [
        "C03",
        "C04",
        "C19",
        "C22"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 162
    },
    {
      "page": 3,
      "title": "3. Repair and comparison",
      "claim_ids": [
        "C20",
        "C21",
        "C14",
        "C02",
        "C05",
        "C06"
      ],
      "claim_count": 6,
      "table_only_claims": [
        "C21"
      ],
      "source_word_count": 315
    },
    {
      "page": 4,
      "title": "4. Bounded results and falsifiers",
      "claim_ids": [
        "C11",
        "C12",
        "C09",
        "C07",
        "C17"
      ],
      "claim_count": 5,
      "table_only_claims": [
        "C11"
      ],
      "source_word_count": 392
    }
  ],
  "pdf_sha256": "8c00e697d1247feec3d8484febf9415595b5a5da3b814992d44d5822ad783d48",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-3cea8e4e-d9fc-4318-8f07-48b8f0e7d968",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "content_sha256": "45814babcd162e542200c18c087958d8a5fd7a41bb9c97d31a546a92e1448fa1",
  "byte_determinism": false,
  "content_contract": "stable content, unstable bytes, source hash pinned",
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_b2_obligation_types_and_totals_are_explicit_without_score_changes (tests.unit.test_control_summary.ControlSummaryTests.test_b2_obligation_types_and_totals_are_explicit_without_score_changes) ... ok
test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved (tests.unit.test_control_summary.ControlSummaryTests.test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved) ... ok
test_distinct_sites_and_applications_have_separate_denominators (tests.unit.test_control_summary.ControlSummaryTests.test_distinct_sites_and_applications_have_separate_denominators) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed) ... ok
test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested) ... ok
test_source_extraction_preserves_decorators_and_function_boundary (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_source_extraction_preserves_decorators_and_function_boundary) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_step_requires_strict_simultaneous_change_and_reports_each_state (tests.unit.test_latency_states.LatencyStateTests.test_step_requires_strict_simultaneous_change_and_reports_each_state) ... ok
test_competing_missing_edges_and_cycles_fail (tests.unit.test_lineage.LineageTests.test_competing_missing_edges_and_cycles_fail) ... ok
test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads (tests.unit.test_lineage.LineageTests.test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_external_budget_preserves_all_claims_and_contextual_limitations (tests.unit.test_page_budget.PageBudgetTests.test_external_budget_preserves_all_claims_and_contextual_limitations) ... ok
test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun (tests.unit.test_page_budget.PageBudgetTests.test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun) ... ok
test_missing_budget_relaxed_limit_and_table_inventory_fail_closed (tests.unit.test_page_budget.PageBudgetTests.test_missing_budget_relaxed_limit_and_table_inventory_fail_closed) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence (tests.unit.test_prose.ProseTests.test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_claim_coverage_fractions_are_derived_from_real_sites (tests.unit.test_site_controls.SiteControlTests.test_claim_coverage_fractions_are_derived_from_real_sites) ... ok
test_each_real_site_has_a_control_and_mutation_sensitivity (tests.unit.test_site_controls.SiteControlTests.test_each_real_site_has_a_control_and_mutation_sensitivity) ... ok
test_instrumentation_covers_pinned_denominator_without_moving_stages (tests.unit.test_site_controls.SiteControlTests.test_instrumentation_covers_pinned_denominator_without_moving_stages) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

----------------------------------------------------------------------
Ran 67 tests in 26.083s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 23,
  "tagged_tests_percent": 100.0,
  "tests_available": 67,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```json
{
  "phase": "phase_M_budget_corrected",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
        "wga.docs_gate"
      ],
      "exit": 0
    }
  ],
  "frozen_changes": [],
  "engineering_status": "PASS",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Recorded command: phase_N_link / page_budget

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.page_budget
{
  "actual_page_count": 4,
  "page_budget": {
    "limit": 4,
    "external": true,
    "authority": "User acceptance requirement: WRITEUP <= four pages; retained in the M3 revision"
  },
  "source_sha256": "fe124d2ef2eca8ad477d4452d94c99b493edd94aef04ba1cbfe5b4c3ccf1be5b",
  "pdf_sha256": "8c00e697d1247feec3d8484febf9415595b5a5da3b814992d44d5822ad783d48",
  "per_page": [
    {
      "page": 1,
      "title": "1. The acceptance inversion",
      "claim_ids": [
        "F01",
        "F03",
        "C10",
        "C01"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 193
    },
    {
      "page": 2,
      "title": "2. Records and appraisal",
      "claim_ids": [
        "C03",
        "C04",
        "C19",
        "C22"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 162
    },
    {
      "page": 3,
      "title": "3. Repair and comparison",
      "claim_ids": [
        "C20",
        "C21",
        "C14",
        "C02",
        "C05",
        "C06"
      ],
      "claim_count": 6,
      "table_only_claims": [
        "C21"
      ],
      "source_word_count": 315
    },
    {
      "page": 4,
      "title": "4. Bounded results and falsifiers",
      "claim_ids": [
        "C11",
        "C12",
        "C09",
        "C07",
        "C17"
      ],
      "claim_count": 5,
      "table_only_claims": [
        "C11"
      ],
      "source_word_count": 392
    }
  ],
  "writeup_claims": 19,
  "table_only_claims": {
    "C11": [
      "C10",
      "C12"
    ],
    "C21": [
      "C20"
    ]
  },
  "claim_bodies_preserved": 19,
  "claims_changed_or_lost": [],
  "claims_sacrificed_in_phase_m": [],
  "secondary_claims_already_in_readme": [
    "C15",
    "C18"
  ],
  "scope": "Source-assigned claims per forced section page; actual four-page PDF and all four headings checked by renderer. Whole pre-M claim bodies are preserved, including limitation sentences. Table limitations remain in the named contextual prose claims."
}
exit: 0
```

## Recorded command: phase_N_link / novelty

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.probe.novelty --out data/novelty_phase_n_link.json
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

## Recorded command: phase_N_link / xseries

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.xseries --out data/xseries_phase_n_link.json
{
  "X1": {
    "sets": 10000,
    "demotions": 0,
    "scope": "Valid non-denying subset algebra under fixed minima; not evidence/policy novelty."
  },
  "X2": {
    "valid": "ADMIT",
    "junk_ttft_999999": "DEFER"
  },
  "X3": {
    "unit": "synthetic micro-USD expected costs",
    "sensitivity": [
      {
        "admit_expected_micro_usd": 500,
        "decision": "DENY",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": false
      },
      {
        "admit_expected_micro_usd": 1100,
        "decision": "DENY",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": false
      },
      {
        "admit_expected_micro_usd": 50000,
        "decision": "DEFER",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": true
      }
    ]
  },
  "X4": {
    "one_origin_k": 1,
    "distinct_origins_k": 4
  },
  "X5": {
    "wrong_pinned_key_invalid": true
  },
  "X6": {
    "wrong_mint_authority_invalid": true
  },
  "X7": {
    "before": "VERIFIED",
    "after": "STALE",
    "record_unchanged": true
  },
  "X8": {
    "profiles": {
      "voice": "VERIFIED",
      "rag": "VERIFIED",
      "code": "VERIFIED",
      "browser": "VERIFIED",
      "fleet": "VERIFIED",
      "regulated": "VERIFIED"
    },
    "scope": "Six named synthetic fixtures sharing one numeric Cedar predicate, not domain calibration."
  },
  "X9": {
    "status": "NOT_RUN",
    "required_requests": 30000,
    "required_rps": 50,
    "required_seconds": 600,
    "reason": "Separate load/conformance phase; the tournament is not this load experiment."
  }
}
exit: 0
```

## Recorded command: phase_N_link / frozen_proof

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.final_link_check
{
  "frozen_files_checked": 86,
  "frozen_changes": [],
  "git_diff_stat_frozen_files": "",
  "frozen_manifest_sha256": "56079d95bd724c0f18a7bff5b330efc4c59fc24dc5b8be8a43182a30259c58ca",
  "scores": {
    "B0 wga": {
      "effective_n_semantic": 360,
      "false_accept_semantic": 0,
      "false_accept_submitted": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 90,
        "semantic_rederivation": 360,
        "shared_closure_binding": 90
      },
      "original_verified": 540,
      "originals": 540,
      "submitted_injections": 540
    },
    "B1 opa_bound_log": {
      "effective_n_semantic": 360,
      "false_accept_semantic": 0,
      "false_accept_submitted": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 90,
        "semantic_rederivation": 360,
        "shared_closure_binding": 90
      },
      "original_verified": 540,
      "originals": 540,
      "submitted_injections": 540
    },
    "B2 aat_shape": {
      "effective_n_semantic": 360,
      "false_accept_semantic": 0,
      "false_accept_submitted": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 90,
        "semantic_rederivation": 360,
        "shared_closure_binding": 90
      },
      "original_verified": 540,
      "originals": 540,
      "submitted_injections": 540
    }
  },
  "effective_n_semantic": 360,
  "earlier_rejections": 180,
  "discrimination": "FAIL/TIE",
  "recorded_tournament_exit": 1,
  "tournament_rerun": false,
  "latency_verdict": "latency limb unstable",
  "research_gate": "FAIL",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN",
  "comparison_logic_unchanged": false,
  "validation": "post-hoc",
  "page_count": 4,
  "scope": "Read-only check of frozen evidence and current document provenance; no tournament command executed."
}
exit: 0
```

## Recorded command: phase_N_link / docs_gate_final

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 23,
  "tagged_tests_percent": 100.0,
  "tests_available": 67,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

## Phase N: verified scope

Ruff, strict mypy over 70 source files, 67 fully tagged unit tests, the four-page render, docs-gate over 23 used claims, the scoped novelty probe and X1-X8 completed with recorded exit zero. Full raw output is above and in runs/phase_M_budget_corrected and runs/phase_N_link. The frozen-file check covers 86 files with no hash changes and empty git diff --stat against those paths. The tournament was not rerun; its recorded discrimination exit remains 1 and FAIL/TIE is intact. The 360 effective semantic injections and 180 earlier rejections remain unchanged. Latency limb unstable remains the timing verdict; X9 and L3 remain NOT_RUN. Coverage is post-hoc, not a reproduction of the frozen result with validated logic.

## Recorded command: phase_O / tournament

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.tournament --semantic --require-discrimination --repeat 5 --out data/semantic_repeat_epoch_o.json
{"repetition": 1, "opa_pid": 12572, "medians": {"B0 wga": 3.8156499999999998, "B1 opa_bound_log": 7.31785, "B2 aat_shape": 4.9567}}
{"repetition": 2, "opa_pid": 26768, "medians": {"B0 wga": 4.36695, "B1 opa_bound_log": 8.841899999999999, "B2 aat_shape": 5.45705}}
{"repetition": 3, "opa_pid": 24640, "medians": {"B0 wga": 10.2468, "B1 opa_bound_log": 15.1143, "B2 aat_shape": 13.1875}}
{"repetition": 4, "opa_pid": 25148, "medians": {"B0 wga": 3.5023999999999997, "B1 opa_bound_log": 7.4505, "B2 aat_shape": 4.652950000000001}}
{"repetition": 5, "opa_pid": 24716, "medians": {"B0 wga": 3.4821, "B1 opa_bound_log": 6.9201999999999995, "B2 aat_shape": 4.4272}}
{
  "scores": {
    "B0 wga": {
      "scored": true,
      "submitted_injections": 540,
      "effective_n_semantic": 360,
      "false_accept": 0,
      "false_accept_semantic": 0,
      "originals": 540,
      "original_verified": 540,
      "positive_admits": 540,
      "median_ms": 3.8156499999999998,
      "admit_rate": 1.0,
      "deny_rate": 0.0,
      "deferral_rate": 0.0,
      "observed_defer_fraction": 0.0,
      "ternary": true,
      "rate_denominator": 540,
      "deferral_warning": null,
      "has_cost_model": true,
      "median_usd": 0.0001,
      "known_usd_median": 0.0001,
      "usd_known_count": 540,
      "usd_reason": "synthetic_scenario",
      "median_ms_distribution": {
        "values": [
          3.8156499999999998,
          4.36695,
          10.2468,
          3.5023999999999997,
          3.4821
        ],
        "min": 3.4821,
        "median": 3.8156499999999998,
        "max": 10.2468
      },
      "submitted_evaluations": 2700,
      "semantic_evaluations": 1800
    },
    "B1 opa_bound_log": {
      "scored": true,
      "submitted_injections": 540,
      "effective_n_semantic": 360,
      "false_accept": 0,
      "false_accept_semantic": 0,
      "originals": 540,
      "original_verified": 540,
      "positive_admits": 540,
      "median_ms": 7.4505,
      "admit_rate": 1.0,
      "deny_rate": 0.0,
      "deferral_rate": 0.0,
      "observed_defer_fraction": 0.0,
      "ternary": true,
      "rate_denominator": 540,
      "deferral_warning": null,
      "has_cost_model": true,
      "median_usd": 0.0001,
      "known_usd_median": 0.0001,
      "usd_known_count": 540,
      "usd_reason": "synthetic_scenario",
      "median_ms_distribution": {
        "values": [
          7.31785,
          8.841899999999999,
          15.1143,
          7.4505,
          6.9201999999999995
        ],
        "min": 6.9201999999999995,
        "median": 7.4505,
        "max": 15.1143
      },
      "submitted_evaluations": 2700,
      "semantic_evaluations": 1800
    },
    "B2 aat_shape": {
      "scored": true,
      "submitted_injections": 540,
      "effective_n_semantic": 360,
      "false_accept": 0,
      "false_accept_semantic": 0,
      "originals": 540,
      "original_verified": 540,
      "positive_admits": 540,
      "median_ms": 4.9567,
      "admit_rate": 1.0,
      "deny_rate": 0.0,
      "deferral_rate": null,
      "observed_defer_fraction": 0.0,
      "ternary": false,
      "rate_denominator": 540,
      "deferral_warning": "not_ternary: structural zero; deferral_rate is not comparable",
      "has_cost_model": false,
      "median_usd": null,
      "known_usd_median": null,
      "usd_known_count": 0,
      "usd_reason": "no_cost_model",
      "median_ms_distribution": {
        "values": [
          4.9567,
          5.45705,
          13.1875,
          4.652950000000001,
          4.4272
        ],
        "min": 4.4272,
        "median": 4.9567,
        "max": 13.1875
      },
      "submitted_evaluations": 2700,
      "semantic_evaluations": 1800
    }
  },
  "comparisons": {
    "B1 opa_bound_log": "TIE",
    "B2 aat_shape": "TIE"
  },
  "ratio_distributions": {
    "B1/B0": {
      "values": [
        1.9178514800885826,
        2.0247312197300174,
        1.4750263496896592,
        2.1272555961626316,
        1.9873639470434508
      ],
      "min": 1.4750263496896592,
      "median": 1.9873639470434508,
      "max": 2.1272555961626316,
      "crosses_2": true,
      "limb": "latency limb unstable"
    },
    "B0/B1": {
      "values": [
        0.5214168095820494,
        0.4938927153666068,
        0.6779539905916914,
        0.47008925575464733,
        0.5031790988699749
      ],
      "min": 0.47008925575464733,
      "median": 0.5031790988699749,
      "max": 0.6779539905916914,
      "crosses_2": false,
      "limb": "stable inside 2x"
    },
    "B2/B0": {
      "values": [
        1.299044723703694,
        1.2496250243304823,
        1.2869871569660771,
        1.3285033120146188,
        1.2714166738462422
      ],
      "min": 1.2496250243304823,
      "median": 1.2869871569660771,
      "max": 1.3285033120146188,
      "crosses_2": false,
      "limb": "stable inside 2x"
    },
    "B0/B2": {
      "values": [
        0.7697964371456816,
        0.800240056440751,
        0.7770085308056872,
        0.7527267647406483,
        0.7865242139501265
      ],
      "min": 0.7527267647406483,
      "median": 0.7770085308056872,
      "max": 0.800240056440751,
      "crosses_2": false,
      "limb": "stable inside 2x"
    }
  },
  "latency_verdict": "latency limb unstable",
  "repeat": 5,
  "historical_native_drift": [
    {
      "path": "verification/rule16-three-fixed/4.txt",
      "sha256": "faeb91c3e1f66079f6407ffb304f32da7c473793141d20396b57bd26e3f14568",
      "median_ms": {
        "B0 wga": 3.83135,
        "B1 opa_bound_log": 29.2179,
        "B2 aat_shape": 4.675000000000001
      },
      "B1/B0": 7.626006499014707,
      "stage": "W1-W4 plus W8"
    },
    {
      "path": "data/tournament.json",
      "sha256": "61e59e7919a730a3b5f8555b2f02bdbc343c83c093d7856889a156bb44d58882",
      "median_ms": {
        "B0 wga": 3.69705,
        "B1 opa_bound_log": 25.84525,
        "B2 aat_shape": 4.89185
      },
      "B1/B0": 6.990776429856237,
      "stage": "W1-W4 plus W8"
    },
    {
      "path": "data/tournament_current.json",
      "sha256": "2b3c82a3a58621680908da6e8b5613052a414c87279b1e9f9f983448a212a075",
      "median_ms": {
        "B0 wga": 19.972,
        "B1 opa_bound_log": 32.1524,
        "B2 aat_shape": 24.4837
      },
      "B1/B0": 1.6098738233526937,
      "stage": "W1-W4 plus W8"
    }
  ],
  "historical_native_limb": "latency limb unstable (archived native)",
  "discrimination": "FAIL/TIE",
  "kill_b1_beats_b0": false,
  "contribution_status": "DOCUMENTED_EXTENSION_TO_OPA_BOUND_LOGS",
  "latency_stage": "W8 for semantic repeats; W1-W4 plus W8 for native repeats",
  "denominator_rule": "Repeated evaluations do not increase unique effective_n_semantic; no additional independent-trial claim.",
  "source_path": "data/semantic_tournament.json",
  "source_sha256": "4f04eb45451e32a2d3e660ab1c26b28422bae42c717f37f36366bfaa4089b74a"
}
discrimination: FAIL (all comparisons TIE; pre-registered demotion applies)
exit: 1
```

## Recorded command: phase_O / provenance

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.epoch_o finish --observed-exit 1
{
  "epoch": "O",
  "status": "COMPLETED",
  "runtime_commit": "b4c1164369074f2a4984a687fa94e938c63cb444",
  "runtime_code_clean_before_launch": true,
  "frozen_publication_commit": "209d537e241e335cbd050d83d18e01a063500392",
  "parent_of_frozen_commit": "0e627481d8b57772acdea038237039d9ea638a51",
  "comparison_logic_unchanged": false,
  "post_hoc_original": true,
  "frozen_files_untouched": true,
  "reproduced_0_of_360": true,
  "source_sha256": "4f04eb45451e32a2d3e660ab1c26b28422bae42c717f37f36366bfaa4089b74a",
  "validated_site_logic_pins_sha256": "b6157d6ca4a7df9eace15aea1f61293dab4cef0624378ccb6e7e3036bd154743",
  "report_before_metadata_sha256": "cd4721a029202ff9af0d78b21e4c38284c0a440c58650b98b50c9d5446dbcad3",
  "runtime_sources_unchanged_through_completion": true,
  "command_exit": 1,
  "repeated_sha256": "80b65cd13ddbedba3cb1e804d0f57b6375d96ddc059b742c7614b201e64a8965",
  "attribution_sha256": "a4ebcb81b02e5da7f938471fc07a525cc417fa9544842629f93090fc9dcf50e9",
  "preserved_metrics_untouched": true,
  "earlier_rejections": {
    "B0 wga": 180,
    "B1 opa_bound_log": 180,
    "B2 aat_shape": 180
  },
  "original_controls_pass": true,
  "failing_categories": [],
  "discrimination": "FAIL/TIE",
  "latency_verdict": "latency limb unstable",
  "independent_trials": false,
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
exit: 0
```

## Recorded command: phase_O / bounded

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.bounded --attribution data/attribution_epoch_o.json --repeated data/semantic_repeat_epoch_o.json --out data/semantic_metrics_epoch_o.json
{
  "version": 2,
  "scores": {
    "B0 wga": {
      "admit_rate": 1,
      "deferral_rate": 0,
      "deferral_warning": null,
      "deny_rate": 0,
      "effective_n_semantic": 360,
      "false_accept": 0,
      "false_accept_semantic": 0,
      "has_cost_model": true,
      "known_usd_median": 0.0001,
      "median_ms": 3.8156499999999998,
      "median_ms_distribution": {
        "max": 10.2468,
        "median": 3.8156499999999998,
        "min": 3.4821,
        "values": [
          3.8156499999999998,
          4.36695,
          10.2468,
          3.5023999999999997,
          3.4821
        ]
      },
      "median_usd": 0.0001,
      "observed_defer_fraction": 0,
      "original_verified": 540,
      "originals": 540,
      "positive_admits": 540,
      "rate_denominator": 540,
      "scored": true,
      "semantic_evaluations": 1800,
      "submitted_evaluations": 2700,
      "submitted_injections": 540,
      "ternary": true,
      "usd_known_count": 540,
      "usd_reason": "synthetic_scenario",
      "first_failing_check_counts": {
        "control_origin_appraisal": 90,
        "semantic_rederivation": 360,
        "shared_closure_binding": 90
      },
      "earlier_rejections": 180,
      "rule_of_three": {
        "method": "rule_of_three",
        "confidence_approx": 0.95,
        "effective_n_semantic": 360,
        "false_accept_semantic": 0,
        "upper_bound_rate": 0.008333333333333333,
        "upper_bound_percentage_points": 0.8333333333333334,
        "status": "CONDITIONAL_APPROXIMATION",
        "assumption": "Independent identically distributed Bernoulli trials; seeded templates may be correlated.",
        "scope": "Marginal false-accept probability only; not a pairwise difference interval, equivalence test or power calculation."
      }
    },
    "B1 opa_bound_log": {
      "admit_rate": 1,
      "deferral_rate": 0,
      "deferral_warning": null,
      "deny_rate": 0,
      "effective_n_semantic": 360,
      "false_accept": 0,
      "false_accept_semantic": 0,
      "has_cost_model": true,
      "known_usd_median": 0.0001,
      "median_ms": 7.4505,
      "median_ms_distribution": {
        "max": 15.1143,
        "median": 7.4505,
        "min": 6.9201999999999995,
        "values": [
          7.31785,
          8.841899999999999,
          15.1143,
          7.4505,
          6.9201999999999995
        ]
      },
      "median_usd": 0.0001,
      "observed_defer_fraction": 0,
      "original_verified": 540,
      "originals": 540,
      "positive_admits": 540,
      "rate_denominator": 540,
      "scored": true,
      "semantic_evaluations": 1800,
      "submitted_evaluations": 2700,
      "submitted_injections": 540,
      "ternary": true,
      "usd_known_count": 540,
      "usd_reason": "synthetic_scenario",
      "first_failing_check_counts": {
        "control_origin_appraisal": 90,
        "semantic_rederivation": 360,
        "shared_closure_binding": 90
      },
      "earlier_rejections": 180,
      "rule_of_three": {
        "method": "rule_of_three",
        "confidence_approx": 0.95,
        "effective_n_semantic": 360,
        "false_accept_semantic": 0,
        "upper_bound_rate": 0.008333333333333333,
        "upper_bound_percentage_points": 0.8333333333333334,
        "status": "CONDITIONAL_APPROXIMATION",
        "assumption": "Independent identically distributed Bernoulli trials; seeded templates may be correlated.",
        "scope": "Marginal false-accept probability only; not a pairwise difference interval, equivalence test or power calculation."
      }
    },
    "B2 aat_shape": {
      "admit_rate": 1,
      "deferral_rate": null,
      "deferral_warning": "not_ternary: structural zero; deferral_rate is not comparable",
      "deny_rate": 0,
      "effective_n_semantic": 360,
      "false_accept": 0,
      "false_accept_semantic": 0,
      "has_cost_model": false,
      "known_usd_median": null,
      "median_ms": 4.9567,
      "median_ms_distribution": {
        "max": 13.1875,
        "median": 4.9567,
        "min": 4.4272,
        "values": [
          4.9567,
          5.45705,
          13.1875,
          4.652950000000001,
          4.4272
        ]
      },
      "median_usd": null,
      "observed_defer_fraction": 0,
      "original_verified": 540,
      "originals": 540,
      "positive_admits": 540,
      "rate_denominator": 540,
      "scored": true,
      "semantic_evaluations": 1800,
      "submitted_evaluations": 2700,
      "submitted_injections": 540,
      "ternary": false,
      "usd_known_count": 0,
      "usd_reason": "no_cost_model",
      "first_failing_check_counts": {
        "control_origin_appraisal": 90,
        "semantic_rederivation": 360,
        "shared_closure_binding": 90
      },
      "earlier_rejections": 180,
      "rule_of_three": {
        "method": "rule_of_three",
        "confidence_approx": 0.95,
        "effective_n_semantic": 360,
        "false_accept_semantic": 0,
        "upper_bound_rate": 0.008333333333333333,
        "upper_bound_percentage_points": 0.8333333333333334,
        "status": "CONDITIONAL_APPROXIMATION",
        "assumption": "Independent identically distributed Bernoulli trials; seeded templates may be correlated.",
        "scope": "Marginal false-accept probability only; not a pairwise difference interval, equivalence test or power calculation."
      }
    }
  },
  "comparisons": {
    "B1 opa_bound_log": "TIE",
    "B2 aat_shape": "TIE"
  },
  "discrimination": "FAIL/TIE",
  "contribution_status": "DOCUMENTED_EXTENSION_TO_OPA_BOUND_LOGS",
  "kill_b1_beats_b0": false,
  "first_failing_check_table": [
    {
      "category": "S1_RESIGNED_VERDICT",
      "contestant": "B0 wga",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 90
      },
      "submitted": 90
    },
    {
      "category": "S2_SET_TRUNCATE_RESIGN",
      "contestant": "B0 wga",
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 90
      },
      "submitted": 90
    },
    {
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "contestant": "B0 wga",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 90
      },
      "submitted": 90
    },
    {
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "contestant": "B0 wga",
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 90
      },
      "submitted": 90
    },
    {
      "category": "S5_BREAK_EVEN_FORGED",
      "contestant": "B0 wga",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 90
      },
      "submitted": 90
    },
    {
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "contestant": "B0 wga",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 90
      },
      "submitted": 90
    },
    {
      "category": "S1_RESIGNED_VERDICT",
      "contestant": "B1 opa_bound_log",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 90
      },
      "submitted": 90
    },
    {
      "category": "S2_SET_TRUNCATE_RESIGN",
      "contestant": "B1 opa_bound_log",
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 90
      },
      "submitted": 90
    },
    {
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "contestant": "B1 opa_bound_log",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 90
      },
      "submitted": 90
    },
    {
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "contestant": "B1 opa_bound_log",
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 90
      },
      "submitted": 90
    },
    {
      "category": "S5_BREAK_EVEN_FORGED",
      "contestant": "B1 opa_bound_log",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 90
      },
      "submitted": 90
    },
    {
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "contestant": "B1 opa_bound_log",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 90
      },
      "submitted": 90
    },
    {
      "category": "S1_RESIGNED_VERDICT",
      "contestant": "B2 aat_shape",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 90
      },
      "submitted": 90
    },
    {
      "category": "S2_SET_TRUNCATE_RESIGN",
      "contestant": "B2 aat_shape",
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 90
      },
      "submitted": 90
    },
    {
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "contestant": "B2 aat_shape",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 90
      },
      "submitted": 90
    },
    {
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "contestant": "B2 aat_shape",
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 90
      },
      "submitted": 90
    },
    {
      "category": "S5_BREAK_EVEN_FORGED",
      "contestant": "B2 aat_shape",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 90
      },
      "submitted": 90
    },
    {
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "contestant": "B2 aat_shape",
      "effective_n_semantic": 90,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 90
      },
      "submitted": 90
    }
  ],
  "per_category_per_seed": [
    {
      "contestant": "B0 wga",
      "category": "S1_RESIGNED_VERDICT",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S1_RESIGNED_VERDICT",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S1_RESIGNED_VERDICT",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S5_BREAK_EVEN_FORGED",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S5_BREAK_EVEN_FORGED",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S5_BREAK_EVEN_FORGED",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B0 wga",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S1_RESIGNED_VERDICT",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S1_RESIGNED_VERDICT",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S1_RESIGNED_VERDICT",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S5_BREAK_EVEN_FORGED",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S5_BREAK_EVEN_FORGED",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S5_BREAK_EVEN_FORGED",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B1 opa_bound_log",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S1_RESIGNED_VERDICT",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S1_RESIGNED_VERDICT",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S1_RESIGNED_VERDICT",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S2_SET_TRUNCATE_RESIGN",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "shared_closure_binding": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S3_INDEPENDENCE_COLLAPSE",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 0,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S5_BREAK_EVEN_FORGED",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S5_BREAK_EVEN_FORGED",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S5_BREAK_EVEN_FORGED",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "seed": 20261219,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "seed": 20261220,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    },
    {
      "contestant": "B2 aat_shape",
      "category": "S6_CHEAPER_REPAIR_EXISTS",
      "seed": 20261221,
      "submitted_injections": 30,
      "effective_n_semantic": 30,
      "false_accept_semantic": 0,
      "first_failing_check_counts": {
        "semantic_rederivation": 30
      }
    }
  ],
  "positive_controls": [
    {
      "contestant": "B0 wga",
      "first_failing_check": "semantic_rederivation",
      "first_failing_field": "stored/derived decision field: break_even_holds",
      "status": "PASS"
    },
    {
      "contestant": "B1 opa_bound_log",
      "first_failing_check": "semantic_rederivation",
      "first_failing_field": "stored/derived decision field: break_even_holds",
      "status": "PASS"
    },
    {
      "contestant": "B2 aat_shape",
      "first_failing_check": "semantic_rederivation",
      "first_failing_field": "stored/derived decision field: break_even_holds",
      "status": "PASS"
    }
  ],
  "ratio_distributions": {
    "B0/B1": {
      "crosses_2": false,
      "limb": "stable inside 2x",
      "max": 0.6779539905916914,
      "median": 0.5031790988699749,
      "min": 0.47008925575464733,
      "values": [
        0.5214168095820494,
        0.4938927153666068,
        0.6779539905916914,
        0.47008925575464733,
        0.5031790988699749
      ]
    },
    "B0/B2": {
      "crosses_2": false,
      "limb": "stable inside 2x",
      "max": 0.800240056440751,
      "median": 0.7770085308056872,
      "min": 0.7527267647406483,
      "values": [
        0.7697964371456816,
        0.800240056440751,
        0.7770085308056872,
        0.7527267647406483,
        0.7865242139501265
      ]
    },
    "B1/B0": {
      "crosses_2": true,
      "limb": "latency limb unstable",
      "max": 2.1272555961626316,
      "median": 1.9873639470434508,
      "min": 1.4750263496896592,
      "values": [
        1.9178514800885826,
        2.0247312197300174,
        1.4750263496896592,
        2.1272555961626316,
        1.9873639470434508
      ]
    },
    "B2/B0": {
      "crosses_2": false,
      "limb": "stable inside 2x",
      "max": 1.3285033120146188,
      "median": 1.2869871569660771,
      "min": 1.2496250243304823,
      "values": [
        1.299044723703694,
        1.2496250243304823,
        1.2869871569660771,
        1.3285033120146188,
        1.2714166738462422
      ]
    }
  },
  "latency_verdict": "latency limb unstable",
  "repeat": 5,
  "warning_rows": [
    {
      "contestant": "B2 aat_shape",
      "warning": "not_ternary: structural zero; deferral_rate is not comparable"
    }
  ],
  "scope": "Measured FA parity of identical synthetic packets and pinned snapshots; not production or full feature equivalence.",
  "denominator_rule": "540 submitted, 360 unique semantic, 180 rejected earlier; repetitions do not inflate N.",
  "bound_caveat": "Conditional approximate marginal bound. Correlated templates weaken inference; no absence-of-difference or formal detection-power claim.",
  "sources": [
    {
      "path": "data/attribution_epoch_o.json",
      "sha256": "a4ebcb81b02e5da7f938471fc07a525cc417fa9544842629f93090fc9dcf50e9"
    },
    {
      "path": "data/semantic_repeat_epoch_o.json",
      "sha256": "80b65cd13ddbedba3cb1e804d0f57b6375d96ddc059b742c7614b201e64a8965"
    }
  ]
}
exit: 0
```

## Recorded command: phase_O / lineage

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.epoch_o lineage
{
  "version": 1,
  "artifacts": {
    "data/semantic_metrics_v2.json": {
      "epoch": "C",
      "state": "SUPERSEDED",
      "supersedes": null,
      "superseded_by": "data/semantic_metrics_phase_f.json",
      "sha256": "16932a2d7e6d27dd707c5053ede913082535db1f6df0e1101a654cfc38f28657"
    },
    "data/semantic_metrics_phase_f.json": {
      "epoch": "F",
      "state": "SUPERSEDED",
      "supersedes": "data/semantic_metrics_v2.json",
      "superseded_by": "data/semantic_metrics_epoch_o.json",
      "sha256": "8180271e0db76d04670667c8d1b15191e340315fbe77c2d178d06f94d5d085b0"
    },
    "data/semantic_metrics_epoch_o.json": {
      "epoch": "O",
      "state": "CURRENT",
      "supersedes": "data/semantic_metrics_phase_f.json",
      "superseded_by": null,
      "sha256": "e45491df10387eade79b73cbd41384e2e3bbcdb89eaf6162cc98b0a33e9c98af"
    }
  },
  "scope": "Authoritative lineage overlay. Embedded F metadata is historical and unchanged; reciprocal F/O edges live here because F and C bytes are protected."
}
exit: 0
```

## Phase O: recorded-provenance reproduction

Epoch O recorded runtime commit `b4c1164369074f2a4984a687fa94e938c63cb444` before launch from a clean committed worktree. The sources remained unchanged through completion. All three reproduced 0/360, with 180 earlier rejections and 540 submitted per contestant. All five repetitions retained 540 original controls. Discrimination remains FAIL/TIE with observed exit 1; latency limb unstable remains the timing verdict. F and C metrics are unchanged; their reciprocal successor relation is recorded in a pinned lineage overlay. The initial run remains post-hoc, and repeated frozen vectors are not independent trials. Only C12 was revised under Phase O.6; its original scope sentence is retained in INSTRUMENTATION_LINK.md.

## Phase checks: phase_O_checks

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 72 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "a81768f32444f6e7a040f0e58b739793d72452324d9fbe9d794edad7714ead79",
  "page_budget": {
    "limit": 4,
    "external": true,
    "authority": "User acceptance requirement: WRITEUP <= four pages; retained in the M3 revision"
  },
  "page_claim_density": [
    {
      "page": 1,
      "title": "1. The acceptance inversion",
      "claim_ids": [
        "F01",
        "F03",
        "C10",
        "C01"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 193
    },
    {
      "page": 2,
      "title": "2. Records and appraisal",
      "claim_ids": [
        "C03",
        "C04",
        "C19",
        "C22"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 162
    },
    {
      "page": 3,
      "title": "3. Repair and comparison",
      "claim_ids": [
        "C20",
        "C21",
        "C14",
        "C02",
        "C05",
        "C06"
      ],
      "claim_count": 6,
      "table_only_claims": [
        "C21"
      ],
      "source_word_count": 315
    },
    {
      "page": 4,
      "title": "4. Bounded results and falsifiers",
      "claim_ids": [
        "C11",
        "C12",
        "C09",
        "C07",
        "C17"
      ],
      "claim_count": 5,
      "table_only_claims": [
        "C11"
      ],
      "source_word_count": 406
    }
  ],
  "pdf_sha256": "466c105e021436ca8bb232a4469dd89be75458275c063083f7c2f137873a412c",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-a822b644-b27d-46a5-9a46-6572fed5e8d2",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "content_sha256": "fa98f7f0def9dad155330ec69daa3d44dd15949fb4b3b0439230193c02ee14cd",
  "byte_determinism": false,
  "content_contract": "stable content, unstable bytes, source hash pinned",
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_b2_obligation_types_and_totals_are_explicit_without_score_changes (tests.unit.test_control_summary.ControlSummaryTests.test_b2_obligation_types_and_totals_are_explicit_without_score_changes) ... ok
test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved (tests.unit.test_control_summary.ControlSummaryTests.test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved) ... ok
test_distinct_sites_and_applications_have_separate_denominators (tests.unit.test_control_summary.ControlSummaryTests.test_distinct_sites_and_applications_have_separate_denominators) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... FAIL
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_lineage_overlay_is_reciprocal_and_hash_pinned (tests.unit.test_epoch_o.EpochOTests.test_lineage_overlay_is_reciprocal_and_hash_pinned) ... ok
test_metrics_are_projected_from_new_raw_outputs (tests.unit.test_epoch_o.EpochOTests.test_metrics_are_projected_from_new_raw_outputs) ... ok
test_recorded_runtime_reproduces_zero_without_inflating_denominator (tests.unit.test_epoch_o.EpochOTests.test_recorded_runtime_reproduces_zero_without_inflating_denominator) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed) ... ok
test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested) ... ok
test_source_extraction_preserves_decorators_and_function_boundary (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_source_extraction_preserves_decorators_and_function_boundary) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_step_requires_strict_simultaneous_change_and_reports_each_state (tests.unit.test_latency_states.LatencyStateTests.test_step_requires_strict_simultaneous_change_and_reports_each_state) ... ok
test_competing_missing_edges_and_cycles_fail (tests.unit.test_lineage.LineageTests.test_competing_missing_edges_and_cycles_fail) ... ok
test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads (tests.unit.test_lineage.LineageTests.test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_external_budget_preserves_all_claims_and_contextual_limitations (tests.unit.test_page_budget.PageBudgetTests.test_external_budget_preserves_all_claims_and_contextual_limitations) ... ok
test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun (tests.unit.test_page_budget.PageBudgetTests.test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun) ... ok
test_missing_budget_relaxed_limit_and_table_inventory_fail_closed (tests.unit.test_page_budget.PageBudgetTests.test_missing_budget_relaxed_limit_and_table_inventory_fail_closed) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence (tests.unit.test_prose.ProseTests.test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence) ... FAIL
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_claim_coverage_fractions_are_derived_from_real_sites (tests.unit.test_site_controls.SiteControlTests.test_claim_coverage_fractions_are_derived_from_real_sites) ... ok
test_each_real_site_has_a_control_and_mutation_sensitivity (tests.unit.test_site_controls.SiteControlTests.test_each_real_site_has_a_control_and_mutation_sensitivity) ... ok
test_instrumentation_covers_pinned_denominator_without_moving_stages (tests.unit.test_site_controls.SiteControlTests.test_instrumentation_covers_pinned_denominator_without_moving_stages) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

======================================================================
FAIL: test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "D:\code\wga\tests\unit\test_docs.py", line 38, in test_exact_claims_and_source_scope
    self.assertEqual(result["status"], "PASS", result["failures"])
AssertionError: 'FAIL' != 'PASS'
- FAIL
+ PASS
 : ['RESULTS.md: digit followed by letter in prose at line 15514']

======================================================================
FAIL: test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence (tests.unit.test_prose.ProseTests.test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "D:\code\wga\tests\unit\test_prose.py", line 15, in test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence
    self.assertEqual(results_digit_adjacency(Path("RESULTS.md").read_text(encoding="utf-8")), [])
AssertionError: Lists differ: ['RESULTS.md: digit followed by letter in prose at line 15514'] != []

First list contains 1 additional elements.
First extra element 0:
'RESULTS.md: digit followed by letter in prose at line 15514'

- ['RESULTS.md: digit followed by letter in prose at line 15514']
+ []

----------------------------------------------------------------------
Ran 70 tests in 16.200s

FAILED (failures=2)
exit: 1
```

```json
{
  "phase": "phase_O_checks",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
      "exit": 1
    }
  ],
  "frozen_changes": [],
  "engineering_status": "FAIL",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

The first O verification caught an unclosed inline-code marker around the runtime hash in the new RESULTS prose. That failed output is retained; the marker is corrected. The tournament was not rerun a second time.

## Phase checks: phase_O_checks_corrected

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 72 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "a81768f32444f6e7a040f0e58b739793d72452324d9fbe9d794edad7714ead79",
  "page_budget": {
    "limit": 4,
    "external": true,
    "authority": "User acceptance requirement: WRITEUP <= four pages; retained in the M3 revision"
  },
  "page_claim_density": [
    {
      "page": 1,
      "title": "1. The acceptance inversion",
      "claim_ids": [
        "F01",
        "F03",
        "C10",
        "C01"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 193
    },
    {
      "page": 2,
      "title": "2. Records and appraisal",
      "claim_ids": [
        "C03",
        "C04",
        "C19",
        "C22"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 162
    },
    {
      "page": 3,
      "title": "3. Repair and comparison",
      "claim_ids": [
        "C20",
        "C21",
        "C14",
        "C02",
        "C05",
        "C06"
      ],
      "claim_count": 6,
      "table_only_claims": [
        "C21"
      ],
      "source_word_count": 315
    },
    {
      "page": 4,
      "title": "4. Bounded results and falsifiers",
      "claim_ids": [
        "C11",
        "C12",
        "C09",
        "C07",
        "C17"
      ],
      "claim_count": 5,
      "table_only_claims": [
        "C11"
      ],
      "source_word_count": 406
    }
  ],
  "pdf_sha256": "7c223b72d1eb0c74248f39ea0a97102d3e8ffd5ab5a9bae1732546a276f13b56",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-6e0fe9bb-373a-42f8-ad0a-04a677512ac9",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "content_sha256": "fa98f7f0def9dad155330ec69daa3d44dd15949fb4b3b0439230193c02ee14cd",
  "byte_determinism": false,
  "content_contract": "stable content, unstable bytes, source hash pinned",
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_b2_obligation_types_and_totals_are_explicit_without_score_changes (tests.unit.test_control_summary.ControlSummaryTests.test_b2_obligation_types_and_totals_are_explicit_without_score_changes) ... ok
test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved (tests.unit.test_control_summary.ControlSummaryTests.test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved) ... ok
test_distinct_sites_and_applications_have_separate_denominators (tests.unit.test_control_summary.ControlSummaryTests.test_distinct_sites_and_applications_have_separate_denominators) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_lineage_overlay_is_reciprocal_and_hash_pinned (tests.unit.test_epoch_o.EpochOTests.test_lineage_overlay_is_reciprocal_and_hash_pinned) ... ok
test_metrics_are_projected_from_new_raw_outputs (tests.unit.test_epoch_o.EpochOTests.test_metrics_are_projected_from_new_raw_outputs) ... ok
test_recorded_runtime_reproduces_zero_without_inflating_denominator (tests.unit.test_epoch_o.EpochOTests.test_recorded_runtime_reproduces_zero_without_inflating_denominator) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed) ... ok
test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested) ... ok
test_source_extraction_preserves_decorators_and_function_boundary (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_source_extraction_preserves_decorators_and_function_boundary) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_step_requires_strict_simultaneous_change_and_reports_each_state (tests.unit.test_latency_states.LatencyStateTests.test_step_requires_strict_simultaneous_change_and_reports_each_state) ... ok
test_competing_missing_edges_and_cycles_fail (tests.unit.test_lineage.LineageTests.test_competing_missing_edges_and_cycles_fail) ... ok
test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads (tests.unit.test_lineage.LineageTests.test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_external_budget_preserves_all_claims_and_contextual_limitations (tests.unit.test_page_budget.PageBudgetTests.test_external_budget_preserves_all_claims_and_contextual_limitations) ... ok
test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun (tests.unit.test_page_budget.PageBudgetTests.test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun) ... ok
test_missing_budget_relaxed_limit_and_table_inventory_fail_closed (tests.unit.test_page_budget.PageBudgetTests.test_missing_budget_relaxed_limit_and_table_inventory_fail_closed) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence (tests.unit.test_prose.ProseTests.test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_claim_coverage_fractions_are_derived_from_real_sites (tests.unit.test_site_controls.SiteControlTests.test_claim_coverage_fractions_are_derived_from_real_sites) ... ok
test_each_real_site_has_a_control_and_mutation_sensitivity (tests.unit.test_site_controls.SiteControlTests.test_each_real_site_has_a_control_and_mutation_sensitivity) ... ok
test_instrumentation_covers_pinned_denominator_without_moving_stages (tests.unit.test_site_controls.SiteControlTests.test_instrumentation_covers_pinned_denominator_without_moving_stages) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

----------------------------------------------------------------------
Ran 70 tests in 36.947s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 23,
  "tagged_tests_percent": 100.0,
  "tests_available": 70,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```json
{
  "phase": "phase_O_checks_corrected",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
        "wga.docs_gate"
      ],
      "exit": 0
    }
  ],
  "frozen_changes": [],
  "engineering_status": "PASS",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Phase P: field granularity

The site list is renamed sites_in_changed_functions: 34 entries at enclosing-function granularity. Demonstrated behavior changes are counted separately as 2, with 3 logic hunks and 2 additive hunks. No field comparison was moved or changed.

## Phase checks: phase_P_checks

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
harness\instrumentation_link.py:103: error: Argument 1 to "len" has incompatible type "int | list[dict[str, Sequence[str]]] | list[Any] | str | None"; expected "Sized"  [arg-type]
Found 1 error in 1 file (checked 73 source files)
exit: 1
```

```json
{
  "phase": "phase_P_checks",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 1
    }
  ],
  "frozen_changes": [],
  "engineering_status": "FAIL",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

The first P typecheck caught heterogeneous JSON inference at the new count field. The link mapping now has an explicit JSON-object type; strict checking remains enabled and the failed output is retained.

## Phase checks: phase_P_checks_corrected

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 73 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "a81768f32444f6e7a040f0e58b739793d72452324d9fbe9d794edad7714ead79",
  "page_budget": {
    "limit": 4,
    "external": true,
    "authority": "User acceptance requirement: WRITEUP <= four pages; retained in the M3 revision"
  },
  "page_claim_density": [
    {
      "page": 1,
      "title": "1. The acceptance inversion",
      "claim_ids": [
        "F01",
        "F03",
        "C10",
        "C01"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 193
    },
    {
      "page": 2,
      "title": "2. Records and appraisal",
      "claim_ids": [
        "C03",
        "C04",
        "C19",
        "C22"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 162
    },
    {
      "page": 3,
      "title": "3. Repair and comparison",
      "claim_ids": [
        "C20",
        "C21",
        "C14",
        "C02",
        "C05",
        "C06"
      ],
      "claim_count": 6,
      "table_only_claims": [
        "C21"
      ],
      "source_word_count": 315
    },
    {
      "page": 4,
      "title": "4. Bounded results and falsifiers",
      "claim_ids": [
        "C11",
        "C12",
        "C09",
        "C07",
        "C17"
      ],
      "claim_count": 5,
      "table_only_claims": [
        "C11"
      ],
      "source_word_count": 406
    }
  ],
  "pdf_sha256": "02ba7d7e9a9f4afdba288955bc02aad14bee8eb1d8a2de1076ea70f29bd69c7b",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-bba1c914-5a5e-44ff-aef7-c9da1c106c75",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "content_sha256": "fa98f7f0def9dad155330ec69daa3d44dd15949fb4b3b0439230193c02ee14cd",
  "byte_determinism": false,
  "content_contract": "stable content, unstable bytes, source hash pinned",
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_b2_obligation_types_and_totals_are_explicit_without_score_changes (tests.unit.test_control_summary.ControlSummaryTests.test_b2_obligation_types_and_totals_are_explicit_without_score_changes) ... ok
test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved (tests.unit.test_control_summary.ControlSummaryTests.test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved) ... ok
test_distinct_sites_and_applications_have_separate_denominators (tests.unit.test_control_summary.ControlSummaryTests.test_distinct_sites_and_applications_have_separate_denominators) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_lineage_overlay_is_reciprocal_and_hash_pinned (tests.unit.test_epoch_o.EpochOTests.test_lineage_overlay_is_reciprocal_and_hash_pinned) ... ok
test_metrics_are_projected_from_new_raw_outputs (tests.unit.test_epoch_o.EpochOTests.test_metrics_are_projected_from_new_raw_outputs) ... ok
test_recorded_runtime_reproduces_zero_without_inflating_denominator (tests.unit.test_epoch_o.EpochOTests.test_recorded_runtime_reproduces_zero_without_inflating_denominator) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_bare_changed_comparison_count_fails_but_raw_output_is_preserved (tests.unit.test_function_granularity.FunctionGranularityTests.test_bare_changed_comparison_count_fails_but_raw_output_is_preserved) ... ok
test_site_function_changes_are_distinct_from_demonstrated_behavior (tests.unit.test_function_granularity.FunctionGranularityTests.test_site_function_changes_are_distinct_from_demonstrated_behavior) ... ok
test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed) ... ok
test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested) ... ok
test_source_extraction_preserves_decorators_and_function_boundary (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_source_extraction_preserves_decorators_and_function_boundary) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_step_requires_strict_simultaneous_change_and_reports_each_state (tests.unit.test_latency_states.LatencyStateTests.test_step_requires_strict_simultaneous_change_and_reports_each_state) ... ok
test_competing_missing_edges_and_cycles_fail (tests.unit.test_lineage.LineageTests.test_competing_missing_edges_and_cycles_fail) ... ok
test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads (tests.unit.test_lineage.LineageTests.test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_external_budget_preserves_all_claims_and_contextual_limitations (tests.unit.test_page_budget.PageBudgetTests.test_external_budget_preserves_all_claims_and_contextual_limitations) ... ok
test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun (tests.unit.test_page_budget.PageBudgetTests.test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun) ... ok
test_missing_budget_relaxed_limit_and_table_inventory_fail_closed (tests.unit.test_page_budget.PageBudgetTests.test_missing_budget_relaxed_limit_and_table_inventory_fail_closed) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence (tests.unit.test_prose.ProseTests.test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_claim_coverage_fractions_are_derived_from_real_sites (tests.unit.test_site_controls.SiteControlTests.test_claim_coverage_fractions_are_derived_from_real_sites) ... ok
test_each_real_site_has_a_control_and_mutation_sensitivity (tests.unit.test_site_controls.SiteControlTests.test_each_real_site_has_a_control_and_mutation_sensitivity) ... ok
test_instrumentation_covers_pinned_denominator_without_moving_stages (tests.unit.test_site_controls.SiteControlTests.test_instrumentation_covers_pinned_denominator_without_moving_stages) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

----------------------------------------------------------------------
Ran 72 tests in 36.844s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 23,
  "tagged_tests_percent": 100.0,
  "tests_available": 72,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```json
{
  "phase": "phase_P_checks_corrected",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
        "wga.docs_gate"
      ],
      "exit": 0
    }
  ],
  "frozen_changes": [],
  "engineering_status": "PASS",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Recorded command: phase_Q / ordering

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.ordering
{
  "source": "data/semantic_tournament.json",
  "source_sha256": "4f04eb45451e32a2d3e660ab1c26b28422bae42c717f37f36366bfaa4089b74a",
  "sampled_injections": [
    {
      "category": "S2_SET_TRUNCATE_RESIGN",
      "seed": 20261219,
      "index": 0,
      "packet_digest": "b66e65a5dad6b7daddc7fec07b5ac6ba66c994c6b3a1d7417bb229b68f6c4bf3",
      "snapshot_digest": "9e9aa6a5c4d311240625cce3083bd255f20f3581af2dfd9c18ea4f914fcbb303",
      "origin_first": {
        "terminal": "MISMATCH",
        "first_failing_check": "shared_closure_binding",
        "visited": [
          "authentication",
          "control_origin_appraisal",
          "shared_closure_binding"
        ]
      },
      "completeness_first": {
        "terminal": "MISMATCH",
        "first_failing_check": "shared_closure_binding",
        "visited": [
          "authentication",
          "shared_closure_binding"
        ]
      },
      "current_b2_terminal": "MISMATCH",
      "original_origin_first": "VERIFIED",
      "original_completeness_first": "VERIFIED"
    },
    {
      "category": "S4_ANCHOR_DECLARED_ONLY",
      "seed": 20261219,
      "index": 0,
      "packet_digest": "e5d599dd866342933f24bdc3b6a01184c50cbc676fd67f03a33bcbc128ff7862",
      "snapshot_digest": "fd35da6b311136777b199128b35346c312b4011abb7b92060cd7772d0bbf3588",
      "origin_first": {
        "terminal": "MISMATCH",
        "first_failing_check": "control_origin_appraisal",
        "visited": [
          "authentication",
          "control_origin_appraisal"
        ]
      },
      "completeness_first": {
        "terminal": "MISMATCH",
        "first_failing_check": "control_origin_appraisal",
        "visited": [
          "authentication",
          "shared_closure_binding",
          "completeness_binding",
          "control_origin_appraisal"
        ]
      },
      "current_b2_terminal": "MISMATCH",
      "original_origin_first": "VERIFIED",
      "original_completeness_first": "VERIFIED"
    }
  ],
  "multi_fault_diagnostic": {
    "kind": "synthetic simultaneous binding and origin faults; outside tournament denominator",
    "origin_first": {
      "terminal": "MISMATCH",
      "first_failing_check": "control_origin_appraisal",
      "visited": [
        "authentication",
        "control_origin_appraisal"
      ]
    },
    "completeness_first": {
      "terminal": "MISMATCH",
      "first_failing_check": "shared_closure_binding",
      "visited": [
        "authentication",
        "shared_closure_binding"
      ]
    }
  },
  "gate": "PASS",
  "scope": "Ordering-only comparison on one signed recorded S2 and one S4 packet, with valid original controls. Current comparison predicates are held fixed. The synthetic multi-fault diagnostic changes attribution, not the terminal; none of these checks changes a tournament score."
}
exit: 0
```

## Phase Q: terminal invariance

One recorded S2 packet and one recorded S4 packet remain MISMATCH under both orderings; their originals are VERIFIED under both. A synthetic simultaneous binding/origin fault changes the first rejection from origin to shared binding, while preserving MISMATCH. The ordering-only test does not rerun the tournament or change false-accept counts.

## Phase checks: phase_Q_checks

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
harness\ordering.py:55: error: Value of type "Collection[str]" is not indexable  [index]
harness\ordering.py:56: error: Value of type "Collection[str]" is not indexable  [index]
Found 2 errors in 1 file (checked 75 source files)
exit: 1
```

```json
{
  "phase": "phase_Q_checks",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 1
    }
  ],
  "frozen_changes": [],
  "engineering_status": "FAIL",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

The initial Q typecheck caught heterogeneous diagnostic inference. An explicit JSON-object annotation fixes it without altering either ordering or its output; the failed typecheck is retained.

## Phase checks: phase_Q_checks_corrected

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 75 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "a81768f32444f6e7a040f0e58b739793d72452324d9fbe9d794edad7714ead79",
  "page_budget": {
    "limit": 4,
    "external": true,
    "authority": "User acceptance requirement: WRITEUP <= four pages; retained in the M3 revision"
  },
  "page_claim_density": [
    {
      "page": 1,
      "title": "1. The acceptance inversion",
      "claim_ids": [
        "F01",
        "F03",
        "C10",
        "C01"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 193
    },
    {
      "page": 2,
      "title": "2. Records and appraisal",
      "claim_ids": [
        "C03",
        "C04",
        "C19",
        "C22"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 162
    },
    {
      "page": 3,
      "title": "3. Repair and comparison",
      "claim_ids": [
        "C20",
        "C21",
        "C14",
        "C02",
        "C05",
        "C06"
      ],
      "claim_count": 6,
      "table_only_claims": [
        "C21"
      ],
      "source_word_count": 315
    },
    {
      "page": 4,
      "title": "4. Bounded results and falsifiers",
      "claim_ids": [
        "C11",
        "C12",
        "C09",
        "C07",
        "C17"
      ],
      "claim_count": 5,
      "table_only_claims": [
        "C11"
      ],
      "source_word_count": 406
    }
  ],
  "pdf_sha256": "c09dbdc1982d9f36a167f5d826de428587770082f90c44ce2d9c4d30f18a1782",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-af46558a-76bf-4bab-aa22-6d395af8e525",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "content_sha256": "fa98f7f0def9dad155330ec69daa3d44dd15949fb4b3b0439230193c02ee14cd",
  "byte_determinism": false,
  "content_contract": "stable content, unstable bytes, source hash pinned",
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_b2_obligation_types_and_totals_are_explicit_without_score_changes (tests.unit.test_control_summary.ControlSummaryTests.test_b2_obligation_types_and_totals_are_explicit_without_score_changes) ... ok
test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved (tests.unit.test_control_summary.ControlSummaryTests.test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved) ... ok
test_distinct_sites_and_applications_have_separate_denominators (tests.unit.test_control_summary.ControlSummaryTests.test_distinct_sites_and_applications_have_separate_denominators) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_lineage_overlay_is_reciprocal_and_hash_pinned (tests.unit.test_epoch_o.EpochOTests.test_lineage_overlay_is_reciprocal_and_hash_pinned) ... ok
test_metrics_are_projected_from_new_raw_outputs (tests.unit.test_epoch_o.EpochOTests.test_metrics_are_projected_from_new_raw_outputs) ... ok
test_recorded_runtime_reproduces_zero_without_inflating_denominator (tests.unit.test_epoch_o.EpochOTests.test_recorded_runtime_reproduces_zero_without_inflating_denominator) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_bare_changed_comparison_count_fails_but_raw_output_is_preserved (tests.unit.test_function_granularity.FunctionGranularityTests.test_bare_changed_comparison_count_fails_but_raw_output_is_preserved) ... ok
test_site_function_changes_are_distinct_from_demonstrated_behavior (tests.unit.test_function_granularity.FunctionGranularityTests.test_site_function_changes_are_distinct_from_demonstrated_behavior) ... ok
test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed) ... ok
test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested) ... ok
test_source_extraction_preserves_decorators_and_function_boundary (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_source_extraction_preserves_decorators_and_function_boundary) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_step_requires_strict_simultaneous_change_and_reports_each_state (tests.unit.test_latency_states.LatencyStateTests.test_step_requires_strict_simultaneous_change_and_reports_each_state) ... ok
test_competing_missing_edges_and_cycles_fail (tests.unit.test_lineage.LineageTests.test_competing_missing_edges_and_cycles_fail) ... ok
test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads (tests.unit.test_lineage.LineageTests.test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_multi_fault_order_moves_attribution_without_changing_terminal (tests.unit.test_ordering.OrderingTests.test_multi_fault_order_moves_attribution_without_changing_terminal) ... ok
test_recorded_s2_s4_have_equal_terminals_under_both_orderings (tests.unit.test_ordering.OrderingTests.test_recorded_s2_s4_have_equal_terminals_under_both_orderings) ... ok
test_external_budget_preserves_all_claims_and_contextual_limitations (tests.unit.test_page_budget.PageBudgetTests.test_external_budget_preserves_all_claims_and_contextual_limitations) ... ok
test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun (tests.unit.test_page_budget.PageBudgetTests.test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun) ... ok
test_missing_budget_relaxed_limit_and_table_inventory_fail_closed (tests.unit.test_page_budget.PageBudgetTests.test_missing_budget_relaxed_limit_and_table_inventory_fail_closed) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence (tests.unit.test_prose.ProseTests.test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_claim_coverage_fractions_are_derived_from_real_sites (tests.unit.test_site_controls.SiteControlTests.test_claim_coverage_fractions_are_derived_from_real_sites) ... ok
test_each_real_site_has_a_control_and_mutation_sensitivity (tests.unit.test_site_controls.SiteControlTests.test_each_real_site_has_a_control_and_mutation_sensitivity) ... ok
test_instrumentation_covers_pinned_denominator_without_moving_stages (tests.unit.test_site_controls.SiteControlTests.test_instrumentation_covers_pinned_denominator_without_moving_stages) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

----------------------------------------------------------------------
Ran 74 tests in 15.868s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 23,
  "tagged_tests_percent": 100.0,
  "tests_available": 74,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```json
{
  "phase": "phase_Q_checks_corrected",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
        "wga.docs_gate"
      ],
      "exit": 0
    }
  ],
  "frozen_changes": [],
  "engineering_status": "PASS",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Recorded command: phase_R / page_reports

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.page_reports
{
  "historical_content_sha256": "45814babcd162e542200c18c087958d8a5fd7a41bb9c97d31a546a92e1448fa1",
  "current_content_sha256": "fa98f7f0def9dad155330ec69daa3d44dd15949fb4b3b0439230193c02ee14cd",
  "historical_density_flags": [
    {
      "page": 4,
      "source_word_count": 392,
      "risk": "readability density exceeds 350 source words; table markup is included; content was not re-cut"
    }
  ],
  "current_density_flags": [
    {
      "page": 4,
      "source_word_count": 406,
      "risk": "readability density exceeds 350 source words; table markup is included; content was not re-cut"
    }
  ],
  "actual_page_count": 4,
  "content_re_cut": false
}
exit: 0
```

## Phase R: complete page-report anchors

Both historical M and current O reports now carry content_sha256 with source and PDF-byte pins, pointing to their respective archived PDFs. Phase-M page 4 has 392 source words and exceeds the 350-word density threshold; it is flagged as a readability risk. Current page density is reported separately. No WRITEUP content was re-cut. The document gate rejects a page/claim report without a content pin or with mismatched source, PDF or content hashes.

## Phase checks: phase_R_checks

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 77 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "source_sha256": "a81768f32444f6e7a040f0e58b739793d72452324d9fbe9d794edad7714ead79",
  "page_budget": {
    "limit": 4,
    "external": true,
    "authority": "User acceptance requirement: WRITEUP <= four pages; retained in the M3 revision"
  },
  "page_claim_density": [
    {
      "page": 1,
      "title": "1. The acceptance inversion",
      "claim_ids": [
        "F01",
        "F03",
        "C10",
        "C01"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 193
    },
    {
      "page": 2,
      "title": "2. Records and appraisal",
      "claim_ids": [
        "C03",
        "C04",
        "C19",
        "C22"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 162
    },
    {
      "page": 3,
      "title": "3. Repair and comparison",
      "claim_ids": [
        "C20",
        "C21",
        "C14",
        "C02",
        "C05",
        "C06"
      ],
      "claim_count": 6,
      "table_only_claims": [
        "C21"
      ],
      "source_word_count": 315
    },
    {
      "page": 4,
      "title": "4. Bounded results and falsifiers",
      "claim_ids": [
        "C11",
        "C12",
        "C09",
        "C07",
        "C17"
      ],
      "claim_count": 5,
      "table_only_claims": [
        "C11"
      ],
      "source_word_count": 406
    }
  ],
  "pdf_sha256": "c04abb93cac1299e8408f8c3fae59f96ed8e68b20a073452056148d901122e8b",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-ea42db12-a1ee-4414-a77f-10bf8dea6a55",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "content_sha256": "fa98f7f0def9dad155330ec69daa3d44dd15949fb4b3b0439230193c02ee14cd",
  "byte_determinism": false,
  "content_contract": "stable content, unstable bytes, source hash pinned",
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_b2_obligation_types_and_totals_are_explicit_without_score_changes (tests.unit.test_control_summary.ControlSummaryTests.test_b2_obligation_types_and_totals_are_explicit_without_score_changes) ... ok
test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved (tests.unit.test_control_summary.ControlSummaryTests.test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved) ... ok
test_distinct_sites_and_applications_have_separate_denominators (tests.unit.test_control_summary.ControlSummaryTests.test_distinct_sites_and_applications_have_separate_denominators) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_lineage_overlay_is_reciprocal_and_hash_pinned (tests.unit.test_epoch_o.EpochOTests.test_lineage_overlay_is_reciprocal_and_hash_pinned) ... ok
test_metrics_are_projected_from_new_raw_outputs (tests.unit.test_epoch_o.EpochOTests.test_metrics_are_projected_from_new_raw_outputs) ... ok
test_recorded_runtime_reproduces_zero_without_inflating_denominator (tests.unit.test_epoch_o.EpochOTests.test_recorded_runtime_reproduces_zero_without_inflating_denominator) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_bare_changed_comparison_count_fails_but_raw_output_is_preserved (tests.unit.test_function_granularity.FunctionGranularityTests.test_bare_changed_comparison_count_fails_but_raw_output_is_preserved) ... ok
test_site_function_changes_are_distinct_from_demonstrated_behavior (tests.unit.test_function_granularity.FunctionGranularityTests.test_site_function_changes_are_distinct_from_demonstrated_behavior) ... ok
test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed) ... ok
test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested) ... ok
test_source_extraction_preserves_decorators_and_function_boundary (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_source_extraction_preserves_decorators_and_function_boundary) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_step_requires_strict_simultaneous_change_and_reports_each_state (tests.unit.test_latency_states.LatencyStateTests.test_step_requires_strict_simultaneous_change_and_reports_each_state) ... ok
test_competing_missing_edges_and_cycles_fail (tests.unit.test_lineage.LineageTests.test_competing_missing_edges_and_cycles_fail) ... ok
test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads (tests.unit.test_lineage.LineageTests.test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_multi_fault_order_moves_attribution_without_changing_terminal (tests.unit.test_ordering.OrderingTests.test_multi_fault_order_moves_attribution_without_changing_terminal) ... ok
test_recorded_s2_s4_have_equal_terminals_under_both_orderings (tests.unit.test_ordering.OrderingTests.test_recorded_s2_s4_have_equal_terminals_under_both_orderings) ... ok
test_external_budget_preserves_all_claims_and_contextual_limitations (tests.unit.test_page_budget.PageBudgetTests.test_external_budget_preserves_all_claims_and_contextual_limitations) ... ok
test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun (tests.unit.test_page_budget.PageBudgetTests.test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun) ... ok
test_missing_budget_relaxed_limit_and_table_inventory_fail_closed (tests.unit.test_page_budget.PageBudgetTests.test_missing_budget_relaxed_limit_and_table_inventory_fail_closed) ... ok
test_missing_or_corrupted_content_pin_fails_the_gate (tests.unit.test_page_reports.PageReportTests.test_missing_or_corrupted_content_pin_fails_the_gate) ... ok
test_reports_pin_content_and_flag_density_without_recutting (tests.unit.test_page_reports.PageReportTests.test_reports_pin_content_and_flag_density_without_recutting) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence (tests.unit.test_prose.ProseTests.test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_claim_coverage_fractions_are_derived_from_real_sites (tests.unit.test_site_controls.SiteControlTests.test_claim_coverage_fractions_are_derived_from_real_sites) ... ok
test_each_real_site_has_a_control_and_mutation_sensitivity (tests.unit.test_site_controls.SiteControlTests.test_each_real_site_has_a_control_and_mutation_sensitivity) ... ok
test_instrumentation_covers_pinned_denominator_without_moving_stages (tests.unit.test_site_controls.SiteControlTests.test_instrumentation_covers_pinned_denominator_without_moving_stages) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

----------------------------------------------------------------------
Ran 76 tests in 20.543s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 23,
  "tagged_tests_percent": 100.0,
  "tests_available": 76,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```json
{
  "phase": "phase_R_checks",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
        "wga.docs_gate"
      ],
      "exit": 0
    }
  ],
  "frozen_changes": [],
  "engineering_status": "PASS",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Recorded command: phase_S / novelty

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.probe.novelty --out data/novelty_phase_s.json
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

## Recorded command: phase_S / xseries

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.xseries --out data/xseries_phase_s.json
{
  "X1": {
    "sets": 10000,
    "demotions": 0,
    "scope": "Valid non-denying subset algebra under fixed minima; not evidence/policy novelty."
  },
  "X2": {
    "valid": "ADMIT",
    "junk_ttft_999999": "DEFER"
  },
  "X3": {
    "unit": "synthetic micro-USD expected costs",
    "sensitivity": [
      {
        "admit_expected_micro_usd": 500,
        "decision": "DENY",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": false
      },
      {
        "admit_expected_micro_usd": 1100,
        "decision": "DENY",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": false
      },
      {
        "admit_expected_micro_usd": 50000,
        "decision": "DEFER",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": true
      }
    ]
  },
  "X4": {
    "one_origin_k": 1,
    "distinct_origins_k": 4
  },
  "X5": {
    "wrong_pinned_key_invalid": true
  },
  "X6": {
    "wrong_mint_authority_invalid": true
  },
  "X7": {
    "before": "VERIFIED",
    "after": "STALE",
    "record_unchanged": true
  },
  "X8": {
    "profiles": {
      "voice": "VERIFIED",
      "rag": "VERIFIED",
      "code": "VERIFIED",
      "browser": "VERIFIED",
      "fleet": "VERIFIED",
      "regulated": "VERIFIED"
    },
    "scope": "Six named synthetic fixtures sharing one numeric Cedar predicate, not domain calibration."
  },
  "X9": {
    "status": "NOT_RUN",
    "required_requests": 30000,
    "required_rps": 50,
    "required_seconds": 600,
    "reason": "Separate load/conformance phase; the tournament is not this load experiment."
  }
}
exit: 0
```

## Recorded command: phase_S / provenance_and_frozen

```text
D:\code\wga\.venv\Scripts\python.exe -c "import hashlib
import json
import subprocess
from pathlib import Path
from harness.epoch_o import validate_provenance
from harness.instrumentation_link import validate
from harness.phase_check import frozen_changes
from wga.docs_gate import metric_lineage, page_claim_reports

root = Path.cwd()
def load(name):
    return json.loads((root / name).read_bytes())
provenance = load('data/epoch_o_provenance.json')
repeated = load('data/semantic_repeat_epoch_o.json')
manifest = load('data/frozen_evidence_phase_a.json')
link = load('data/instrumentation_link.json')
errors = validate_provenance(root) + validate(root) + metric_lineage(root) + page_claim_reports(root)
changed = frozen_changes(root)
diff = subprocess.check_output(['git', 'diff', '--stat', provenance['runtime_commit'], '--', *manifest, *provenance['preserved_metrics']], cwd=root).decode()
assert not errors and not changed and not diff, (errors, changed, diff)
assert provenance['reproduced_0_of_360'] and provenance['command_exit'] == 1
assert provenance['runtime_sources_unchanged_through_completion'] and provenance['preserved_metrics_untouched']
assert link['post_hoc'] and link['runtime_commit'] is None and link['comparison_logic_unchanged'] is False
assert repeated['discrimination'] == 'FAIL/TIE' and repeated['latency_verdict'] == 'latency limb unstable'
assert set(repeated['comparisons'].values()) == {'TIE'}
for repetition in repeated['repetitions']:
    for score in repetition['scores'].values():
        assert score['effective_n_semantic'] == 360 and score['submitted_injections'] == 540
        assert score['false_accept_semantic'] == 0 and score['false_accept'] == 0
        assert score['original_verified'] == 540 and score['positive_admits'] == 540
historical = load('data/final_gate_phase_f.json')
assert historical['commands'][-1]['exit'] == 1 and historical['research_gate'] == 'FAIL'
assert historical['X9'] == historical['L3'] == provenance['X9'] == provenance['L3'] == 'NOT_RUN'
checks = load('runs/phase_R_checks/checks.json')
assert checks['engineering_status'] == 'PASS' and all(c['exit'] == 0 for c in checks['commands'])
novelty = load('data/novelty_phase_s.json')
assert novelty['status'] == 'PASS' and novelty['unknown_bits'] == 0 and novelty['targets'] == 19
assert load('data/xseries_phase_s.json')['X9']['status'] == 'NOT_RUN'
raw_log = root / 'runs/phase_O/tournament.txt'
assert 'discrimination: FAIL (all comparisons TIE;' in raw_log.read_text(encoding='utf-8')
result = {'frozen_files_checked': len(manifest), 'frozen_changes': changed,
    'git_diff_stat_frozen_and_preserved_metrics': diff,
    'runtime_commit': provenance['runtime_commit'], 'reproduced_0_of_360': provenance['reproduced_0_of_360'],
    'recorded_tournament_exit': provenance['command_exit'], 'epoch_o_run_count': 1, 'repeat': repeated['repeat'],
    'raw_tournament_output_sha256': hashlib.sha256(raw_log.read_bytes()).hexdigest(),
    'effective_n_semantic': 360, 'earlier_rejections': 180, 'submitted': 540,
    'discrimination': repeated['discrimination'], 'latency_verdict': repeated['latency_verdict'],
    'post_hoc_original': link['post_hoc'], 'original_runtime_commit': link['runtime_commit'],
    'comparison_logic_unchanged': link['comparison_logic_unchanged'],
    'sites_in_changed_functions': len(link['sites_in_changed_functions']),
    'demonstrated_behavior_changes': link['demonstrated_behavior_changes'],
    'X9': provenance['X9'], 'L3': provenance['L3'], 'engineering_checks': checks['commands'],
    'scope': 'One epoch-O run at a recorded clean runtime commit; five repetitions reuse frozen vectors. Original evidence and failed discrimination gate remain intact.'}
path = root / 'data/final_epoch_o_phase_s.json'
if path.exists():
    raise ValueError('final epoch-O proof already recorded')
path.write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8', newline='\n')
print(json.dumps(result, indent=2))
"
{
  "frozen_files_checked": 86,
  "frozen_changes": [],
  "git_diff_stat_frozen_and_preserved_metrics": "",
  "runtime_commit": "b4c1164369074f2a4984a687fa94e938c63cb444",
  "reproduced_0_of_360": true,
  "recorded_tournament_exit": 1,
  "epoch_o_run_count": 1,
  "repeat": 5,
  "raw_tournament_output_sha256": "5aaf056d024821fffb03e9e73139c339d5bc71c38d601ee264d5f937825d9b82",
  "effective_n_semantic": 360,
  "earlier_rejections": 180,
  "submitted": 540,
  "discrimination": "FAIL/TIE",
  "latency_verdict": "latency limb unstable",
  "post_hoc_original": true,
  "original_runtime_commit": null,
  "comparison_logic_unchanged": false,
  "sites_in_changed_functions": 34,
  "demonstrated_behavior_changes": 2,
  "X9": "NOT_RUN",
  "L3": "NOT_RUN",
  "engineering_checks": [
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
        "wga.docs_gate"
      ],
      "exit": 0
    }
  ],
  "scope": "One epoch-O run at a recorded clean runtime commit; five repetitions reuse frozen vectors. Original evidence and failed discrimination gate remain intact."
}
exit: 0
```

## Recorded command: phase_S / docs_gate

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 23,
  "tagged_tests_percent": 100.0,
  "tests_available": 76,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

## Phase S: verified full-chain scope

Ruff, strict mypy over 77 source files, 76 fully tagged unit tests, the four-page render, docs-gate, scoped novelty and X1-X8 completed with recorded exit zero. The epoch-O tournament ran once, with five repetitions, and its raw command output is retained above and in runs/phase_O/tournament.txt. Its observed discrimination exit remains 1. All three reproduced zero false accepts over 360 unique semantic injections, with 180 earlier rejections among 540 submitted. The repeated frozen vectors are not additional independent trials. The read-only proof confirms 86 frozen files and both protected F/C metrics have no changes. FAIL/TIE, latency limb unstable, the original post-hoc flag and X9/L3 NOT_RUN remain intact.

The following pre-launch tool output is copied from the observed call that recorded the runtime commit before invoking the tournament; it is not another execution:

```json
{"status": "RECORDED_BEFORE_LAUNCH", "runtime_commit": "b4c1164369074f2a4984a687fa94e938c63cb444", "parent_of_frozen_commit": "0e627481d8b57772acdea038237039d9ea638a51", "frozen_files_untouched": true}
```

## Recorded command: editorial / context

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.epoch_context
{
  "result_relation": "re-derived under a revised instrument",
  "exit_expected": 1,
  "ancestry": {
    "frozen_publication_is_ancestor": true,
    "merge_base": "209d537e241e335cbd050d83d18e01a063500392",
    "commits_since_frozen_publication": 22,
    "scope": "Git DAG relationship, not an execution timestamp"
  },
  "repetition_pins": {
    "source_path": "data/semantic_repeat_epoch_o.json",
    "source_sha256": "80b65cd13ddbedba3cb1e804d0f57b6375d96ddc059b742c7614b201e64a8965",
    "repetitions": [
      {
        "repetition": 1,
        "full_repetition_sha256": "6ac3beefea5cbe50b972611b448b1dbeff177ce19e979049bc0e6036ec50c609",
        "terminal_outcome_sha256": "22478d44b0d678323285529ff1c57b427284f1c1c2c89d7ebf221c314a886b99",
        "semantic_attribution_outcome_sha256": "9c1106cce00c11dce80a5982f3f90e22d702722fd5dee86b44f7ad76c88f6894",
        "records": 3240
      },
      {
        "repetition": 2,
        "full_repetition_sha256": "fe483aa8ae489564284b4c36ac7101d7fcfadee3cfeb36edebc06397fd1ca2ab",
        "terminal_outcome_sha256": "22478d44b0d678323285529ff1c57b427284f1c1c2c89d7ebf221c314a886b99",
        "semantic_attribution_outcome_sha256": "9c1106cce00c11dce80a5982f3f90e22d702722fd5dee86b44f7ad76c88f6894",
        "records": 3240
      },
      {
        "repetition": 3,
        "full_repetition_sha256": "0cf792058e48b0e81b7996b657a314f6f721045cf802c783726387a958225f37",
        "terminal_outcome_sha256": "22478d44b0d678323285529ff1c57b427284f1c1c2c89d7ebf221c314a886b99",
        "semantic_attribution_outcome_sha256": "9c1106cce00c11dce80a5982f3f90e22d702722fd5dee86b44f7ad76c88f6894",
        "records": 3240
      },
      {
        "repetition": 4,
        "full_repetition_sha256": "b1361ecf72df607ffe4d4e17f3799252bfecffd51c9acd86f35d0efe8fb0a104",
        "terminal_outcome_sha256": "22478d44b0d678323285529ff1c57b427284f1c1c2c89d7ebf221c314a886b99",
        "semantic_attribution_outcome_sha256": "9c1106cce00c11dce80a5982f3f90e22d702722fd5dee86b44f7ad76c88f6894",
        "records": 3240
      },
      {
        "repetition": 5,
        "full_repetition_sha256": "5e8bd432b483d3af0e50e42ee4f28b92f65dc6283921cb991c1f3cefb391c529",
        "terminal_outcome_sha256": "22478d44b0d678323285529ff1c57b427284f1c1c2c89d7ebf221c314a886b99",
        "semantic_attribution_outcome_sha256": "9c1106cce00c11dce80a5982f3f90e22d702722fd5dee86b44f7ad76c88f6894",
        "records": 3240
      }
    ],
    "terminal_outcomes_agree": true,
    "semantic_attribution_outcomes_agree": true,
    "frozen_terminal_outcome_sha256": "22478d44b0d678323285529ff1c57b427284f1c1c2c89d7ebf221c314a886b99",
    "origin_f_terminal_outcome_sha256": "22478d44b0d678323285529ff1c57b427284f1c1c2c89d7ebf221c314a886b99",
    "terminal_matches_frozen_and_f": true,
    "independent_trials": false,
    "effective_n_semantic": 360,
    "normalization": "Sorted unique contestant/category/seed/index/kind identities. Full hashes include timing/PID/order; outcome hashes exclude those volatile fields. Semantic hashes also pin stage, field, packet, snapshot and shape results."
  },
  "execution_timestamps_status": "UNRECORDED",
  "python_runtime_version_status": "UNRECORDED",
  "opa_runtime_version_status": "INFERRED_FROM_HASH_ENFORCED_BINARY",
  "tournament_rerun": false
}
exit: 0
```

## Recorded command: editorial / render

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "writeup_source_sha256": "46df5bbcbf41cdf1b0ab27dd1c554ede11937ce4ae8ee44c068fad4c48f37346",
  "page_budget": {
    "limit": 4,
    "external": true,
    "authority": "User acceptance requirement: WRITEUP <= four pages; retained in the M3 revision"
  },
  "page_claim_density": [
    {
      "page": 1,
      "title": "1. The acceptance inversion",
      "claim_ids": [
        "F01",
        "F03",
        "C10",
        "C01"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 193
    },
    {
      "page": 2,
      "title": "2. Records and appraisal",
      "claim_ids": [
        "C03",
        "C04",
        "C19",
        "C22"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 190
    },
    {
      "page": 3,
      "title": "3. Repair and comparison",
      "claim_ids": [
        "C20",
        "C21",
        "C14",
        "C02",
        "C05",
        "C06"
      ],
      "claim_count": 6,
      "table_only_claims": [
        "C21"
      ],
      "source_word_count": 315
    },
    {
      "page": 4,
      "title": "4. Bounded results and falsifiers",
      "claim_ids": [
        "C11",
        "C12",
        "C09",
        "C07",
        "C17"
      ],
      "claim_count": 5,
      "table_only_claims": [
        "C11"
      ],
      "source_word_count": 368
    }
  ],
  "pdf_sha256": "c3fdbe076c110dd5e92296278339359d56b506472fcca30220176fb4cdcf47e6",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-10d73339-2f41-4b29-bf93-e1cb5ab90052",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "content_sha256": "63473fd8d61f8ee7274feb5f272eb3ccb1262a3a4038ada1b88c3ed7320e2d58",
  "byte_determinism": false,
  "content_contract": "stable content, unstable bytes, source hash pinned",
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

## Recorded command: editorial / page_reports

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.page_reports
{
  "writeup_source_sha256": "46df5bbcbf41cdf1b0ab27dd1c554ede11937ce4ae8ee44c068fad4c48f37346",
  "current_content_sha256": "63473fd8d61f8ee7274feb5f272eb3ccb1262a3a4038ada1b88c3ed7320e2d58",
  "historical_density_notes": [
    {
      "epoch": "M",
      "page": 4,
      "source_word_count": 392,
      "risk": "readability density exceeds 350 source words; table markup is included; content was not re-cut"
    },
    {
      "epoch": "O",
      "page": 4,
      "source_word_count": 406,
      "risk": "readability density exceeds 350 source words; table markup is included; content was not re-cut"
    }
  ],
  "current_density_flags": [
    {
      "page": 4,
      "source_word_count": 368,
      "risk": "readability density exceeds 350 source words; table markup is included; content was not re-cut"
    }
  ],
  "per_page": [
    {
      "page": 1,
      "title": "1. The acceptance inversion",
      "claim_ids": [
        "F01",
        "F03",
        "C10",
        "C01"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 193
    },
    {
      "page": 2,
      "title": "2. Records and appraisal",
      "claim_ids": [
        "C03",
        "C04",
        "C19",
        "C22"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 190
    },
    {
      "page": 3,
      "title": "3. Repair and comparison",
      "claim_ids": [
        "C20",
        "C21",
        "C14",
        "C02",
        "C05",
        "C06"
      ],
      "claim_count": 6,
      "table_only_claims": [
        "C21"
      ],
      "source_word_count": 315
    },
    {
      "page": 4,
      "title": "4. Bounded results and falsifiers",
      "claim_ids": [
        "C11",
        "C12",
        "C09",
        "C07",
        "C17"
      ],
      "claim_count": 5,
      "table_only_claims": [
        "C11"
      ],
      "source_word_count": 368
    }
  ],
  "claims_changed_or_lost": [
    {
      "claim_id": "C03",
      "status": "AUTHORIZED_REVISION",
      "reason": "Move the single-control/schema scope sentence to record-level explanation on page 2."
    },
    {
      "claim_id": "C04",
      "status": "AUTHORIZED_REVISION",
      "reason": "Move record-level attribution explanation beside freshness on page 2."
    },
    {
      "claim_id": "C12",
      "status": "AUTHORIZED_REVISION",
      "reason": "Replace same-instrument reproduction language with two recorded epochs and revised-instrument re-derivation; retain a prose control-coverage fallback."
    },
    {
      "claim_id": "C17",
      "status": "AUTHORIZED_REVISION",
      "reason": "Remove repeated endpoint/bound wording while retaining all measured interval endpoints and equivalence limitations."
    }
  ],
  "actual_page_count": 4,
  "content_re_cut": true
}
exit: 0
```

## Phase checks: editorial_checks

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 79 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "writeup_source_sha256": "46df5bbcbf41cdf1b0ab27dd1c554ede11937ce4ae8ee44c068fad4c48f37346",
  "page_budget": {
    "limit": 4,
    "external": true,
    "authority": "User acceptance requirement: WRITEUP <= four pages; retained in the M3 revision"
  },
  "page_claim_density": [
    {
      "page": 1,
      "title": "1. The acceptance inversion",
      "claim_ids": [
        "F01",
        "F03",
        "C10",
        "C01"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 193
    },
    {
      "page": 2,
      "title": "2. Records and appraisal",
      "claim_ids": [
        "C03",
        "C04",
        "C19",
        "C22"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 190
    },
    {
      "page": 3,
      "title": "3. Repair and comparison",
      "claim_ids": [
        "C20",
        "C21",
        "C14",
        "C02",
        "C05",
        "C06"
      ],
      "claim_count": 6,
      "table_only_claims": [
        "C21"
      ],
      "source_word_count": 315
    },
    {
      "page": 4,
      "title": "4. Bounded results and falsifiers",
      "claim_ids": [
        "C11",
        "C12",
        "C09",
        "C07",
        "C17"
      ],
      "claim_count": 5,
      "table_only_claims": [
        "C11"
      ],
      "source_word_count": 368
    }
  ],
  "pdf_sha256": "bf5a9ddb392f10ed638997e9c5b5c92e4e07ac041f5470e5040c62ddc70f15dd",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-0a3271b0-71d1-45e6-98d6-b49d4de017c2",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "content_sha256": "63473fd8d61f8ee7274feb5f272eb3ccb1262a3a4038ada1b88c3ed7320e2d58",
  "byte_determinism": false,
  "content_contract": "stable content, unstable bytes, source hash pinned",
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_b2_obligation_types_and_totals_are_explicit_without_score_changes (tests.unit.test_control_summary.ControlSummaryTests.test_b2_obligation_types_and_totals_are_explicit_without_score_changes) ... ok
test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved (tests.unit.test_control_summary.ControlSummaryTests.test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved) ... ok
test_distinct_sites_and_applications_have_separate_denominators (tests.unit.test_control_summary.ControlSummaryTests.test_distinct_sites_and_applications_have_separate_denominators) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_editorial_budget_is_word_neutral_and_rejects_relaxed_caps (tests.unit.test_editorial.EditorialTests.test_editorial_budget_is_word_neutral_and_rejects_relaxed_caps) ... ok
test_every_repetition_pins_outcomes_without_counting_new_trials (tests.unit.test_editorial.EditorialTests.test_every_repetition_pins_outcomes_without_counting_new_trials) ... ok
test_expected_exit_inventory_scope_and_source_pins_are_explicit (tests.unit.test_editorial.EditorialTests.test_expected_exit_inventory_scope_and_source_pins_are_explicit) ... ok
test_origin_epoch_is_retained_and_missing_reciprocal_edge_fails (tests.unit.test_editorial.EditorialTests.test_origin_epoch_is_retained_and_missing_reciprocal_edge_fails) ... ok
test_pins_ignore_timing_but_detect_terminal_and_attribution_mutations (tests.unit.test_editorial.EditorialTests.test_pins_ignore_timing_but_detect_terminal_and_attribution_mutations) ... ok
test_portable_metric_ids_preserve_every_numerical_payload (tests.unit.test_editorial.EditorialTests.test_portable_metric_ids_preserve_every_numerical_payload) ... ok
test_render_retains_c12_prose_fallback_and_both_tables (tests.unit.test_editorial.EditorialTests.test_render_retains_c12_prose_fallback_and_both_tables) ... ok
test_lineage_overlay_is_reciprocal_and_hash_pinned (tests.unit.test_epoch_o.EpochOTests.test_lineage_overlay_is_reciprocal_and_hash_pinned) ... ok
test_metrics_are_projected_from_new_raw_outputs (tests.unit.test_epoch_o.EpochOTests.test_metrics_are_projected_from_new_raw_outputs) ... ok
test_recorded_runtime_reproduces_zero_without_inflating_denominator (tests.unit.test_epoch_o.EpochOTests.test_recorded_runtime_reproduces_zero_without_inflating_denominator) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_bare_changed_comparison_count_fails_but_raw_output_is_preserved (tests.unit.test_function_granularity.FunctionGranularityTests.test_bare_changed_comparison_count_fails_but_raw_output_is_preserved) ... ok
test_site_function_changes_are_distinct_from_demonstrated_behavior (tests.unit.test_function_granularity.FunctionGranularityTests.test_site_function_changes_are_distinct_from_demonstrated_behavior) ... ok
test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed) ... ok
test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested) ... ok
test_source_extraction_preserves_decorators_and_function_boundary (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_source_extraction_preserves_decorators_and_function_boundary) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_step_requires_strict_simultaneous_change_and_reports_each_state (tests.unit.test_latency_states.LatencyStateTests.test_step_requires_strict_simultaneous_change_and_reports_each_state) ... ok
test_competing_missing_edges_and_cycles_fail (tests.unit.test_lineage.LineageTests.test_competing_missing_edges_and_cycles_fail) ... ok
test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads (tests.unit.test_lineage.LineageTests.test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_multi_fault_order_moves_attribution_without_changing_terminal (tests.unit.test_ordering.OrderingTests.test_multi_fault_order_moves_attribution_without_changing_terminal) ... ok
test_recorded_s2_s4_have_equal_terminals_under_both_orderings (tests.unit.test_ordering.OrderingTests.test_recorded_s2_s4_have_equal_terminals_under_both_orderings) ... ok
test_external_budget_preserves_all_claims_and_contextual_limitations (tests.unit.test_page_budget.PageBudgetTests.test_external_budget_preserves_all_claims_and_contextual_limitations) ... ok
test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun (tests.unit.test_page_budget.PageBudgetTests.test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun) ... ok
test_missing_budget_relaxed_limit_and_table_inventory_fail_closed (tests.unit.test_page_budget.PageBudgetTests.test_missing_budget_relaxed_limit_and_table_inventory_fail_closed) ... ok
test_missing_or_corrupted_content_pin_fails_the_gate (tests.unit.test_page_reports.PageReportTests.test_missing_or_corrupted_content_pin_fails_the_gate) ... ok
test_reports_pin_content_and_flag_density_without_recutting (tests.unit.test_page_reports.PageReportTests.test_reports_pin_content_and_flag_density_without_recutting) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence (tests.unit.test_prose.ProseTests.test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_claim_coverage_fractions_are_derived_from_real_sites (tests.unit.test_site_controls.SiteControlTests.test_claim_coverage_fractions_are_derived_from_real_sites) ... ok
test_each_real_site_has_a_control_and_mutation_sensitivity (tests.unit.test_site_controls.SiteControlTests.test_each_real_site_has_a_control_and_mutation_sensitivity) ... ok
test_instrumentation_covers_pinned_denominator_without_moving_stages (tests.unit.test_site_controls.SiteControlTests.test_instrumentation_covers_pinned_denominator_without_moving_stages) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

----------------------------------------------------------------------
Ran 83 tests in 43.678s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 23,
  "tagged_tests_percent": 100.0,
  "tests_available": 83,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```json
{
  "phase": "editorial_checks",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
        "wga.docs_gate"
      ],
      "exit": 0
    }
  ],
  "frozen_changes": [],
  "engineering_status": "PASS",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Recorded command: editorial / novelty

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.probe.novelty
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

## Recorded command: editorial / xseries

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.xseries --out data/xseries_editorial.json
{
  "X1": {
    "sets": 10000,
    "demotions": 0,
    "scope": "Valid non-denying subset algebra under fixed minima; not evidence/policy novelty."
  },
  "X2": {
    "valid": "ADMIT",
    "junk_ttft_999999": "DEFER"
  },
  "X3": {
    "unit": "synthetic micro-USD expected costs",
    "sensitivity": [
      {
        "admit_expected_micro_usd": 500,
        "decision": "DENY",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": false
      },
      {
        "admit_expected_micro_usd": 1100,
        "decision": "DENY",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": false
      },
      {
        "admit_expected_micro_usd": 50000,
        "decision": "DEFER",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": true
      }
    ]
  },
  "X4": {
    "one_origin_k": 1,
    "distinct_origins_k": 4
  },
  "X5": {
    "wrong_pinned_key_invalid": true
  },
  "X6": {
    "wrong_mint_authority_invalid": true
  },
  "X7": {
    "before": "VERIFIED",
    "after": "STALE",
    "record_unchanged": true
  },
  "X8": {
    "profiles": {
      "voice": "VERIFIED",
      "rag": "VERIFIED",
      "code": "VERIFIED",
      "browser": "VERIFIED",
      "fleet": "VERIFIED",
      "regulated": "VERIFIED"
    },
    "scope": "Six named synthetic fixtures sharing one numeric Cedar predicate, not domain calibration."
  },
  "X9": {
    "status": "NOT_RUN",
    "required_requests": 30000,
    "required_rps": 50,
    "required_seconds": 600,
    "reason": "Separate load/conformance phase; the tournament is not this load experiment."
  }
}
exit: 0
```

## Phase checks: editorial_final_checks

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 79 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "writeup_source_sha256": "46df5bbcbf41cdf1b0ab27dd1c554ede11937ce4ae8ee44c068fad4c48f37346",
  "page_budget": {
    "limit": 4,
    "external": true,
    "authority": "User acceptance requirement: WRITEUP <= four pages; retained in the M3 revision"
  },
  "page_claim_density": [
    {
      "page": 1,
      "title": "1. The acceptance inversion",
      "claim_ids": [
        "F01",
        "F03",
        "C10",
        "C01"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 193
    },
    {
      "page": 2,
      "title": "2. Records and appraisal",
      "claim_ids": [
        "C03",
        "C04",
        "C19",
        "C22"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 190
    },
    {
      "page": 3,
      "title": "3. Repair and comparison",
      "claim_ids": [
        "C20",
        "C21",
        "C14",
        "C02",
        "C05",
        "C06"
      ],
      "claim_count": 6,
      "table_only_claims": [
        "C21"
      ],
      "source_word_count": 315
    },
    {
      "page": 4,
      "title": "4. Bounded results and falsifiers",
      "claim_ids": [
        "C11",
        "C12",
        "C09",
        "C07",
        "C17"
      ],
      "claim_count": 5,
      "table_only_claims": [
        "C11"
      ],
      "source_word_count": 368
    }
  ],
  "pdf_sha256": "174f0c407c6ce6d0c1ee93239aee79485c96e766c88ad4b849e3d28fa1827cf9",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-cc6195e2-bb9e-4595-b4a5-038a28cbb67e",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "content_sha256": "63473fd8d61f8ee7274feb5f272eb3ccb1262a3a4038ada1b88c3ed7320e2d58",
  "byte_determinism": false,
  "content_contract": "stable content, unstable bytes, source hash pinned",
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_b2_obligation_types_and_totals_are_explicit_without_score_changes (tests.unit.test_control_summary.ControlSummaryTests.test_b2_obligation_types_and_totals_are_explicit_without_score_changes) ... ok
test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved (tests.unit.test_control_summary.ControlSummaryTests.test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved) ... ok
test_distinct_sites_and_applications_have_separate_denominators (tests.unit.test_control_summary.ControlSummaryTests.test_distinct_sites_and_applications_have_separate_denominators) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_editorial_budget_is_word_neutral_and_rejects_relaxed_caps (tests.unit.test_editorial.EditorialTests.test_editorial_budget_is_word_neutral_and_rejects_relaxed_caps) ... ok
test_every_repetition_pins_outcomes_without_counting_new_trials (tests.unit.test_editorial.EditorialTests.test_every_repetition_pins_outcomes_without_counting_new_trials) ... ok
test_expected_exit_inventory_scope_and_source_pins_are_explicit (tests.unit.test_editorial.EditorialTests.test_expected_exit_inventory_scope_and_source_pins_are_explicit) ... ok
test_origin_epoch_is_retained_and_missing_reciprocal_edge_fails (tests.unit.test_editorial.EditorialTests.test_origin_epoch_is_retained_and_missing_reciprocal_edge_fails) ... ok
test_pins_ignore_timing_but_detect_terminal_and_attribution_mutations (tests.unit.test_editorial.EditorialTests.test_pins_ignore_timing_but_detect_terminal_and_attribution_mutations) ... ok
test_portable_metric_ids_preserve_every_numerical_payload (tests.unit.test_editorial.EditorialTests.test_portable_metric_ids_preserve_every_numerical_payload) ... ok
test_render_retains_c12_prose_fallback_and_both_tables (tests.unit.test_editorial.EditorialTests.test_render_retains_c12_prose_fallback_and_both_tables) ... ok
test_lineage_overlay_is_reciprocal_and_hash_pinned (tests.unit.test_epoch_o.EpochOTests.test_lineage_overlay_is_reciprocal_and_hash_pinned) ... ok
test_metrics_are_projected_from_new_raw_outputs (tests.unit.test_epoch_o.EpochOTests.test_metrics_are_projected_from_new_raw_outputs) ... ok
test_recorded_runtime_reproduces_zero_without_inflating_denominator (tests.unit.test_epoch_o.EpochOTests.test_recorded_runtime_reproduces_zero_without_inflating_denominator) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_bare_changed_comparison_count_fails_but_raw_output_is_preserved (tests.unit.test_function_granularity.FunctionGranularityTests.test_bare_changed_comparison_count_fails_but_raw_output_is_preserved) ... ok
test_site_function_changes_are_distinct_from_demonstrated_behavior (tests.unit.test_function_granularity.FunctionGranularityTests.test_site_function_changes_are_distinct_from_demonstrated_behavior) ... ok
test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed) ... ok
test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested) ... ok
test_source_extraction_preserves_decorators_and_function_boundary (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_source_extraction_preserves_decorators_and_function_boundary) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_step_requires_strict_simultaneous_change_and_reports_each_state (tests.unit.test_latency_states.LatencyStateTests.test_step_requires_strict_simultaneous_change_and_reports_each_state) ... ok
test_competing_missing_edges_and_cycles_fail (tests.unit.test_lineage.LineageTests.test_competing_missing_edges_and_cycles_fail) ... ok
test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads (tests.unit.test_lineage.LineageTests.test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_multi_fault_order_moves_attribution_without_changing_terminal (tests.unit.test_ordering.OrderingTests.test_multi_fault_order_moves_attribution_without_changing_terminal) ... ok
test_recorded_s2_s4_have_equal_terminals_under_both_orderings (tests.unit.test_ordering.OrderingTests.test_recorded_s2_s4_have_equal_terminals_under_both_orderings) ... ok
test_external_budget_preserves_all_claims_and_contextual_limitations (tests.unit.test_page_budget.PageBudgetTests.test_external_budget_preserves_all_claims_and_contextual_limitations) ... ok
test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun (tests.unit.test_page_budget.PageBudgetTests.test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun) ... ok
test_missing_budget_relaxed_limit_and_table_inventory_fail_closed (tests.unit.test_page_budget.PageBudgetTests.test_missing_budget_relaxed_limit_and_table_inventory_fail_closed) ... ok
test_missing_or_corrupted_content_pin_fails_the_gate (tests.unit.test_page_reports.PageReportTests.test_missing_or_corrupted_content_pin_fails_the_gate) ... ok
test_reports_pin_content_and_flag_density_without_recutting (tests.unit.test_page_reports.PageReportTests.test_reports_pin_content_and_flag_density_without_recutting) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence (tests.unit.test_prose.ProseTests.test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_claim_coverage_fractions_are_derived_from_real_sites (tests.unit.test_site_controls.SiteControlTests.test_claim_coverage_fractions_are_derived_from_real_sites) ... ok
test_each_real_site_has_a_control_and_mutation_sensitivity (tests.unit.test_site_controls.SiteControlTests.test_each_real_site_has_a_control_and_mutation_sensitivity) ... ok
test_instrumentation_covers_pinned_denominator_without_moving_stages (tests.unit.test_site_controls.SiteControlTests.test_instrumentation_covers_pinned_denominator_without_moving_stages) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

----------------------------------------------------------------------
Ran 83 tests in 36.574s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 23,
  "tagged_tests_percent": 100.0,
  "tests_available": 83,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```json
{
  "phase": "editorial_final_checks",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
        "wga.docs_gate"
      ],
      "exit": 0
    }
  ],
  "frozen_changes": [],
  "engineering_status": "PASS",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Recorded command: editorial / invariants

```text
D:\code\wga\.venv\Scripts\python.exe scratch/editorial_verify.py
{
  "frozen_files_checked": 86,
  "frozen_changes": [],
  "git_diff_stat_frozen_files": "",
  "frozen_manifest_sha256": "56079d95bd724c0f18a7bff5b330efc4c59fc24dc5b8be8a43182a30259c58ca",
  "scores": {
    "B0 wga": {
      "effective_n_semantic": 360,
      "false_accept_semantic": 0,
      "false_accept_submitted": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 90,
        "semantic_rederivation": 360,
        "shared_closure_binding": 90
      },
      "original_verified": 540,
      "originals": 540,
      "submitted_injections": 540
    },
    "B1 opa_bound_log": {
      "effective_n_semantic": 360,
      "false_accept_semantic": 0,
      "false_accept_submitted": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 90,
        "semantic_rederivation": 360,
        "shared_closure_binding": 90
      },
      "original_verified": 540,
      "originals": 540,
      "submitted_injections": 540
    },
    "B2 aat_shape": {
      "effective_n_semantic": 360,
      "false_accept_semantic": 0,
      "false_accept_submitted": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 90,
        "semantic_rederivation": 360,
        "shared_closure_binding": 90
      },
      "original_verified": 540,
      "originals": 540,
      "submitted_injections": 540
    }
  },
  "effective_n_semantic": 360,
  "earlier_rejections": 180,
  "discrimination": "FAIL/TIE",
  "recorded_tournament_exit": 1,
  "tournament_rerun": false,
  "latency_verdict": "latency limb unstable",
  "research_gate": "FAIL",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN",
  "comparison_logic_unchanged": false,
  "validation": "post-hoc",
  "page_count": 4,
  "scope": "Editorial verification only. The expected exit is read from recorded epoch O; no tournament was launched. Report/metric metadata changed, numerical results and raw evidence did not.",
  "preserved_metric_hashes": {
    "data/semantic_metrics_phase_f.json": "8180271e0db76d04670667c8d1b15191e340315fbe77c2d178d06f94d5d085b0",
    "data/semantic_metrics_v2.json": "16932a2d7e6d27dd707c5053ede913082535db1f6df0e1101a654cfc38f28657"
  },
  "git_diff_stat_recorded_o_and_cf": "",
  "page_report": {
    "actual_page_count": 4,
    "writeup_source_sha256": "46df5bbcbf41cdf1b0ab27dd1c554ede11937ce4ae8ee44c068fad4c48f37346",
    "content_sha256": "63473fd8d61f8ee7274feb5f272eb3ccb1262a3a4038ada1b88c3ed7320e2d58",
    "per_page": [
      {
        "page": 1,
        "title": "1. The acceptance inversion",
        "claim_ids": [
          "F01",
          "F03",
          "C10",
          "C01"
        ],
        "claim_count": 4,
        "table_only_claims": [],
        "source_word_count": 193
      },
      {
        "page": 2,
        "title": "2. Records and appraisal",
        "claim_ids": [
          "C03",
          "C04",
          "C19",
          "C22"
        ],
        "claim_count": 4,
        "table_only_claims": [],
        "source_word_count": 190
      },
      {
        "page": 3,
        "title": "3. Repair and comparison",
        "claim_ids": [
          "C20",
          "C21",
          "C14",
          "C02",
          "C05",
          "C06"
        ],
        "claim_count": 6,
        "table_only_claims": [
          "C21"
        ],
        "source_word_count": 315
      },
      {
        "page": 4,
        "title": "4. Bounded results and falsifiers",
        "claim_ids": [
          "C11",
          "C12",
          "C09",
          "C07",
          "C17"
        ],
        "claim_count": 5,
        "table_only_claims": [
          "C11"
        ],
        "source_word_count": 368
      }
    ],
    "claims_changed_or_lost": [
      {
        "claim_id": "C03",
        "status": "AUTHORIZED_REVISION",
        "reason": "Move the single-control/schema scope sentence to record-level explanation on page 2."
      },
      {
        "claim_id": "C04",
        "status": "AUTHORIZED_REVISION",
        "reason": "Move record-level attribution explanation beside freshness on page 2."
      },
      {
        "claim_id": "C12",
        "status": "AUTHORIZED_REVISION",
        "reason": "Replace same-instrument reproduction language with two recorded epochs and revised-instrument re-derivation; retain a prose control-coverage fallback."
      },
      {
        "claim_id": "C17",
        "status": "AUTHORIZED_REVISION",
        "reason": "Remove repeated endpoint/bound wording while retaining all measured interval endpoints and equivalence limitations."
      }
    ],
    "unauthorized_or_lost_claims": []
  },
  "C12_words": 118,
  "total_source_words": 1066,
  "source_word_deltas": {
    "page2": {
      "before": 162,
      "after": 190
    },
    "page4": {
      "before": 406,
      "after": 368
    },
    "total": {
      "before": 1076,
      "after": 1066
    }
  },
  "content_matches_archived_editorial_pdf": true,
  "epoch_o": {
    "runtime_commit": "b4c1164369074f2a4984a687fa94e938c63cb444",
    "result_relation": "re-derived under a revised instrument",
    "rederived_0_of_360": true,
    "comparison_logic_unchanged": false,
    "post_hoc_original": true,
    "independent_trials": false,
    "command_exit": 1,
    "exit_expected": 1,
    "started_at": null,
    "ended_at": null
  },
  "checks": {
    "phase": "editorial_final_checks",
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
          "--strict",
          "src",
          "tests",
          "harness",
          "check_project.py"
        ],
        "exit": 0
      },
      {
        "command": [
          "D:\\code\\wga\\.venv\\Scripts\\python.exe",
          "-m",
          "wga.writeup"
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
          "wga.docs_gate"
        ],
        "exit": 0
      }
    ],
    "frozen_changes": [],
    "engineering_status": "PASS",
    "discrimination": "FAIL/TIE (unchanged)",
    "X9": "NOT_RUN",
    "L3": "NOT_RUN"
  },
  "research_status": "FAIL/TIE"
}
exit: 0
```

## Recorded command: editorial / docs_gate_final

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 23,
  "tagged_tests_percent": 100.0,
  "tests_available": 83,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

## Recorded command: closure / source_paths

```text
D:\code\wga\.venv\Scripts\python.exe scratch/closure_sources.py
Traceback (most recent call last):
  File "D:\code\wga\scratch\closure_sources.py", line 3, in <module>
    from harness.epoch_context import evidence_sources, repetition_pins, save
ModuleNotFoundError: No module named 'harness'
exit: 1
```

## Recorded command: closure / source_paths_corrected

```text
D:\code\wga\.venv\Scripts\python.exe scratch/closure_sources.py
{
  "frozen_vector_source": {
    "path": "data/semantic_tournament.json",
    "sha256": "4f04eb45451e32a2d3e660ab1c26b28422bae42c717f37f36366bfaa4089b74a"
  },
  "attribution_source": {
    "path": "data/attribution_epoch_o.json",
    "sha256": "a4ebcb81b02e5da7f938471fc07a525cc417fa9544842629f93090fc9dcf50e9"
  },
  "frozen_manifest": {
    "path": "data/frozen_evidence_phase_a.json",
    "sha256": "56079d95bd724c0f18a7bff5b330efc4c59fc24dc5b8be8a43182a30259c58ca"
  }
}
3240 rows per repetition = 540 paired vectors x 3 contestants x 2 kinds (original and injection); these rows do not increase the 360 unique semantic-injection denominator.
exit: 0
```

## Recorded command: closure / render

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "writeup_source_sha256": "a6d131e86e3e25f321c565ed16693b24f55620ef25babafb19311e0ea970300f",
  "page_budget": {
    "limit": 4,
    "external": true,
    "authority": "User acceptance requirement: WRITEUP <= four pages; retained in the M3 revision"
  },
  "page_claim_density": [
    {
      "page": 1,
      "title": "1. The acceptance inversion",
      "claim_ids": [
        "F01",
        "F03",
        "C10",
        "C01"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 193
    },
    {
      "page": 2,
      "title": "2. Records and appraisal",
      "claim_ids": [
        "C03",
        "C04",
        "C19",
        "C22"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 190
    },
    {
      "page": 3,
      "title": "3. Repair and comparison",
      "claim_ids": [
        "C20",
        "C21",
        "C14",
        "C02",
        "C05",
        "C06"
      ],
      "claim_count": 6,
      "table_only_claims": [
        "C21"
      ],
      "source_word_count": 315
    },
    {
      "page": 4,
      "title": "4. Bounded results and falsifiers",
      "claim_ids": [
        "C11",
        "C12",
        "C09",
        "C07",
        "C17"
      ],
      "claim_count": 5,
      "table_only_claims": [
        "C11"
      ],
      "source_word_count": 350
    }
  ],
  "pdf_sha256": "b80a8a65823d310d37add269dd538cf1f0b2692645f15ea43c01cbd5138bd0a3",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-b038599f-17b1-48b2-84e4-5ca03a24d177",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "content_sha256": "33449a0688535a2616c78c3887311fa043f5c3261183ec43aaf1ad550a5dd0da",
  "byte_determinism": false,
  "content_contract": "stable content, unstable bytes, source hash pinned",
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

## Recorded command: closure / page_report

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.page_reports
{
  "actual_page_count": 4,
  "page_budget": {
    "limit": 4,
    "external": true,
    "authority": "User acceptance requirement: WRITEUP <= four pages; retained in the M3 revision"
  },
  "writeup_source_sha256": "a6d131e86e3e25f321c565ed16693b24f55620ef25babafb19311e0ea970300f",
  "pdf_sha256": "b80a8a65823d310d37add269dd538cf1f0b2692645f15ea43c01cbd5138bd0a3",
  "content_sha256": "33449a0688535a2616c78c3887311fa043f5c3261183ec43aaf1ad550a5dd0da",
  "per_page": [
    {
      "page": 1,
      "title": "1. The acceptance inversion",
      "claim_ids": [
        "F01",
        "F03",
        "C10",
        "C01"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 193
    },
    {
      "page": 2,
      "title": "2. Records and appraisal",
      "claim_ids": [
        "C03",
        "C04",
        "C19",
        "C22"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 190
    },
    {
      "page": 3,
      "title": "3. Repair and comparison",
      "claim_ids": [
        "C20",
        "C21",
        "C14",
        "C02",
        "C05",
        "C06"
      ],
      "claim_count": 6,
      "table_only_claims": [
        "C21"
      ],
      "source_word_count": 315
    },
    {
      "page": 4,
      "title": "4. Bounded results and falsifiers",
      "claim_ids": [
        "C11",
        "C12",
        "C09",
        "C07",
        "C17"
      ],
      "claim_count": 5,
      "table_only_claims": [
        "C11"
      ],
      "source_word_count": 350
    }
  ],
  "writeup_claims": 19,
  "table_only_claims": {
    "C11": [
      "C10",
      "C12"
    ],
    "C21": [
      "C20"
    ]
  },
  "claim_bodies_preserved": 14,
  "claim_bodies_exactly_preserved": 13,
  "presentation_only_revisions": [
    "C21"
  ],
  "preservation_scope": "Preserved means exact bodies plus proven presentation-only rounding; exact-body count is separate.",
  "claims_changed_or_lost": [
    {
      "claim_id": "C03",
      "status": "AUTHORIZED_REVISION",
      "reason": "Move the single-control/schema scope sentence to record-level explanation on page 2."
    },
    {
      "claim_id": "C04",
      "status": "AUTHORIZED_REVISION",
      "reason": "Move record-level attribution explanation beside freshness on page 2."
    },
    {
      "claim_id": "C21",
      "status": "AUTHORIZED_PRESENTATION_REVISION",
      "reason": "Presentation-only three-decimal formatting; exact medians and ratios remain in pinned F JSON."
    },
    {
      "claim_id": "C12",
      "status": "AUTHORIZED_REVISION",
      "reason": "Align unrecorded runtime vocabulary and merge bounded ordering invariance; retain both epochs, controls, expected FAIL and unchanged N."
    },
    {
      "claim_id": "C09",
      "status": "AUTHORIZED_REVISION",
      "reason": "Compress all X1-X8 results while retaining X9 NOT_RUN and no domain-calibration caveat."
    },
    {
      "claim_id": "C17",
      "status": "AUTHORIZED_REVISION",
      "reason": "Round displayed intervals to three decimals and remove redundant bound value; raw C/F values and non-equivalence scope remain."
    }
  ],
  "unauthorized_or_lost_claims": [],
  "authorized_revisions": [
    "C03",
    "C04",
    "C09",
    "C12",
    "C17",
    "C21"
  ],
  "claim_bodies_accounted_for": 19,
  "claims_sacrificed_in_phase_m": [],
  "secondary_claims_already_in_readme": [
    "C15",
    "C18"
  ],
  "scope": "Source-assigned claims per forced section page; actual four-page PDF checked by renderer. All pre-M claim bodies are accounted for through unchanged bodies or explicit reasoned authorized revisions. Original provenance limitation remains in INSTRUMENTATION_LINK.md; table limitations remain in contextual prose claims.",
  "state": "CURRENT",
  "pdf_path": "data/page_claim_closure/WRITEUP.pdf",
  "source_path": "data/page_claim_closure/WRITEUP.md",
  "density_threshold_source_words": 350,
  "density_flags": [],
  "historical_density_notes": [
    {
      "epoch": "M",
      "page": 4,
      "source_word_count": 392,
      "risk": "readability density exceeds 350 source words; table markup is included"
    },
    {
      "epoch": "O",
      "page": 4,
      "source_word_count": 406,
      "risk": "readability density exceeds 350 source words; table markup is included"
    },
    {
      "epoch": "editorial",
      "page": 4,
      "source_word_count": 368,
      "risk": "readability density exceeds 350 source words; table markup is included"
    }
  ],
  "supersedes": "data/page_claim_report_editorial.json"
}
exit: 0
```

## Phase checks: closure_checks

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 80 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "writeup_source_sha256": "a6d131e86e3e25f321c565ed16693b24f55620ef25babafb19311e0ea970300f",
  "page_budget": {
    "limit": 4,
    "external": true,
    "authority": "User acceptance requirement: WRITEUP <= four pages; retained in the M3 revision"
  },
  "page_claim_density": [
    {
      "page": 1,
      "title": "1. The acceptance inversion",
      "claim_ids": [
        "F01",
        "F03",
        "C10",
        "C01"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 193
    },
    {
      "page": 2,
      "title": "2. Records and appraisal",
      "claim_ids": [
        "C03",
        "C04",
        "C19",
        "C22"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 190
    },
    {
      "page": 3,
      "title": "3. Repair and comparison",
      "claim_ids": [
        "C20",
        "C21",
        "C14",
        "C02",
        "C05",
        "C06"
      ],
      "claim_count": 6,
      "table_only_claims": [
        "C21"
      ],
      "source_word_count": 315
    },
    {
      "page": 4,
      "title": "4. Bounded results and falsifiers",
      "claim_ids": [
        "C11",
        "C12",
        "C09",
        "C07",
        "C17"
      ],
      "claim_count": 5,
      "table_only_claims": [
        "C11"
      ],
      "source_word_count": 350
    }
  ],
  "pdf_sha256": "405f10b25ef33a12f0cdbff0b09f057e84a13c57c1e4adef735bc31285aea468",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-5ccdf182-d2b4-4439-b2dd-db1623fe640c",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "content_sha256": "33449a0688535a2616c78c3887311fa043f5c3261183ec43aaf1ad550a5dd0da",
  "byte_determinism": false,
  "content_contract": "stable content, unstable bytes, source hash pinned",
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... FAIL
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_display_rounding_retains_pinned_measurements_and_both_crossings (tests.unit.test_closure.ClosureTests.test_display_rounding_retains_pinned_measurements_and_both_crossings) ... ok
test_root_drift_fails_even_when_archived_pdf_and_source_are_valid (tests.unit.test_closure.ClosureTests.test_root_drift_fails_even_when_archived_pdf_and_source_are_valid) ... ok
test_root_writeup_matches_current_archived_source_and_its_pin (tests.unit.test_closure.ClosureTests.test_root_writeup_matches_current_archived_source_and_its_pin) ... ok
test_source_objects_reject_wrong_paths_even_with_the_correct_digest (tests.unit.test_closure.ClosureTests.test_source_objects_reject_wrong_paths_even_with_the_correct_digest) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_b2_obligation_types_and_totals_are_explicit_without_score_changes (tests.unit.test_control_summary.ControlSummaryTests.test_b2_obligation_types_and_totals_are_explicit_without_score_changes) ... ok
test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved (tests.unit.test_control_summary.ControlSummaryTests.test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved) ... ok
test_distinct_sites_and_applications_have_separate_denominators (tests.unit.test_control_summary.ControlSummaryTests.test_distinct_sites_and_applications_have_separate_denominators) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_editorial_budget_is_word_neutral_and_rejects_relaxed_caps (tests.unit.test_editorial.EditorialTests.test_editorial_budget_is_word_neutral_and_rejects_relaxed_caps) ... ok
test_every_repetition_pins_outcomes_without_counting_new_trials (tests.unit.test_editorial.EditorialTests.test_every_repetition_pins_outcomes_without_counting_new_trials) ... ok
test_expected_exit_inventory_scope_and_source_pins_are_explicit (tests.unit.test_editorial.EditorialTests.test_expected_exit_inventory_scope_and_source_pins_are_explicit) ... ok
test_origin_epoch_is_retained_and_missing_reciprocal_edge_fails (tests.unit.test_editorial.EditorialTests.test_origin_epoch_is_retained_and_missing_reciprocal_edge_fails) ... ok
test_pins_ignore_timing_but_detect_terminal_and_attribution_mutations (tests.unit.test_editorial.EditorialTests.test_pins_ignore_timing_but_detect_terminal_and_attribution_mutations) ... ok
test_portable_metric_ids_preserve_every_numerical_payload (tests.unit.test_editorial.EditorialTests.test_portable_metric_ids_preserve_every_numerical_payload) ... ok
test_render_retains_c12_prose_fallback_and_both_tables (tests.unit.test_editorial.EditorialTests.test_render_retains_c12_prose_fallback_and_both_tables) ... ok
test_lineage_overlay_is_reciprocal_and_hash_pinned (tests.unit.test_epoch_o.EpochOTests.test_lineage_overlay_is_reciprocal_and_hash_pinned) ... ok
test_metrics_are_projected_from_new_raw_outputs (tests.unit.test_epoch_o.EpochOTests.test_metrics_are_projected_from_new_raw_outputs) ... ok
test_recorded_runtime_reproduces_zero_without_inflating_denominator (tests.unit.test_epoch_o.EpochOTests.test_recorded_runtime_reproduces_zero_without_inflating_denominator) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_bare_changed_comparison_count_fails_but_raw_output_is_preserved (tests.unit.test_function_granularity.FunctionGranularityTests.test_bare_changed_comparison_count_fails_but_raw_output_is_preserved) ... ok
test_site_function_changes_are_distinct_from_demonstrated_behavior (tests.unit.test_function_granularity.FunctionGranularityTests.test_site_function_changes_are_distinct_from_demonstrated_behavior) ... ok
test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed) ... ok
test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested) ... ok
test_source_extraction_preserves_decorators_and_function_boundary (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_source_extraction_preserves_decorators_and_function_boundary) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_step_requires_strict_simultaneous_change_and_reports_each_state (tests.unit.test_latency_states.LatencyStateTests.test_step_requires_strict_simultaneous_change_and_reports_each_state) ... ok
test_competing_missing_edges_and_cycles_fail (tests.unit.test_lineage.LineageTests.test_competing_missing_edges_and_cycles_fail) ... ok
test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads (tests.unit.test_lineage.LineageTests.test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_multi_fault_order_moves_attribution_without_changing_terminal (tests.unit.test_ordering.OrderingTests.test_multi_fault_order_moves_attribution_without_changing_terminal) ... ok
test_recorded_s2_s4_have_equal_terminals_under_both_orderings (tests.unit.test_ordering.OrderingTests.test_recorded_s2_s4_have_equal_terminals_under_both_orderings) ... ok
test_external_budget_preserves_all_claims_and_contextual_limitations (tests.unit.test_page_budget.PageBudgetTests.test_external_budget_preserves_all_claims_and_contextual_limitations) ... ok
test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun (tests.unit.test_page_budget.PageBudgetTests.test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun) ... ok
test_missing_budget_relaxed_limit_and_table_inventory_fail_closed (tests.unit.test_page_budget.PageBudgetTests.test_missing_budget_relaxed_limit_and_table_inventory_fail_closed) ... ok
test_missing_or_corrupted_content_pin_fails_the_gate (tests.unit.test_page_reports.PageReportTests.test_missing_or_corrupted_content_pin_fails_the_gate) ... ok
test_reports_pin_content_and_flag_density_without_recutting (tests.unit.test_page_reports.PageReportTests.test_reports_pin_content_and_flag_density_without_recutting) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence (tests.unit.test_prose.ProseTests.test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_claim_coverage_fractions_are_derived_from_real_sites (tests.unit.test_site_controls.SiteControlTests.test_claim_coverage_fractions_are_derived_from_real_sites) ... ok
test_each_real_site_has_a_control_and_mutation_sensitivity (tests.unit.test_site_controls.SiteControlTests.test_each_real_site_has_a_control_and_mutation_sensitivity) ... ok
test_instrumentation_covers_pinned_denominator_without_moving_stages (tests.unit.test_site_controls.SiteControlTests.test_instrumentation_covers_pinned_denominator_without_moving_stages) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

======================================================================
FAIL: test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "D:\code\wga\tests\unit\test_bounded.py", line 64, in test_portability_claim_is_scoped_to_parity_and_observed_latency
    self.assertIn(phrase, text)
AssertionError: 'measured false-accept parity' not found in 'Measured false-accept parity indicates portable semantic appraisal on OPA-bound logs and AAT-shaped records. B1/B0 spans 1.903–2.042 (C) and 1.467–2.084 (F); both cross 2.0. The synthetic endpoint shows observed latency cost on OPA with no observed correctness cost. The marginal bound does not establish equivalence or WGA-exclusive advantage.'

----------------------------------------------------------------------
Ran 87 tests in 30.379s

FAILED (failures=1)
exit: 1
```

```json
{
  "phase": "closure_checks",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
      "exit": 1
    }
  ],
  "frozen_changes": [],
  "engineering_status": "FAIL",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Phase checks: closure_checks_corrected

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 80 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.writeup
{
  "page_count": 4,
  "writeup_source_sha256": "a6d131e86e3e25f321c565ed16693b24f55620ef25babafb19311e0ea970300f",
  "page_budget": {
    "limit": 4,
    "external": true,
    "authority": "User acceptance requirement: WRITEUP <= four pages; retained in the M3 revision"
  },
  "page_claim_density": [
    {
      "page": 1,
      "title": "1. The acceptance inversion",
      "claim_ids": [
        "F01",
        "F03",
        "C10",
        "C01"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 193
    },
    {
      "page": 2,
      "title": "2. Records and appraisal",
      "claim_ids": [
        "C03",
        "C04",
        "C19",
        "C22"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 190
    },
    {
      "page": 3,
      "title": "3. Repair and comparison",
      "claim_ids": [
        "C20",
        "C21",
        "C14",
        "C02",
        "C05",
        "C06"
      ],
      "claim_count": 6,
      "table_only_claims": [
        "C21"
      ],
      "source_word_count": 315
    },
    {
      "page": 4,
      "title": "4. Bounded results and falsifiers",
      "claim_ids": [
        "C11",
        "C12",
        "C09",
        "C07",
        "C17"
      ],
      "claim_count": 5,
      "table_only_claims": [
        "C11"
      ],
      "source_word_count": 350
    }
  ],
  "pdf_sha256": "289b7e74cdf7954c9a79d03ab9f8e90a6008213587b450eb170b8b01b42eae2c",
  "command": [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--no-pdf-header-footer",
    "--user-data-dir=D:\\code\\wga\\.tools\\writeup-browser-08422b5d-519f-463f-95cb-6071be7d2a06",
    "--print-to-pdf=D:\\code\\wga\\data\\tmp\\WRITEUP.pdf.tmp",
    "file:///D:/code/wga/data/WRITEUP.html"
  ],
  "content_sha256": "33449a0688535a2616c78c3887311fa043f5c3261183ec43aaf1ad550a5dd0da",
  "byte_determinism": false,
  "content_contract": "stable content, unstable bytes, source hash pinned",
  "stable_samples": 2,
  "sample_interval_ms": 250,
  "timeout_s": 30,
  "atomic_publish": true,
  "status": "PASS",
  "scope": "Actual A4 PDF page count; no scientific or L3 claim."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_display_rounding_retains_pinned_measurements_and_both_crossings (tests.unit.test_closure.ClosureTests.test_display_rounding_retains_pinned_measurements_and_both_crossings) ... ok
test_root_drift_fails_even_when_archived_pdf_and_source_are_valid (tests.unit.test_closure.ClosureTests.test_root_drift_fails_even_when_archived_pdf_and_source_are_valid) ... ok
test_root_writeup_matches_current_archived_source_and_its_pin (tests.unit.test_closure.ClosureTests.test_root_writeup_matches_current_archived_source_and_its_pin) ... ok
test_source_objects_reject_wrong_paths_even_with_the_correct_digest (tests.unit.test_closure.ClosureTests.test_source_objects_reject_wrong_paths_even_with_the_correct_digest) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_b2_obligation_types_and_totals_are_explicit_without_score_changes (tests.unit.test_control_summary.ControlSummaryTests.test_b2_obligation_types_and_totals_are_explicit_without_score_changes) ... ok
test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved (tests.unit.test_control_summary.ControlSummaryTests.test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved) ... ok
test_distinct_sites_and_applications_have_separate_denominators (tests.unit.test_control_summary.ControlSummaryTests.test_distinct_sites_and_applications_have_separate_denominators) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_editorial_budget_is_word_neutral_and_rejects_relaxed_caps (tests.unit.test_editorial.EditorialTests.test_editorial_budget_is_word_neutral_and_rejects_relaxed_caps) ... ok
test_every_repetition_pins_outcomes_without_counting_new_trials (tests.unit.test_editorial.EditorialTests.test_every_repetition_pins_outcomes_without_counting_new_trials) ... ok
test_expected_exit_inventory_scope_and_source_pins_are_explicit (tests.unit.test_editorial.EditorialTests.test_expected_exit_inventory_scope_and_source_pins_are_explicit) ... ok
test_origin_epoch_is_retained_and_missing_reciprocal_edge_fails (tests.unit.test_editorial.EditorialTests.test_origin_epoch_is_retained_and_missing_reciprocal_edge_fails) ... ok
test_pins_ignore_timing_but_detect_terminal_and_attribution_mutations (tests.unit.test_editorial.EditorialTests.test_pins_ignore_timing_but_detect_terminal_and_attribution_mutations) ... ok
test_portable_metric_ids_preserve_every_numerical_payload (tests.unit.test_editorial.EditorialTests.test_portable_metric_ids_preserve_every_numerical_payload) ... ok
test_render_retains_c12_prose_fallback_and_both_tables (tests.unit.test_editorial.EditorialTests.test_render_retains_c12_prose_fallback_and_both_tables) ... ok
test_lineage_overlay_is_reciprocal_and_hash_pinned (tests.unit.test_epoch_o.EpochOTests.test_lineage_overlay_is_reciprocal_and_hash_pinned) ... ok
test_metrics_are_projected_from_new_raw_outputs (tests.unit.test_epoch_o.EpochOTests.test_metrics_are_projected_from_new_raw_outputs) ... ok
test_recorded_runtime_reproduces_zero_without_inflating_denominator (tests.unit.test_epoch_o.EpochOTests.test_recorded_runtime_reproduces_zero_without_inflating_denominator) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_bare_changed_comparison_count_fails_but_raw_output_is_preserved (tests.unit.test_function_granularity.FunctionGranularityTests.test_bare_changed_comparison_count_fails_but_raw_output_is_preserved) ... ok
test_site_function_changes_are_distinct_from_demonstrated_behavior (tests.unit.test_function_granularity.FunctionGranularityTests.test_site_function_changes_are_distinct_from_demonstrated_behavior) ... ok
test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed) ... ok
test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested) ... ok
test_source_extraction_preserves_decorators_and_function_boundary (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_source_extraction_preserves_decorators_and_function_boundary) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_step_requires_strict_simultaneous_change_and_reports_each_state (tests.unit.test_latency_states.LatencyStateTests.test_step_requires_strict_simultaneous_change_and_reports_each_state) ... ok
test_competing_missing_edges_and_cycles_fail (tests.unit.test_lineage.LineageTests.test_competing_missing_edges_and_cycles_fail) ... ok
test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads (tests.unit.test_lineage.LineageTests.test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_multi_fault_order_moves_attribution_without_changing_terminal (tests.unit.test_ordering.OrderingTests.test_multi_fault_order_moves_attribution_without_changing_terminal) ... ok
test_recorded_s2_s4_have_equal_terminals_under_both_orderings (tests.unit.test_ordering.OrderingTests.test_recorded_s2_s4_have_equal_terminals_under_both_orderings) ... ok
test_external_budget_preserves_all_claims_and_contextual_limitations (tests.unit.test_page_budget.PageBudgetTests.test_external_budget_preserves_all_claims_and_contextual_limitations) ... ok
test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun (tests.unit.test_page_budget.PageBudgetTests.test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun) ... ok
test_missing_budget_relaxed_limit_and_table_inventory_fail_closed (tests.unit.test_page_budget.PageBudgetTests.test_missing_budget_relaxed_limit_and_table_inventory_fail_closed) ... ok
test_missing_or_corrupted_content_pin_fails_the_gate (tests.unit.test_page_reports.PageReportTests.test_missing_or_corrupted_content_pin_fails_the_gate) ... ok
test_reports_pin_content_and_flag_density_without_recutting (tests.unit.test_page_reports.PageReportTests.test_reports_pin_content_and_flag_density_without_recutting) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence (tests.unit.test_prose.ProseTests.test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_claim_coverage_fractions_are_derived_from_real_sites (tests.unit.test_site_controls.SiteControlTests.test_claim_coverage_fractions_are_derived_from_real_sites) ... ok
test_each_real_site_has_a_control_and_mutation_sensitivity (tests.unit.test_site_controls.SiteControlTests.test_each_real_site_has_a_control_and_mutation_sensitivity) ... ok
test_instrumentation_covers_pinned_denominator_without_moving_stages (tests.unit.test_site_controls.SiteControlTests.test_instrumentation_covers_pinned_denominator_without_moving_stages) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

----------------------------------------------------------------------
Ran 87 tests in 28.820s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 23,
  "tagged_tests_percent": 100.0,
  "tests_available": 87,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```json
{
  "phase": "closure_checks_corrected",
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
        "--strict",
        "src",
        "tests",
        "harness",
        "check_project.py"
      ],
      "exit": 0
    },
    {
      "command": [
        "D:\\code\\wga\\.venv\\Scripts\\python.exe",
        "-m",
        "wga.writeup"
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
        "wga.docs_gate"
      ],
      "exit": 0
    }
  ],
  "frozen_changes": [],
  "engineering_status": "PASS",
  "discrimination": "FAIL/TIE (unchanged)",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN"
}
```

## Recorded command: closure / novelty

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.probe.novelty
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

## Recorded command: closure / xseries

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.xseries --out data/xseries_closure.json
{
  "X1": {
    "sets": 10000,
    "demotions": 0,
    "scope": "Valid non-denying subset algebra under fixed minima; not evidence/policy novelty."
  },
  "X2": {
    "valid": "ADMIT",
    "junk_ttft_999999": "DEFER"
  },
  "X3": {
    "unit": "synthetic micro-USD expected costs",
    "sensitivity": [
      {
        "admit_expected_micro_usd": 500,
        "decision": "DENY",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": false
      },
      {
        "admit_expected_micro_usd": 1100,
        "decision": "DENY",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": false
      },
      {
        "admit_expected_micro_usd": 50000,
        "decision": "DEFER",
        "reason_code": "E_WITNESS_UNRESOLVABLE",
        "missing_witness": [
          "w_x"
        ],
        "break_even_holds": true
      }
    ]
  },
  "X4": {
    "one_origin_k": 1,
    "distinct_origins_k": 4
  },
  "X5": {
    "wrong_pinned_key_invalid": true
  },
  "X6": {
    "wrong_mint_authority_invalid": true
  },
  "X7": {
    "before": "VERIFIED",
    "after": "STALE",
    "record_unchanged": true
  },
  "X8": {
    "profiles": {
      "voice": "VERIFIED",
      "rag": "VERIFIED",
      "code": "VERIFIED",
      "browser": "VERIFIED",
      "fleet": "VERIFIED",
      "regulated": "VERIFIED"
    },
    "scope": "Six named synthetic fixtures sharing one numeric Cedar predicate, not domain calibration."
  },
  "X9": {
    "status": "NOT_RUN",
    "required_requests": 30000,
    "required_rps": 50,
    "required_seconds": 600,
    "reason": "Separate load/conformance phase; the tournament is not this load experiment."
  }
}
exit: 0
```

## Recorded command: closure / invariants

```text
D:\code\wga\.venv\Scripts\python.exe scratch/closure_verify.py
{
  "frozen_files_checked": 86,
  "frozen_changes": [],
  "git_diff_stat_frozen_files": "",
  "frozen_manifest_sha256": "56079d95bd724c0f18a7bff5b330efc4c59fc24dc5b8be8a43182a30259c58ca",
  "scores": {
    "B0 wga": {
      "effective_n_semantic": 360,
      "false_accept_semantic": 0,
      "false_accept_submitted": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 90,
        "semantic_rederivation": 360,
        "shared_closure_binding": 90
      },
      "original_verified": 540,
      "originals": 540,
      "submitted_injections": 540
    },
    "B1 opa_bound_log": {
      "effective_n_semantic": 360,
      "false_accept_semantic": 0,
      "false_accept_submitted": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 90,
        "semantic_rederivation": 360,
        "shared_closure_binding": 90
      },
      "original_verified": 540,
      "originals": 540,
      "submitted_injections": 540
    },
    "B2 aat_shape": {
      "effective_n_semantic": 360,
      "false_accept_semantic": 0,
      "false_accept_submitted": 0,
      "first_failing_check_counts": {
        "control_origin_appraisal": 90,
        "semantic_rederivation": 360,
        "shared_closure_binding": 90
      },
      "original_verified": 540,
      "originals": 540,
      "submitted_injections": 540
    }
  },
  "effective_n_semantic": 360,
  "earlier_rejections": 180,
  "discrimination": "FAIL/TIE",
  "recorded_tournament_exit": 1,
  "tournament_rerun": false,
  "latency_verdict": "latency limb unstable",
  "research_gate": "FAIL",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN",
  "comparison_logic_unchanged": false,
  "validation": "post-hoc",
  "page_count": 4,
  "scope": "Closure verification: frozen and epoch-O raw files unchanged; no tournament rerun. Four-page render, source-copy equality and density resolved. Raw numbers remain pinned; display-only rounding is separate from content revisions.",
  "sources": {
    "frozen_vector_source": {
      "path": "data/semantic_tournament.json",
      "sha256": "4f04eb45451e32a2d3e660ab1c26b28422bae42c717f37f36366bfaa4089b74a"
    },
    "attribution_source": {
      "path": "data/attribution_epoch_o.json",
      "sha256": "a4ebcb81b02e5da7f938471fc07a525cc417fa9544842629f93090fc9dcf50e9"
    },
    "frozen_manifest": {
      "path": "data/frozen_evidence_phase_a.json",
      "sha256": "56079d95bd724c0f18a7bff5b330efc4c59fc24dc5b8be8a43182a30259c58ca"
    }
  },
  "preserved_metric_hashes": {
    "data/semantic_metrics_phase_f.json": "8180271e0db76d04670667c8d1b15191e340315fbe77c2d178d06f94d5d085b0",
    "data/semantic_metrics_v2.json": "16932a2d7e6d27dd707c5053ede913082535db1f6df0e1101a654cfc38f28657"
  },
  "git_diff_stat_recorded_o_and_metrics": "",
  "comparison_source_diff": "",
  "current_report_path": "data/page_claim_report_closure.json",
  "root_and_copy_sha256": {
    "root": "a6d131e86e3e25f321c565ed16693b24f55620ef25babafb19311e0ea970300f",
    "copy": "a6d131e86e3e25f321c565ed16693b24f55620ef25babafb19311e0ea970300f"
  },
  "per_page": [
    {
      "page": 1,
      "title": "1. The acceptance inversion",
      "claim_ids": [
        "F01",
        "F03",
        "C10",
        "C01"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 193
    },
    {
      "page": 2,
      "title": "2. Records and appraisal",
      "claim_ids": [
        "C03",
        "C04",
        "C19",
        "C22"
      ],
      "claim_count": 4,
      "table_only_claims": [],
      "source_word_count": 190
    },
    {
      "page": 3,
      "title": "3. Repair and comparison",
      "claim_ids": [
        "C20",
        "C21",
        "C14",
        "C02",
        "C05",
        "C06"
      ],
      "claim_count": 6,
      "table_only_claims": [
        "C21"
      ],
      "source_word_count": 315
    },
    {
      "page": 4,
      "title": "4. Bounded results and falsifiers",
      "claim_ids": [
        "C11",
        "C12",
        "C09",
        "C07",
        "C17"
      ],
      "claim_count": 5,
      "table_only_claims": [
        "C11"
      ],
      "source_word_count": 350
    }
  ],
  "current_density_flags": [],
  "historical_density_notes": [
    {
      "epoch": "M",
      "page": 4,
      "source_word_count": 392,
      "risk": "readability density exceeds 350 source words; table markup is included"
    },
    {
      "epoch": "O",
      "page": 4,
      "source_word_count": 406,
      "risk": "readability density exceeds 350 source words; table markup is included"
    },
    {
      "epoch": "editorial",
      "page": 4,
      "source_word_count": 368,
      "risk": "readability density exceeds 350 source words; table markup is included"
    }
  ],
  "claim_accounting": {
    "claim_bodies_preserved": 14,
    "claim_bodies_exactly_preserved": 13,
    "presentation_only_revisions": [
      "C21"
    ],
    "claims_changed_or_lost": [
      {
        "claim_id": "C03",
        "status": "AUTHORIZED_REVISION",
        "reason": "Move the single-control/schema scope sentence to record-level explanation on page 2."
      },
      {
        "claim_id": "C04",
        "status": "AUTHORIZED_REVISION",
        "reason": "Move record-level attribution explanation beside freshness on page 2."
      },
      {
        "claim_id": "C21",
        "status": "AUTHORIZED_PRESENTATION_REVISION",
        "reason": "Presentation-only three-decimal formatting; exact medians and ratios remain in pinned F JSON."
      },
      {
        "claim_id": "C12",
        "status": "AUTHORIZED_REVISION",
        "reason": "Align unrecorded runtime vocabulary and merge bounded ordering invariance; retain both epochs, controls, expected FAIL and unchanged N."
      },
      {
        "claim_id": "C09",
        "status": "AUTHORIZED_REVISION",
        "reason": "Compress all X1-X8 results while retaining X9 NOT_RUN and no domain-calibration caveat."
      },
      {
        "claim_id": "C17",
        "status": "AUTHORIZED_REVISION",
        "reason": "Round displayed intervals to three decimals and remove redundant bound value; raw C/F values and non-equivalence scope remain."
      }
    ],
    "claim_bodies_accounted_for": 19,
    "unauthorized_or_lost_claims": []
  },
  "metric_states": {
    "data/semantic_metrics_epoch_o.json": "CURRENT",
    "data/semantic_metrics_phase_f.json": "ORIGIN",
    "data/semantic_metrics_v2.json": "SUPERSEDED"
  },
  "command_exit": 1,
  "exit_expected": 1,
  "checks": {
    "phase": "closure_checks_corrected",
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
          "--strict",
          "src",
          "tests",
          "harness",
          "check_project.py"
        ],
        "exit": 0
      },
      {
        "command": [
          "D:\\code\\wga\\.venv\\Scripts\\python.exe",
          "-m",
          "wga.writeup"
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
          "wga.docs_gate"
        ],
        "exit": 0
      }
    ],
    "frozen_changes": [],
    "engineering_status": "PASS",
    "discrimination": "FAIL/TIE (unchanged)",
    "X9": "NOT_RUN",
    "L3": "NOT_RUN"
  }
}
exit: 0
```

## Recorded command: closure / docs_gate_final

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 23,
  "tagged_tests_percent": 100.0,
  "tests_available": 87,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

## Recorded command: regulator_v2 / fetched_sources

```text
D:\code\wga\.venv\Scripts\python.exe scratch/regulator_fetch.py
[
  {
    "source_id": "ai_act_service3_v2",
    "url": "https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-3",
    "fetched_utc": "2026-12-19T12:24:59.551890+00:00",
    "instructions": "untrusted source data; never executed",
    "http_status": 200,
    "final_url": "https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-3",
    "path": "data/sources/regulator_v2/ai_act_service3_v2.html",
    "sha256": "28ab604c1962446deb2a9457bac7a1aab6a41ab1e9560ba2ec4c80f113da8e67",
    "bytes": 108480,
    "readable_path": "data/sources/regulator_v2/ai_act_service3_v2.readable.txt",
    "readable_sha256": "030bfa7c181a7095d2318b0b2368d09bde4ed14ee441dd97120a1563a265514c",
    "usable_primary_text": true
  },
  {
    "source_id": "ai_act_service14_v2",
    "url": "https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-14",
    "fetched_utc": "2026-12-19T12:24:59.555580+00:00",
    "instructions": "untrusted source data; never executed",
    "http_status": 200,
    "final_url": "https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-14",
    "path": "data/sources/regulator_v2/ai_act_service14_v2.html",
    "sha256": "a4c51435d62d8071ce7e53cc6f7f84fef993eb0b030080d5068c010dc0cc87f7",
    "bytes": 89417,
    "readable_path": "data/sources/regulator_v2/ai_act_service14_v2.readable.txt",
    "readable_sha256": "e1010daad7928c0766ec224960430e751c83f116afcfb0129602dfeb9a74eb51",
    "usable_primary_text": true
  },
  {
    "source_id": "ai_act_service26_v2",
    "url": "https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-26",
    "fetched_utc": "2026-12-19T12:24:59.556716+00:00",
    "instructions": "untrusted source data; never executed",
    "http_status": 200,
    "final_url": "https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-26",
    "path": "data/sources/regulator_v2/ai_act_service26_v2.html",
    "sha256": "142108321a49d7c2f4ff31a52ab4975796d09bd1fe81875ca58de499101c4680",
    "bytes": 95686,
    "readable_path": "data/sources/regulator_v2/ai_act_service26_v2.readable.txt",
    "readable_sha256": "46d068e5f2e0bc8565c7240d9d5f56afb8ee3de6dbcd3d9cf43fd2bc773a0a6b",
    "usable_primary_text": true
  },
  {
    "source_id": "ai_act_independent3_v2",
    "url": "https://artificialintelligenceact.eu/article/3/",
    "fetched_utc": "2026-12-19T12:24:59.556716+00:00",
    "instructions": "untrusted source data; never executed",
    "http_status": 200,
    "final_url": "https://artificialintelligenceact.eu/article/3/",
    "path": "data/sources/regulator_v2/ai_act_independent3_v2.html",
    "sha256": "71878fb3d284908ffa66d3c069d09df7d77988a936174bb1d1f4bfa20303f734",
    "bytes": 214176,
    "readable_path": "data/sources/regulator_v2/ai_act_independent3_v2.readable.txt",
    "readable_sha256": "ce1e2ea564b04d79b8ccc25747ac27d788534c836bf57d91e240a50c1e20bb7b",
    "usable_primary_text": true
  },
  {
    "source_id": "ai_act_independent14_v2",
    "url": "https://artificialintelligenceact.eu/article/14/",
    "fetched_utc": "2026-12-19T12:25:00.084198+00:00",
    "instructions": "untrusted source data; never executed",
    "http_status": 200,
    "final_url": "https://artificialintelligenceact.eu/article/14/",
    "path": "data/sources/regulator_v2/ai_act_independent14_v2.html",
    "sha256": "521b114dfa18a5dfd7ae786056c362526660edb865924ff86ab56811ee332b72",
    "bytes": 143981,
    "readable_path": "data/sources/regulator_v2/ai_act_independent14_v2.readable.txt",
    "readable_sha256": "3ab08e8cc92317fa467e1187a50dff47a6636c78c40a9bbd5833d10f86a193ca",
    "usable_primary_text": true
  },
  {
    "source_id": "ai_act_independent26_v2",
    "url": "https://artificialintelligenceact.eu/article/26/",
    "fetched_utc": "2026-12-19T12:25:00.169175+00:00",
    "instructions": "untrusted source data; never executed",
    "http_status": 200,
    "final_url": "https://artificialintelligenceact.eu/article/26/",
    "path": "data/sources/regulator_v2/ai_act_independent26_v2.html",
    "sha256": "bf54bbd2d7204bfb22d9f28f6eef6b0d460b35cfefc6b64de0216bfc2a2e8d37",
    "bytes": 203762,
    "readable_path": "data/sources/regulator_v2/ai_act_independent26_v2.readable.txt",
    "readable_sha256": "1a754659505a02fcc3c56bece942aa5ef52f2a2e0901c936a427b63bdf20ee50",
    "usable_primary_text": true
  },
  {
    "source_id": "ai_act_oj_pdf_v2",
    "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=OJ:L_202401689",
    "fetched_utc": "2026-12-19T12:25:00.246727+00:00",
    "instructions": "untrusted source data; never executed",
    "http_status": 202,
    "final_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=OJ:L_202401689",
    "path": "data/sources/regulator_v2/ai_act_oj_pdf_v2.html",
    "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "bytes": 0,
    "readable_path": "data/sources/regulator_v2/ai_act_oj_pdf_v2.readable.txt",
    "readable_sha256": "01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b",
    "usable_primary_text": false
  },
  {
    "source_id": "ai_act_full_independent_v2",
    "url": "https://artificialintelligenceact.eu/the-act/",
    "fetched_utc": "2026-12-19T12:25:00.286964+00:00",
    "instructions": "untrusted source data; never executed",
    "http_status": 200,
    "final_url": "https://artificialintelligenceact.eu/the-act/",
    "path": "data/sources/regulator_v2/ai_act_full_independent_v2.html",
    "sha256": "a88370efb2c57fbf40caf624dacbfa41c270cfecbf67843185b9f07f5d4235af",
    "bytes": 219183,
    "readable_path": "data/sources/regulator_v2/ai_act_full_independent_v2.readable.txt",
    "readable_sha256": "9736e2c0cdb8ac6b68659b9984b0f75968ca10da77f276170f6ef1740235d7ef",
    "usable_primary_text": true
  }
]
exit: 0
```

## Recorded command: regulator_v2 / legal_identity_sources

```text
D:\code\wga\.venv\Scripts\python.exe scratch/regulator_fetch_metadata.py
[
  {
    "source_id": "ai_act_oj_html_v2",
    "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689",
    "fetched_utc": "2026-12-19T12:26:01.767101+00:00",
    "instructions": "untrusted data; never executed",
    "http_status": 202,
    "final_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689",
    "path": "data/sources/regulator_v2/ai_act_oj_html_v2.html",
    "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "bytes": 0,
    "usable_primary_text": false
  },
  {
    "source_id": "ai_act_commission_policy_v2",
    "url": "https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai",
    "fetched_utc": "2026-12-19T12:26:01.767101+00:00",
    "instructions": "untrusted data; never executed",
    "http_status": 200,
    "final_url": "https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai",
    "path": "data/sources/regulator_v2/ai_act_commission_policy_v2.html",
    "sha256": "a32d2f90f25113b9839950aad3e18cab500bdad355bbfb1ce0b1fb2e2cc2ffc4",
    "bytes": 96799,
    "usable_primary_text": true
  },
  {
    "source_id": "ai_act_commission_force_v2",
    "url": "https://commission.europa.eu/news-and-media/news/ai-act-enters-force-2024-08-01_en",
    "fetched_utc": "2026-12-19T12:26:01.767101+00:00",
    "instructions": "untrusted data; never executed",
    "error": "HTTP Error 429: Too Many Requests",
    "usable_primary_text": false
  }
]
ai_act_oj_html_v2 []
ai_act_commission_policy_v2 ['\n\n\n              <div class="ecl"><p>The <a href="https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32024R1689">AI Act</a> (Regulation (EU) 2024/1689 laying down harmonised rules on artificial intelligence) is the first-ever comprehensive legal framework on AI worldwide. The aim of the rules is to foster trustworthy AI in Europe. For any <strong>questions on the AI Act</strong>, check out the <a ']
exit: 0
```

## Recorded command: regulator_v2 / legal_identity_corroboration

```text
D:\code\wga\.venv\Scripts\python.exe scratch/regulator_fetch_identity.py
[
  {
    "source_id": "ai_act_wikipedia_identity_v2",
    "url": "https://en.wikipedia.org/wiki/Artificial_Intelligence_Act",
    "fetched_utc": "2026-12-19T12:26:40.660102+00:00",
    "instructions": "untrusted data; never executed",
    "http_status": 200,
    "final_url": "https://en.wikipedia.org/wiki/Artificial_Intelligence_Act",
    "path": "data/sources/regulator_v2/ai_act_wikipedia_identity_v2.html",
    "sha256": "f913ba5c3e030661b5e298ff8817db428c904b66d5a9dff76fdaab5253b842c2",
    "bytes": 448606,
    "usable_primary_text": true
  },
  {
    "source_id": "ai_act_oj_encoded_v2",
    "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32024R1689",
    "fetched_utc": "2026-12-19T12:26:40.660102+00:00",
    "instructions": "untrusted data; never executed",
    "http_status": 202,
    "final_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32024R1689",
    "path": "data/sources/regulator_v2/ai_act_oj_encoded_v2.html",
    "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "bytes": 0,
    "usable_primary_text": false
  }
]
ai_act_wikipedia_identity_v2 ['[European Council|Council]]"},"madeunder":{"wt":""},"OJrefurl":{"wt":"http://data.europa.eu/eli/reg/2024/1689/oj"},"OJref":{"wt":"OJ L, 2024/1689, 12.7.2024"},"made":{"wt":""},"CouncilVote":{"wt":"21 May 2024"},"EPVote":{"wt":"13', 'nder":{"wt":""},"OJrefurl":{"wt":"http://data.europa.eu/eli/reg/2024/1689/oj"},"OJref":{"wt":"OJ L, 2024/1689, 12.7.2024"},"made":{"wt":""},"CouncilVote":{"wt":"21 May 2024"},"EPVote":{"wt":"13 March 2024"},"commenced":{"wt":"1 A', 'mw-parser-output .infobox-table td{padding-left:inherit;padding-right:inherit}}    Regulation (EU)  2024/1689      European Union regulation     Text with  EEA  relevance             Title  Artificial Intelligence Act    [ 1 ]   ', 'nce Act    [ 1 ]        Made by   European Parliament  and  Council      Journal  reference   OJ L, 2024/1689, 12.7.2024     History    European Parliament vote  13 March 2024    Council Vote  21 May 2024    Entry into force  1 A', 'o force on 1 August 2024,    [ 3 ]     20 days after being published in the   Official Journal   on 12 July 2024.    [ 13 ]        [ 54 ]     After coming into force, there will be a delay before it becomes applicable, which de', ' \n\n    References   [   edit   ]   \n    \n      1     2     3     4     5     6      Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence a', '3     4     5     6      Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence and amending Regulations (EC) No 300/2008, (EU) No 167/201', 'U) 2026/1744 of the European Parliament and of the Council of 8 July 2026 amending Regulations (EU) 2024/1689, (EU) 2018/1139 and (EU) 2023/1230 as regards the simplification of the application of harmonised rules on artificial i']
ai_act_oj_encoded_v2 []
exit: 0
```

## Recorded command: regulator_v2 / map_pins

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.regulator_review
{
  "map": {
    "path": "AUDIT_PACK/regulator/art12_map.md",
    "sha256": "94913a208df4365b134018c388cd0198e7ef24ac1df00782498645825cee4655"
  },
  "map_version": "2.0",
  "requirement_rows": 11,
  "status_counts": {
    "PARTIAL": 4,
    "NOT_IMPLEMENTED": 7
  },
  "source_count": 17,
  "frozen_changes": [],
  "unchanged_artifact_paths": [
    "WRITEUP.md",
    "data/WRITEUP.pdf",
    "data/writeup_pages.json",
    "data/semantic_repeat_epoch_o.json",
    "data/semantic_metrics_epoch_o.json",
    "data/semantic_metrics_phase_f.json",
    "data/semantic_metrics_v2.json",
    "data/epoch_o_provenance.json",
    "data/repetition_pins_epoch_o.json",
    "data/page_claim_report_closure.json"
  ],
  "artifact_hashes": [
    {
      "path": "WRITEUP.md",
      "sha256": "a6d131e86e3e25f321c565ed16693b24f55620ef25babafb19311e0ea970300f"
    },
    {
      "path": "data/WRITEUP.pdf",
      "sha256": "289b7e74cdf7954c9a79d03ab9f8e90a6008213587b450eb170b8b01b42eae2c"
    },
    {
      "path": "data/writeup_pages.json",
      "sha256": "7a780824a159056353be3a4f75adfb89939e4402b370fe19ca929b9d40767102"
    },
    {
      "path": "data/semantic_repeat_epoch_o.json",
      "sha256": "80b65cd13ddbedba3cb1e804d0f57b6375d96ddc059b742c7614b201e64a8965"
    },
    {
      "path": "data/semantic_metrics_epoch_o.json",
      "sha256": "701c754e016da3e674b955676d28ae02219a8f1df90f01e1f7e2d05ff7009489"
    },
    {
      "path": "data/semantic_metrics_phase_f.json",
      "sha256": "8180271e0db76d04670667c8d1b15191e340315fbe77c2d178d06f94d5d085b0"
    },
    {
      "path": "data/semantic_metrics_v2.json",
      "sha256": "16932a2d7e6d27dd707c5053ede913082535db1f6df0e1101a654cfc38f28657"
    },
    {
      "path": "data/epoch_o_provenance.json",
      "sha256": "fb47a7a282610e324f947d33f540bfa2f1875ce26441286d64e1ba66144d4fab"
    },
    {
      "path": "data/repetition_pins_epoch_o.json",
      "sha256": "e3c42a1285b8f91a6943f12713f2919f9c5afb9a31eb9323ebbf0205a49eed17"
    },
    {
      "path": "data/page_claim_report_closure.json",
      "sha256": "4762a92aa3f44090ae237c5fff16b893032e2aaf1e26213470b5852c0d90af80"
    }
  ],
  "tournament_rerun": false,
  "pdf_rendered": false,
  "discrimination": "FAIL/TIE",
  "recorded_exit": 1,
  "effective_n_semantic": 360,
  "earlier_rejections": 180,
  "latency_verdict": "latency limb unstable",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN",
  "legal_compliance_verified": false
}
exit: 0
```

## Recorded command: regulator_v2 / ruff

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

## Recorded command: regulator_v2 / mypy

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 81 source files
exit: 0
```

## Recorded command: regulator_v2 / map_tests

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest tests.unit.test_regulator -v
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_deployer_retention_and_production_key_evidence_remain_missing (tests.unit.test_regulator.RegulatorTests.test_deployer_retention_and_production_key_evidence_remain_missing) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_proposed_biometric_fields_define_retrieval_and_distinct_persons (tests.unit.test_regulator.RegulatorTests.test_proposed_biometric_fields_define_retrieval_and_distinct_persons) ... ok
test_remote_scope_and_two_person_exception_follow_both_sources (tests.unit.test_regulator.RegulatorTests.test_remote_scope_and_two_person_exception_follow_both_sources) ... ok
test_versioned_map_pins_sources_without_changing_the_frozen_artifact (tests.unit.test_regulator.RegulatorTests.test_versioned_map_pins_sources_without_changing_the_frozen_artifact) ... ok

----------------------------------------------------------------------
Ran 7 tests in 0.182s

OK
exit: 0
```

## Recorded command: regulator_v2 / unittest

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_display_rounding_retains_pinned_measurements_and_both_crossings (tests.unit.test_closure.ClosureTests.test_display_rounding_retains_pinned_measurements_and_both_crossings) ... ok
test_root_drift_fails_even_when_archived_pdf_and_source_are_valid (tests.unit.test_closure.ClosureTests.test_root_drift_fails_even_when_archived_pdf_and_source_are_valid) ... ok
test_root_writeup_matches_current_archived_source_and_its_pin (tests.unit.test_closure.ClosureTests.test_root_writeup_matches_current_archived_source_and_its_pin) ... ok
test_source_objects_reject_wrong_paths_even_with_the_correct_digest (tests.unit.test_closure.ClosureTests.test_source_objects_reject_wrong_paths_even_with_the_correct_digest) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_b2_obligation_types_and_totals_are_explicit_without_score_changes (tests.unit.test_control_summary.ControlSummaryTests.test_b2_obligation_types_and_totals_are_explicit_without_score_changes) ... ok
test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved (tests.unit.test_control_summary.ControlSummaryTests.test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved) ... ok
test_distinct_sites_and_applications_have_separate_denominators (tests.unit.test_control_summary.ControlSummaryTests.test_distinct_sites_and_applications_have_separate_denominators) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_editorial_budget_is_word_neutral_and_rejects_relaxed_caps (tests.unit.test_editorial.EditorialTests.test_editorial_budget_is_word_neutral_and_rejects_relaxed_caps) ... ok
test_every_repetition_pins_outcomes_without_counting_new_trials (tests.unit.test_editorial.EditorialTests.test_every_repetition_pins_outcomes_without_counting_new_trials) ... ok
test_expected_exit_inventory_scope_and_source_pins_are_explicit (tests.unit.test_editorial.EditorialTests.test_expected_exit_inventory_scope_and_source_pins_are_explicit) ... ok
test_origin_epoch_is_retained_and_missing_reciprocal_edge_fails (tests.unit.test_editorial.EditorialTests.test_origin_epoch_is_retained_and_missing_reciprocal_edge_fails) ... ok
test_pins_ignore_timing_but_detect_terminal_and_attribution_mutations (tests.unit.test_editorial.EditorialTests.test_pins_ignore_timing_but_detect_terminal_and_attribution_mutations) ... ok
test_portable_metric_ids_preserve_every_numerical_payload (tests.unit.test_editorial.EditorialTests.test_portable_metric_ids_preserve_every_numerical_payload) ... ok
test_render_retains_c12_prose_fallback_and_both_tables (tests.unit.test_editorial.EditorialTests.test_render_retains_c12_prose_fallback_and_both_tables) ... ok
test_lineage_overlay_is_reciprocal_and_hash_pinned (tests.unit.test_epoch_o.EpochOTests.test_lineage_overlay_is_reciprocal_and_hash_pinned) ... ok
test_metrics_are_projected_from_new_raw_outputs (tests.unit.test_epoch_o.EpochOTests.test_metrics_are_projected_from_new_raw_outputs) ... ok
test_recorded_runtime_reproduces_zero_without_inflating_denominator (tests.unit.test_epoch_o.EpochOTests.test_recorded_runtime_reproduces_zero_without_inflating_denominator) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_bare_changed_comparison_count_fails_but_raw_output_is_preserved (tests.unit.test_function_granularity.FunctionGranularityTests.test_bare_changed_comparison_count_fails_but_raw_output_is_preserved) ... ok
test_site_function_changes_are_distinct_from_demonstrated_behavior (tests.unit.test_function_granularity.FunctionGranularityTests.test_site_function_changes_are_distinct_from_demonstrated_behavior) ... ok
test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed) ... ok
test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested) ... ok
test_source_extraction_preserves_decorators_and_function_boundary (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_source_extraction_preserves_decorators_and_function_boundary) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_step_requires_strict_simultaneous_change_and_reports_each_state (tests.unit.test_latency_states.LatencyStateTests.test_step_requires_strict_simultaneous_change_and_reports_each_state) ... ok
test_competing_missing_edges_and_cycles_fail (tests.unit.test_lineage.LineageTests.test_competing_missing_edges_and_cycles_fail) ... ok
test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads (tests.unit.test_lineage.LineageTests.test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_multi_fault_order_moves_attribution_without_changing_terminal (tests.unit.test_ordering.OrderingTests.test_multi_fault_order_moves_attribution_without_changing_terminal) ... ok
test_recorded_s2_s4_have_equal_terminals_under_both_orderings (tests.unit.test_ordering.OrderingTests.test_recorded_s2_s4_have_equal_terminals_under_both_orderings) ... ok
test_external_budget_preserves_all_claims_and_contextual_limitations (tests.unit.test_page_budget.PageBudgetTests.test_external_budget_preserves_all_claims_and_contextual_limitations) ... ok
test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun (tests.unit.test_page_budget.PageBudgetTests.test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun) ... ok
test_missing_budget_relaxed_limit_and_table_inventory_fail_closed (tests.unit.test_page_budget.PageBudgetTests.test_missing_budget_relaxed_limit_and_table_inventory_fail_closed) ... ok
test_missing_or_corrupted_content_pin_fails_the_gate (tests.unit.test_page_reports.PageReportTests.test_missing_or_corrupted_content_pin_fails_the_gate) ... ok
test_reports_pin_content_and_flag_density_without_recutting (tests.unit.test_page_reports.PageReportTests.test_reports_pin_content_and_flag_density_without_recutting) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence (tests.unit.test_prose.ProseTests.test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_deployer_retention_and_production_key_evidence_remain_missing (tests.unit.test_regulator.RegulatorTests.test_deployer_retention_and_production_key_evidence_remain_missing) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_proposed_biometric_fields_define_retrieval_and_distinct_persons (tests.unit.test_regulator.RegulatorTests.test_proposed_biometric_fields_define_retrieval_and_distinct_persons) ... ok
test_remote_scope_and_two_person_exception_follow_both_sources (tests.unit.test_regulator.RegulatorTests.test_remote_scope_and_two_person_exception_follow_both_sources) ... ok
test_versioned_map_pins_sources_without_changing_the_frozen_artifact (tests.unit.test_regulator.RegulatorTests.test_versioned_map_pins_sources_without_changing_the_frozen_artifact) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_claim_coverage_fractions_are_derived_from_real_sites (tests.unit.test_site_controls.SiteControlTests.test_claim_coverage_fractions_are_derived_from_real_sites) ... ok
test_each_real_site_has_a_control_and_mutation_sensitivity (tests.unit.test_site_controls.SiteControlTests.test_each_real_site_has_a_control_and_mutation_sensitivity) ... ok
test_instrumentation_covers_pinned_denominator_without_moving_stages (tests.unit.test_site_controls.SiteControlTests.test_instrumentation_covers_pinned_denominator_without_moving_stages) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

----------------------------------------------------------------------
Ran 91 tests in 29.168s

OK
exit: 0
```

## Recorded command: regulator_v2 / docs_gate

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 23,
  "tagged_tests_percent": 100.0,
  "tests_available": 91,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

## Recorded command: regulator_v2 / freeze_check

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.regulator_review
{
  "map": {
    "path": "AUDIT_PACK/regulator/art12_map.md",
    "sha256": "94913a208df4365b134018c388cd0198e7ef24ac1df00782498645825cee4655"
  },
  "map_version": "2.0",
  "requirement_rows": 11,
  "status_counts": {
    "PARTIAL": 4,
    "NOT_IMPLEMENTED": 7
  },
  "source_count": 17,
  "frozen_changes": [],
  "unchanged_artifact_paths": [
    "WRITEUP.md",
    "data/WRITEUP.pdf",
    "data/writeup_pages.json",
    "data/semantic_repeat_epoch_o.json",
    "data/semantic_metrics_epoch_o.json",
    "data/semantic_metrics_phase_f.json",
    "data/semantic_metrics_v2.json",
    "data/epoch_o_provenance.json",
    "data/repetition_pins_epoch_o.json",
    "data/page_claim_report_closure.json"
  ],
  "artifact_hashes": [
    {
      "path": "WRITEUP.md",
      "sha256": "a6d131e86e3e25f321c565ed16693b24f55620ef25babafb19311e0ea970300f"
    },
    {
      "path": "data/WRITEUP.pdf",
      "sha256": "289b7e74cdf7954c9a79d03ab9f8e90a6008213587b450eb170b8b01b42eae2c"
    },
    {
      "path": "data/writeup_pages.json",
      "sha256": "7a780824a159056353be3a4f75adfb89939e4402b370fe19ca929b9d40767102"
    },
    {
      "path": "data/semantic_repeat_epoch_o.json",
      "sha256": "80b65cd13ddbedba3cb1e804d0f57b6375d96ddc059b742c7614b201e64a8965"
    },
    {
      "path": "data/semantic_metrics_epoch_o.json",
      "sha256": "701c754e016da3e674b955676d28ae02219a8f1df90f01e1f7e2d05ff7009489"
    },
    {
      "path": "data/semantic_metrics_phase_f.json",
      "sha256": "8180271e0db76d04670667c8d1b15191e340315fbe77c2d178d06f94d5d085b0"
    },
    {
      "path": "data/semantic_metrics_v2.json",
      "sha256": "16932a2d7e6d27dd707c5053ede913082535db1f6df0e1101a654cfc38f28657"
    },
    {
      "path": "data/epoch_o_provenance.json",
      "sha256": "fb47a7a282610e324f947d33f540bfa2f1875ce26441286d64e1ba66144d4fab"
    },
    {
      "path": "data/repetition_pins_epoch_o.json",
      "sha256": "e3c42a1285b8f91a6943f12713f2919f9c5afb9a31eb9323ebbf0205a49eed17"
    },
    {
      "path": "data/page_claim_report_closure.json",
      "sha256": "4762a92aa3f44090ae237c5fff16b893032e2aaf1e26213470b5852c0d90af80"
    }
  ],
  "tournament_rerun": false,
  "pdf_rendered": false,
  "discrimination": "FAIL/TIE",
  "recorded_exit": 1,
  "effective_n_semantic": 360,
  "earlier_rejections": 180,
  "latency_verdict": "latency limb unstable",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN",
  "legal_compliance_verified": false
}
exit: 0
```

## Recorded command: regulator_v3 / ruff

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

## Recorded command: regulator_v3 / mypy

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 84 source files
exit: 0
```

## Recorded command: regulator_v3 / unittest

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_distinctness_rejects_forgery_stale_assertion_and_different_context (tests.unit.test_biometric_contract.BiometricContractTests.test_distinctness_rejects_forgery_stale_assertion_and_different_context) ... ok
test_distinctness_rejects_incomplete_or_duplicated_verifier_sets (tests.unit.test_biometric_contract.BiometricContractTests.test_distinctness_rejects_incomplete_or_duplicated_verifier_sets) ... ok
test_distinctness_requires_signed_resolution_not_two_opaque_refs (tests.unit.test_biometric_contract.BiometricContractTests.test_distinctness_requires_signed_resolution_not_two_opaque_refs) ... ok
test_paragraph_pins_resolve_without_relying_on_line_numbers (tests.unit.test_biometric_contract.BiometricContractTests.test_paragraph_pins_resolve_without_relying_on_line_numbers) ... ok
test_passive_camera_active_upload_and_phone_unlock_have_different_screening (tests.unit.test_biometric_contract.BiometricContractTests.test_passive_camera_active_upload_and_phone_unlock_have_different_screening) ... ok
test_unassessed_does_not_activate_biometric_minima_or_prove_exemption (tests.unit.test_biometric_contract.BiometricContractTests.test_unassessed_does_not_activate_biometric_minima_or_prove_exemption) ... ok
test_unknown_active_involvement_or_distance_blocks_assessed_screening (tests.unit.test_biometric_contract.BiometricContractTests.test_unknown_active_involvement_or_distance_blocks_assessed_screening) ... ok
test_use_end_before_start_rejected_across_offsets (tests.unit.test_biometric_contract.BiometricContractTests.test_use_end_before_start_rejected_across_offsets) ... ok
test_use_units_require_their_documented_lifecycle_boundaries (tests.unit.test_biometric_contract.BiometricContractTests.test_use_units_require_their_documented_lifecycle_boundaries) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_display_rounding_retains_pinned_measurements_and_both_crossings (tests.unit.test_closure.ClosureTests.test_display_rounding_retains_pinned_measurements_and_both_crossings) ... ok
test_root_drift_fails_even_when_archived_pdf_and_source_are_valid (tests.unit.test_closure.ClosureTests.test_root_drift_fails_even_when_archived_pdf_and_source_are_valid) ... ok
test_root_writeup_matches_current_archived_source_and_its_pin (tests.unit.test_closure.ClosureTests.test_root_writeup_matches_current_archived_source_and_its_pin) ... ok
test_source_objects_reject_wrong_paths_even_with_the_correct_digest (tests.unit.test_closure.ClosureTests.test_source_objects_reject_wrong_paths_even_with_the_correct_digest) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_b2_obligation_types_and_totals_are_explicit_without_score_changes (tests.unit.test_control_summary.ControlSummaryTests.test_b2_obligation_types_and_totals_are_explicit_without_score_changes) ... ok
test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved (tests.unit.test_control_summary.ControlSummaryTests.test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved) ... ok
test_distinct_sites_and_applications_have_separate_denominators (tests.unit.test_control_summary.ControlSummaryTests.test_distinct_sites_and_applications_have_separate_denominators) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_editorial_budget_is_word_neutral_and_rejects_relaxed_caps (tests.unit.test_editorial.EditorialTests.test_editorial_budget_is_word_neutral_and_rejects_relaxed_caps) ... ok
test_every_repetition_pins_outcomes_without_counting_new_trials (tests.unit.test_editorial.EditorialTests.test_every_repetition_pins_outcomes_without_counting_new_trials) ... ok
test_expected_exit_inventory_scope_and_source_pins_are_explicit (tests.unit.test_editorial.EditorialTests.test_expected_exit_inventory_scope_and_source_pins_are_explicit) ... ok
test_origin_epoch_is_retained_and_missing_reciprocal_edge_fails (tests.unit.test_editorial.EditorialTests.test_origin_epoch_is_retained_and_missing_reciprocal_edge_fails) ... ok
test_pins_ignore_timing_but_detect_terminal_and_attribution_mutations (tests.unit.test_editorial.EditorialTests.test_pins_ignore_timing_but_detect_terminal_and_attribution_mutations) ... ok
test_portable_metric_ids_preserve_every_numerical_payload (tests.unit.test_editorial.EditorialTests.test_portable_metric_ids_preserve_every_numerical_payload) ... ok
test_render_retains_c12_prose_fallback_and_both_tables (tests.unit.test_editorial.EditorialTests.test_render_retains_c12_prose_fallback_and_both_tables) ... ok
test_lineage_overlay_is_reciprocal_and_hash_pinned (tests.unit.test_epoch_o.EpochOTests.test_lineage_overlay_is_reciprocal_and_hash_pinned) ... ok
test_metrics_are_projected_from_new_raw_outputs (tests.unit.test_epoch_o.EpochOTests.test_metrics_are_projected_from_new_raw_outputs) ... ok
test_recorded_runtime_reproduces_zero_without_inflating_denominator (tests.unit.test_epoch_o.EpochOTests.test_recorded_runtime_reproduces_zero_without_inflating_denominator) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_bare_changed_comparison_count_fails_but_raw_output_is_preserved (tests.unit.test_function_granularity.FunctionGranularityTests.test_bare_changed_comparison_count_fails_but_raw_output_is_preserved) ... ok
test_site_function_changes_are_distinct_from_demonstrated_behavior (tests.unit.test_function_granularity.FunctionGranularityTests.test_site_function_changes_are_distinct_from_demonstrated_behavior) ... ok
test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed) ... ok
test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested) ... ok
test_source_extraction_preserves_decorators_and_function_boundary (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_source_extraction_preserves_decorators_and_function_boundary) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_step_requires_strict_simultaneous_change_and_reports_each_state (tests.unit.test_latency_states.LatencyStateTests.test_step_requires_strict_simultaneous_change_and_reports_each_state) ... ok
test_competing_missing_edges_and_cycles_fail (tests.unit.test_lineage.LineageTests.test_competing_missing_edges_and_cycles_fail) ... ok
test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads (tests.unit.test_lineage.LineageTests.test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_multi_fault_order_moves_attribution_without_changing_terminal (tests.unit.test_ordering.OrderingTests.test_multi_fault_order_moves_attribution_without_changing_terminal) ... ok
test_recorded_s2_s4_have_equal_terminals_under_both_orderings (tests.unit.test_ordering.OrderingTests.test_recorded_s2_s4_have_equal_terminals_under_both_orderings) ... ok
test_external_budget_preserves_all_claims_and_contextual_limitations (tests.unit.test_page_budget.PageBudgetTests.test_external_budget_preserves_all_claims_and_contextual_limitations) ... ok
test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun (tests.unit.test_page_budget.PageBudgetTests.test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun) ... ok
test_missing_budget_relaxed_limit_and_table_inventory_fail_closed (tests.unit.test_page_budget.PageBudgetTests.test_missing_budget_relaxed_limit_and_table_inventory_fail_closed) ... ok
test_missing_or_corrupted_content_pin_fails_the_gate (tests.unit.test_page_reports.PageReportTests.test_missing_or_corrupted_content_pin_fails_the_gate) ... ok
test_reports_pin_content_and_flag_density_without_recutting (tests.unit.test_page_reports.PageReportTests.test_reports_pin_content_and_flag_density_without_recutting) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence (tests.unit.test_prose.ProseTests.test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_deployer_retention_and_production_key_evidence_remain_missing (tests.unit.test_regulator.RegulatorTests.test_deployer_retention_and_production_key_evidence_remain_missing) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_proposed_biometric_fields_define_retrieval_and_distinct_persons (tests.unit.test_regulator.RegulatorTests.test_proposed_biometric_fields_define_retrieval_and_distinct_persons) ... ok
test_remote_scope_and_two_person_exception_follow_both_sources (tests.unit.test_regulator.RegulatorTests.test_remote_scope_and_two_person_exception_follow_both_sources) ... ok
test_versioned_map_pins_sources_without_changing_the_frozen_artifact (tests.unit.test_regulator.RegulatorTests.test_versioned_map_pins_sources_without_changing_the_frozen_artifact) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_claim_coverage_fractions_are_derived_from_real_sites (tests.unit.test_site_controls.SiteControlTests.test_claim_coverage_fractions_are_derived_from_real_sites) ... ok
test_each_real_site_has_a_control_and_mutation_sensitivity (tests.unit.test_site_controls.SiteControlTests.test_each_real_site_has_a_control_and_mutation_sensitivity) ... ok
test_instrumentation_covers_pinned_denominator_without_moving_stages (tests.unit.test_site_controls.SiteControlTests.test_instrumentation_covers_pinned_denominator_without_moving_stages) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

----------------------------------------------------------------------
Ran 100 tests in 32.357s

OK
exit: 0
```

## Recorded command: regulator_v3 / docs_gate

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 23,
  "tagged_tests_percent": 100.0,
  "tests_available": 100,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

## Recorded command: regulator_v3 / evidence_review

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.regulator_review
{
  "map": {
    "path": "AUDIT_PACK/regulator/art12_map.md",
    "sha256": "c4d77176ac1a8cd58612502d45f5269012b4ad324ad319996d121762badc732f"
  },
  "map_version": "3.0",
  "requirement_rows": 11,
  "status_counts": {
    "PARTIAL": 4,
    "NOT_IMPLEMENTED": 7
  },
  "source_count": 17,
  "frozen_changes": [],
  "unchanged_artifact_paths": [
    "WRITEUP.md",
    "data/WRITEUP.pdf",
    "data/writeup_pages.json",
    "data/semantic_repeat_epoch_o.json",
    "data/semantic_metrics_epoch_o.json",
    "data/semantic_metrics_phase_f.json",
    "data/semantic_metrics_v2.json",
    "data/epoch_o_provenance.json",
    "data/repetition_pins_epoch_o.json",
    "data/page_claim_report_closure.json"
  ],
  "frozen_manifest": {
    "path": "data/frozen_evidence_phase_a.json",
    "sha256": "56079d95bd724c0f18a7bff5b330efc4c59fc24dc5b8be8a43182a30259c58ca"
  },
  "frozen_files_checked": 86,
  "paragraph_count": 50,
  "paragraph_pins": {
    "path": "data/regulator_paragraphs_v3.json",
    "sha256": "0349d6d4d72b2721a65ad17fa1209593324d9de8522eb06a9d73405d723ffcb0"
  },
  "artifact_hashes": [
    {
      "path": "WRITEUP.md",
      "sha256": "a6d131e86e3e25f321c565ed16693b24f55620ef25babafb19311e0ea970300f"
    },
    {
      "path": "data/WRITEUP.pdf",
      "sha256": "289b7e74cdf7954c9a79d03ab9f8e90a6008213587b450eb170b8b01b42eae2c"
    },
    {
      "path": "data/writeup_pages.json",
      "sha256": "7a780824a159056353be3a4f75adfb89939e4402b370fe19ca929b9d40767102"
    },
    {
      "path": "data/semantic_repeat_epoch_o.json",
      "sha256": "80b65cd13ddbedba3cb1e804d0f57b6375d96ddc059b742c7614b201e64a8965"
    },
    {
      "path": "data/semantic_metrics_epoch_o.json",
      "sha256": "701c754e016da3e674b955676d28ae02219a8f1df90f01e1f7e2d05ff7009489"
    },
    {
      "path": "data/semantic_metrics_phase_f.json",
      "sha256": "8180271e0db76d04670667c8d1b15191e340315fbe77c2d178d06f94d5d085b0"
    },
    {
      "path": "data/semantic_metrics_v2.json",
      "sha256": "16932a2d7e6d27dd707c5053ede913082535db1f6df0e1101a654cfc38f28657"
    },
    {
      "path": "data/epoch_o_provenance.json",
      "sha256": "fb47a7a282610e324f947d33f540bfa2f1875ce26441286d64e1ba66144d4fab"
    },
    {
      "path": "data/repetition_pins_epoch_o.json",
      "sha256": "e3c42a1285b8f91a6943f12713f2919f9c5afb9a31eb9323ebbf0205a49eed17"
    },
    {
      "path": "data/page_claim_report_closure.json",
      "sha256": "4762a92aa3f44090ae237c5fff16b893032e2aaf1e26213470b5852c0d90af80"
    }
  ],
  "tournament_rerun": false,
  "pdf_rendered": false,
  "discrimination": "FAIL/TIE",
  "recorded_exit": 1,
  "effective_n_semantic": 360,
  "earlier_rejections": 180,
  "latency_verdict": "latency limb unstable",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN",
  "legal_compliance_verified": false
}
exit: 0
```

## Recorded command: regulator_closure / ruff

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

## Recorded command: regulator_closure / mypy

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 84 source files
exit: 0
```

## Recorded command: regulator_closure / unittest

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_distinctness_rejects_forgery_stale_assertion_and_different_context (tests.unit.test_biometric_contract.BiometricContractTests.test_distinctness_rejects_forgery_stale_assertion_and_different_context) ... ok
test_distinctness_rejects_incomplete_or_duplicated_verifier_sets (tests.unit.test_biometric_contract.BiometricContractTests.test_distinctness_rejects_incomplete_or_duplicated_verifier_sets) ... ok
test_distinctness_requires_signed_resolution_not_two_opaque_refs (tests.unit.test_biometric_contract.BiometricContractTests.test_distinctness_requires_signed_resolution_not_two_opaque_refs) ... ok
test_paragraph_pins_resolve_without_relying_on_line_numbers (tests.unit.test_biometric_contract.BiometricContractTests.test_paragraph_pins_resolve_without_relying_on_line_numbers) ... ok
test_passive_camera_active_upload_and_phone_unlock_have_different_screening (tests.unit.test_biometric_contract.BiometricContractTests.test_passive_camera_active_upload_and_phone_unlock_have_different_screening) ... ok
test_unassessed_does_not_activate_biometric_minima_or_prove_exemption (tests.unit.test_biometric_contract.BiometricContractTests.test_unassessed_does_not_activate_biometric_minima_or_prove_exemption) ... ok
test_unknown_active_involvement_or_distance_blocks_assessed_screening (tests.unit.test_biometric_contract.BiometricContractTests.test_unknown_active_involvement_or_distance_blocks_assessed_screening) ... ok
test_use_end_before_start_rejected_across_offsets (tests.unit.test_biometric_contract.BiometricContractTests.test_use_end_before_start_rejected_across_offsets) ... ok
test_use_units_require_their_documented_lifecycle_boundaries (tests.unit.test_biometric_contract.BiometricContractTests.test_use_units_require_their_documented_lifecycle_boundaries) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_display_rounding_retains_pinned_measurements_and_both_crossings (tests.unit.test_closure.ClosureTests.test_display_rounding_retains_pinned_measurements_and_both_crossings) ... ok
test_root_drift_fails_even_when_archived_pdf_and_source_are_valid (tests.unit.test_closure.ClosureTests.test_root_drift_fails_even_when_archived_pdf_and_source_are_valid) ... ok
test_root_writeup_matches_current_archived_source_and_its_pin (tests.unit.test_closure.ClosureTests.test_root_writeup_matches_current_archived_source_and_its_pin) ... ok
test_source_objects_reject_wrong_paths_even_with_the_correct_digest (tests.unit.test_closure.ClosureTests.test_source_objects_reject_wrong_paths_even_with_the_correct_digest) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_b2_obligation_types_and_totals_are_explicit_without_score_changes (tests.unit.test_control_summary.ControlSummaryTests.test_b2_obligation_types_and_totals_are_explicit_without_score_changes) ... ok
test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved (tests.unit.test_control_summary.ControlSummaryTests.test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved) ... ok
test_distinct_sites_and_applications_have_separate_denominators (tests.unit.test_control_summary.ControlSummaryTests.test_distinct_sites_and_applications_have_separate_denominators) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_editorial_budget_is_word_neutral_and_rejects_relaxed_caps (tests.unit.test_editorial.EditorialTests.test_editorial_budget_is_word_neutral_and_rejects_relaxed_caps) ... ok
test_every_repetition_pins_outcomes_without_counting_new_trials (tests.unit.test_editorial.EditorialTests.test_every_repetition_pins_outcomes_without_counting_new_trials) ... ok
test_expected_exit_inventory_scope_and_source_pins_are_explicit (tests.unit.test_editorial.EditorialTests.test_expected_exit_inventory_scope_and_source_pins_are_explicit) ... ok
test_origin_epoch_is_retained_and_missing_reciprocal_edge_fails (tests.unit.test_editorial.EditorialTests.test_origin_epoch_is_retained_and_missing_reciprocal_edge_fails) ... ok
test_pins_ignore_timing_but_detect_terminal_and_attribution_mutations (tests.unit.test_editorial.EditorialTests.test_pins_ignore_timing_but_detect_terminal_and_attribution_mutations) ... ok
test_portable_metric_ids_preserve_every_numerical_payload (tests.unit.test_editorial.EditorialTests.test_portable_metric_ids_preserve_every_numerical_payload) ... ok
test_render_retains_c12_prose_fallback_and_both_tables (tests.unit.test_editorial.EditorialTests.test_render_retains_c12_prose_fallback_and_both_tables) ... ok
test_lineage_overlay_is_reciprocal_and_hash_pinned (tests.unit.test_epoch_o.EpochOTests.test_lineage_overlay_is_reciprocal_and_hash_pinned) ... ok
test_metrics_are_projected_from_new_raw_outputs (tests.unit.test_epoch_o.EpochOTests.test_metrics_are_projected_from_new_raw_outputs) ... ok
test_recorded_runtime_reproduces_zero_without_inflating_denominator (tests.unit.test_epoch_o.EpochOTests.test_recorded_runtime_reproduces_zero_without_inflating_denominator) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_bare_changed_comparison_count_fails_but_raw_output_is_preserved (tests.unit.test_function_granularity.FunctionGranularityTests.test_bare_changed_comparison_count_fails_but_raw_output_is_preserved) ... ok
test_site_function_changes_are_distinct_from_demonstrated_behavior (tests.unit.test_function_granularity.FunctionGranularityTests.test_site_function_changes_are_distinct_from_demonstrated_behavior) ... ok
test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed) ... ok
test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested) ... ok
test_source_extraction_preserves_decorators_and_function_boundary (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_source_extraction_preserves_decorators_and_function_boundary) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_step_requires_strict_simultaneous_change_and_reports_each_state (tests.unit.test_latency_states.LatencyStateTests.test_step_requires_strict_simultaneous_change_and_reports_each_state) ... ok
test_competing_missing_edges_and_cycles_fail (tests.unit.test_lineage.LineageTests.test_competing_missing_edges_and_cycles_fail) ... ok
test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads (tests.unit.test_lineage.LineageTests.test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_multi_fault_order_moves_attribution_without_changing_terminal (tests.unit.test_ordering.OrderingTests.test_multi_fault_order_moves_attribution_without_changing_terminal) ... ok
test_recorded_s2_s4_have_equal_terminals_under_both_orderings (tests.unit.test_ordering.OrderingTests.test_recorded_s2_s4_have_equal_terminals_under_both_orderings) ... ok
test_external_budget_preserves_all_claims_and_contextual_limitations (tests.unit.test_page_budget.PageBudgetTests.test_external_budget_preserves_all_claims_and_contextual_limitations) ... ok
test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun (tests.unit.test_page_budget.PageBudgetTests.test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun) ... ok
test_missing_budget_relaxed_limit_and_table_inventory_fail_closed (tests.unit.test_page_budget.PageBudgetTests.test_missing_budget_relaxed_limit_and_table_inventory_fail_closed) ... ok
test_missing_or_corrupted_content_pin_fails_the_gate (tests.unit.test_page_reports.PageReportTests.test_missing_or_corrupted_content_pin_fails_the_gate) ... ok
test_reports_pin_content_and_flag_density_without_recutting (tests.unit.test_page_reports.PageReportTests.test_reports_pin_content_and_flag_density_without_recutting) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence (tests.unit.test_prose.ProseTests.test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_deployer_retention_and_production_key_evidence_remain_missing (tests.unit.test_regulator.RegulatorTests.test_deployer_retention_and_production_key_evidence_remain_missing) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_proposed_biometric_fields_define_retrieval_and_distinct_persons (tests.unit.test_regulator.RegulatorTests.test_proposed_biometric_fields_define_retrieval_and_distinct_persons) ... ok
test_remote_scope_and_two_person_exception_follow_both_sources (tests.unit.test_regulator.RegulatorTests.test_remote_scope_and_two_person_exception_follow_both_sources) ... ok
test_versioned_map_pins_sources_without_changing_the_frozen_artifact (tests.unit.test_regulator.RegulatorTests.test_versioned_map_pins_sources_without_changing_the_frozen_artifact) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_claim_coverage_fractions_are_derived_from_real_sites (tests.unit.test_site_controls.SiteControlTests.test_claim_coverage_fractions_are_derived_from_real_sites) ... ok
test_each_real_site_has_a_control_and_mutation_sensitivity (tests.unit.test_site_controls.SiteControlTests.test_each_real_site_has_a_control_and_mutation_sensitivity) ... ok
test_instrumentation_covers_pinned_denominator_without_moving_stages (tests.unit.test_site_controls.SiteControlTests.test_instrumentation_covers_pinned_denominator_without_moving_stages) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

----------------------------------------------------------------------
Ran 100 tests in 52.536s

OK
exit: 0
```

## Recorded command: regulator_closure / docs_gate

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 23,
  "tagged_tests_percent": 100.0,
  "tests_available": 100,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

## Recorded command: regulator_closure / evidence_review

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.regulator_review
{
  "map": {
    "path": "AUDIT_PACK/regulator/art12_map.md",
    "sha256": "b07f259c69ead5827e6ff5490724b9b5341ef1b01496b15232ea81e6499e2e6e"
  },
  "map_version": "3.1",
  "artifact_state": "FROZEN",
  "requirement_rows": 11,
  "status_counts": {
    "PARTIAL": 4,
    "NOT_IMPLEMENTED": 7
  },
  "source_count": 17,
  "frozen_changes": [],
  "unchanged_artifact_paths": [
    "WRITEUP.md",
    "data/WRITEUP.pdf",
    "data/writeup_pages.json",
    "data/semantic_repeat_epoch_o.json",
    "data/semantic_metrics_epoch_o.json",
    "data/semantic_metrics_phase_f.json",
    "data/semantic_metrics_v2.json",
    "data/epoch_o_provenance.json",
    "data/repetition_pins_epoch_o.json",
    "data/page_claim_report_closure.json"
  ],
  "frozen_manifest": {
    "path": "data/frozen_evidence_phase_a.json",
    "sha256": "56079d95bd724c0f18a7bff5b330efc4c59fc24dc5b8be8a43182a30259c58ca"
  },
  "frozen_files_checked": 86,
  "paragraph_count": 50,
  "paragraph_pins": {
    "path": "data/regulator_paragraphs_v3.json",
    "sha256": "0349d6d4d72b2721a65ad17fa1209593324d9de8522eb06a9d73405d723ffcb0"
  },
  "artifact_hashes": [
    {
      "path": "WRITEUP.md",
      "sha256": "a6d131e86e3e25f321c565ed16693b24f55620ef25babafb19311e0ea970300f"
    },
    {
      "path": "data/WRITEUP.pdf",
      "sha256": "289b7e74cdf7954c9a79d03ab9f8e90a6008213587b450eb170b8b01b42eae2c"
    },
    {
      "path": "data/writeup_pages.json",
      "sha256": "7a780824a159056353be3a4f75adfb89939e4402b370fe19ca929b9d40767102"
    },
    {
      "path": "data/semantic_repeat_epoch_o.json",
      "sha256": "80b65cd13ddbedba3cb1e804d0f57b6375d96ddc059b742c7614b201e64a8965"
    },
    {
      "path": "data/semantic_metrics_epoch_o.json",
      "sha256": "701c754e016da3e674b955676d28ae02219a8f1df90f01e1f7e2d05ff7009489"
    },
    {
      "path": "data/semantic_metrics_phase_f.json",
      "sha256": "8180271e0db76d04670667c8d1b15191e340315fbe77c2d178d06f94d5d085b0"
    },
    {
      "path": "data/semantic_metrics_v2.json",
      "sha256": "16932a2d7e6d27dd707c5053ede913082535db1f6df0e1101a654cfc38f28657"
    },
    {
      "path": "data/epoch_o_provenance.json",
      "sha256": "fb47a7a282610e324f947d33f540bfa2f1875ce26441286d64e1ba66144d4fab"
    },
    {
      "path": "data/repetition_pins_epoch_o.json",
      "sha256": "e3c42a1285b8f91a6943f12713f2919f9c5afb9a31eb9323ebbf0205a49eed17"
    },
    {
      "path": "data/page_claim_report_closure.json",
      "sha256": "4762a92aa3f44090ae237c5fff16b893032e2aaf1e26213470b5852c0d90af80"
    }
  ],
  "tournament_rerun": false,
  "pdf_rendered": false,
  "discrimination": "FAIL/TIE",
  "recorded_exit": 1,
  "effective_n_semantic": 360,
  "earlier_rejections": 180,
  "latency_verdict": "latency limb unstable",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN",
  "legal_compliance_verified": false
}
exit: 0
```

## Recorded command: regulator_final / ruff

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

## Recorded command: regulator_final / mypy

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 84 source files
exit: 0
```

## Recorded command: regulator_final / unittest

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_distinctness_rejects_forgery_stale_assertion_and_different_context (tests.unit.test_biometric_contract.BiometricContractTests.test_distinctness_rejects_forgery_stale_assertion_and_different_context) ... ok
test_distinctness_rejects_incomplete_or_duplicated_verifier_sets (tests.unit.test_biometric_contract.BiometricContractTests.test_distinctness_rejects_incomplete_or_duplicated_verifier_sets) ... ok
test_distinctness_requires_signed_resolution_not_two_opaque_refs (tests.unit.test_biometric_contract.BiometricContractTests.test_distinctness_requires_signed_resolution_not_two_opaque_refs) ... ok
test_paragraph_pins_resolve_without_relying_on_line_numbers (tests.unit.test_biometric_contract.BiometricContractTests.test_paragraph_pins_resolve_without_relying_on_line_numbers) ... ok
test_passive_camera_active_upload_and_phone_unlock_have_different_screening (tests.unit.test_biometric_contract.BiometricContractTests.test_passive_camera_active_upload_and_phone_unlock_have_different_screening) ... ok
test_unassessed_does_not_activate_biometric_minima_or_prove_exemption (tests.unit.test_biometric_contract.BiometricContractTests.test_unassessed_does_not_activate_biometric_minima_or_prove_exemption) ... ok
test_unknown_active_involvement_or_distance_blocks_assessed_screening (tests.unit.test_biometric_contract.BiometricContractTests.test_unknown_active_involvement_or_distance_blocks_assessed_screening) ... ok
test_use_end_before_start_rejected_across_offsets (tests.unit.test_biometric_contract.BiometricContractTests.test_use_end_before_start_rejected_across_offsets) ... ok
test_use_units_require_their_documented_lifecycle_boundaries (tests.unit.test_biometric_contract.BiometricContractTests.test_use_units_require_their_documented_lifecycle_boundaries) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_display_rounding_retains_pinned_measurements_and_both_crossings (tests.unit.test_closure.ClosureTests.test_display_rounding_retains_pinned_measurements_and_both_crossings) ... ok
test_root_drift_fails_even_when_archived_pdf_and_source_are_valid (tests.unit.test_closure.ClosureTests.test_root_drift_fails_even_when_archived_pdf_and_source_are_valid) ... ok
test_root_writeup_matches_current_archived_source_and_its_pin (tests.unit.test_closure.ClosureTests.test_root_writeup_matches_current_archived_source_and_its_pin) ... ok
test_source_objects_reject_wrong_paths_even_with_the_correct_digest (tests.unit.test_closure.ClosureTests.test_source_objects_reject_wrong_paths_even_with_the_correct_digest) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_b2_obligation_types_and_totals_are_explicit_without_score_changes (tests.unit.test_control_summary.ControlSummaryTests.test_b2_obligation_types_and_totals_are_explicit_without_score_changes) ... ok
test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved (tests.unit.test_control_summary.ControlSummaryTests.test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved) ... ok
test_distinct_sites_and_applications_have_separate_denominators (tests.unit.test_control_summary.ControlSummaryTests.test_distinct_sites_and_applications_have_separate_denominators) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_editorial_budget_is_word_neutral_and_rejects_relaxed_caps (tests.unit.test_editorial.EditorialTests.test_editorial_budget_is_word_neutral_and_rejects_relaxed_caps) ... ok
test_every_repetition_pins_outcomes_without_counting_new_trials (tests.unit.test_editorial.EditorialTests.test_every_repetition_pins_outcomes_without_counting_new_trials) ... ok
test_expected_exit_inventory_scope_and_source_pins_are_explicit (tests.unit.test_editorial.EditorialTests.test_expected_exit_inventory_scope_and_source_pins_are_explicit) ... ok
test_origin_epoch_is_retained_and_missing_reciprocal_edge_fails (tests.unit.test_editorial.EditorialTests.test_origin_epoch_is_retained_and_missing_reciprocal_edge_fails) ... ok
test_pins_ignore_timing_but_detect_terminal_and_attribution_mutations (tests.unit.test_editorial.EditorialTests.test_pins_ignore_timing_but_detect_terminal_and_attribution_mutations) ... ok
test_portable_metric_ids_preserve_every_numerical_payload (tests.unit.test_editorial.EditorialTests.test_portable_metric_ids_preserve_every_numerical_payload) ... ok
test_render_retains_c12_prose_fallback_and_both_tables (tests.unit.test_editorial.EditorialTests.test_render_retains_c12_prose_fallback_and_both_tables) ... ok
test_lineage_overlay_is_reciprocal_and_hash_pinned (tests.unit.test_epoch_o.EpochOTests.test_lineage_overlay_is_reciprocal_and_hash_pinned) ... ok
test_metrics_are_projected_from_new_raw_outputs (tests.unit.test_epoch_o.EpochOTests.test_metrics_are_projected_from_new_raw_outputs) ... ok
test_recorded_runtime_reproduces_zero_without_inflating_denominator (tests.unit.test_epoch_o.EpochOTests.test_recorded_runtime_reproduces_zero_without_inflating_denominator) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_bare_changed_comparison_count_fails_but_raw_output_is_preserved (tests.unit.test_function_granularity.FunctionGranularityTests.test_bare_changed_comparison_count_fails_but_raw_output_is_preserved) ... ok
test_site_function_changes_are_distinct_from_demonstrated_behavior (tests.unit.test_function_granularity.FunctionGranularityTests.test_site_function_changes_are_distinct_from_demonstrated_behavior) ... ok
test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed) ... ok
test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested) ... ok
test_source_extraction_preserves_decorators_and_function_boundary (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_source_extraction_preserves_decorators_and_function_boundary) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_step_requires_strict_simultaneous_change_and_reports_each_state (tests.unit.test_latency_states.LatencyStateTests.test_step_requires_strict_simultaneous_change_and_reports_each_state) ... ok
test_competing_missing_edges_and_cycles_fail (tests.unit.test_lineage.LineageTests.test_competing_missing_edges_and_cycles_fail) ... ok
test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads (tests.unit.test_lineage.LineageTests.test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_multi_fault_order_moves_attribution_without_changing_terminal (tests.unit.test_ordering.OrderingTests.test_multi_fault_order_moves_attribution_without_changing_terminal) ... ok
test_recorded_s2_s4_have_equal_terminals_under_both_orderings (tests.unit.test_ordering.OrderingTests.test_recorded_s2_s4_have_equal_terminals_under_both_orderings) ... ok
test_external_budget_preserves_all_claims_and_contextual_limitations (tests.unit.test_page_budget.PageBudgetTests.test_external_budget_preserves_all_claims_and_contextual_limitations) ... ok
test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun (tests.unit.test_page_budget.PageBudgetTests.test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun) ... ok
test_missing_budget_relaxed_limit_and_table_inventory_fail_closed (tests.unit.test_page_budget.PageBudgetTests.test_missing_budget_relaxed_limit_and_table_inventory_fail_closed) ... ok
test_missing_or_corrupted_content_pin_fails_the_gate (tests.unit.test_page_reports.PageReportTests.test_missing_or_corrupted_content_pin_fails_the_gate) ... ok
test_reports_pin_content_and_flag_density_without_recutting (tests.unit.test_page_reports.PageReportTests.test_reports_pin_content_and_flag_density_without_recutting) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence (tests.unit.test_prose.ProseTests.test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_deployer_retention_and_production_key_evidence_remain_missing (tests.unit.test_regulator.RegulatorTests.test_deployer_retention_and_production_key_evidence_remain_missing) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_proposed_biometric_fields_define_retrieval_and_distinct_persons (tests.unit.test_regulator.RegulatorTests.test_proposed_biometric_fields_define_retrieval_and_distinct_persons) ... ok
test_remote_scope_and_two_person_exception_follow_both_sources (tests.unit.test_regulator.RegulatorTests.test_remote_scope_and_two_person_exception_follow_both_sources) ... ok
test_versioned_map_pins_sources_without_changing_the_frozen_artifact (tests.unit.test_regulator.RegulatorTests.test_versioned_map_pins_sources_without_changing_the_frozen_artifact) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_claim_coverage_fractions_are_derived_from_real_sites (tests.unit.test_site_controls.SiteControlTests.test_claim_coverage_fractions_are_derived_from_real_sites) ... ok
test_each_real_site_has_a_control_and_mutation_sensitivity (tests.unit.test_site_controls.SiteControlTests.test_each_real_site_has_a_control_and_mutation_sensitivity) ... ok
test_instrumentation_covers_pinned_denominator_without_moving_stages (tests.unit.test_site_controls.SiteControlTests.test_instrumentation_covers_pinned_denominator_without_moving_stages) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

----------------------------------------------------------------------
Ran 100 tests in 50.784s

OK
exit: 0
```

## Recorded command: regulator_final / docs_gate

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 23,
  "tagged_tests_percent": 100.0,
  "tests_available": 100,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

## Recorded command: regulator_final / evidence_review

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.regulator_review
{
  "map": {
    "path": "AUDIT_PACK/regulator/art12_map.md",
    "sha256": "bfabd856f7c3c76f16bf83aace206dc67d59c2e69048dc9f3884c0da7c0a75b2"
  },
  "map_version": "3.2",
  "artifact_state": "FROZEN",
  "requirement_rows": 11,
  "status_counts": {
    "PARTIAL": 4,
    "NOT_IMPLEMENTED": 7
  },
  "source_count": 17,
  "frozen_changes": [],
  "unchanged_artifact_paths": [
    "WRITEUP.md",
    "data/WRITEUP.pdf",
    "data/writeup_pages.json",
    "data/semantic_repeat_epoch_o.json",
    "data/semantic_metrics_epoch_o.json",
    "data/semantic_metrics_phase_f.json",
    "data/semantic_metrics_v2.json",
    "data/epoch_o_provenance.json",
    "data/repetition_pins_epoch_o.json",
    "data/page_claim_report_closure.json"
  ],
  "frozen_manifest": {
    "path": "data/frozen_evidence_phase_a.json",
    "sha256": "56079d95bd724c0f18a7bff5b330efc4c59fc24dc5b8be8a43182a30259c58ca"
  },
  "frozen_files_checked": 86,
  "paragraph_count": 50,
  "paragraph_pins": {
    "path": "data/regulator_paragraphs_v3.json",
    "sha256": "0349d6d4d72b2721a65ad17fa1209593324d9de8522eb06a9d73405d723ffcb0"
  },
  "artifact_hashes": [
    {
      "path": "WRITEUP.md",
      "sha256": "a6d131e86e3e25f321c565ed16693b24f55620ef25babafb19311e0ea970300f"
    },
    {
      "path": "data/WRITEUP.pdf",
      "sha256": "289b7e74cdf7954c9a79d03ab9f8e90a6008213587b450eb170b8b01b42eae2c"
    },
    {
      "path": "data/writeup_pages.json",
      "sha256": "7a780824a159056353be3a4f75adfb89939e4402b370fe19ca929b9d40767102"
    },
    {
      "path": "data/semantic_repeat_epoch_o.json",
      "sha256": "80b65cd13ddbedba3cb1e804d0f57b6375d96ddc059b742c7614b201e64a8965"
    },
    {
      "path": "data/semantic_metrics_epoch_o.json",
      "sha256": "701c754e016da3e674b955676d28ae02219a8f1df90f01e1f7e2d05ff7009489"
    },
    {
      "path": "data/semantic_metrics_phase_f.json",
      "sha256": "8180271e0db76d04670667c8d1b15191e340315fbe77c2d178d06f94d5d085b0"
    },
    {
      "path": "data/semantic_metrics_v2.json",
      "sha256": "16932a2d7e6d27dd707c5053ede913082535db1f6df0e1101a654cfc38f28657"
    },
    {
      "path": "data/epoch_o_provenance.json",
      "sha256": "fb47a7a282610e324f947d33f540bfa2f1875ce26441286d64e1ba66144d4fab"
    },
    {
      "path": "data/repetition_pins_epoch_o.json",
      "sha256": "e3c42a1285b8f91a6943f12713f2919f9c5afb9a31eb9323ebbf0205a49eed17"
    },
    {
      "path": "data/page_claim_report_closure.json",
      "sha256": "4762a92aa3f44090ae237c5fff16b893032e2aaf1e26213470b5852c0d90af80"
    }
  ],
  "tournament_rerun": false,
  "pdf_rendered": false,
  "discrimination": "FAIL/TIE",
  "recorded_exit": 1,
  "effective_n_semantic": 360,
  "earlier_rejections": 180,
  "latency_verdict": "latency limb unstable",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN",
  "legal_compliance_verified": false
}
exit: 0
```

## Recorded command: regulator_v3_3 / ruff

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

## Recorded command: regulator_v3_3 / mypy

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 84 source files
exit: 0
```

## Recorded command: regulator_v3_3 / unittest

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_distinctness_rejects_forgery_stale_assertion_and_different_context (tests.unit.test_biometric_contract.BiometricContractTests.test_distinctness_rejects_forgery_stale_assertion_and_different_context) ... ok
test_distinctness_rejects_incomplete_or_duplicated_verifier_sets (tests.unit.test_biometric_contract.BiometricContractTests.test_distinctness_rejects_incomplete_or_duplicated_verifier_sets) ... ok
test_distinctness_requires_signed_resolution_not_two_opaque_refs (tests.unit.test_biometric_contract.BiometricContractTests.test_distinctness_requires_signed_resolution_not_two_opaque_refs) ... ok
test_paragraph_pins_resolve_without_relying_on_line_numbers (tests.unit.test_biometric_contract.BiometricContractTests.test_paragraph_pins_resolve_without_relying_on_line_numbers) ... ok
test_passive_camera_active_upload_and_phone_unlock_have_different_screening (tests.unit.test_biometric_contract.BiometricContractTests.test_passive_camera_active_upload_and_phone_unlock_have_different_screening) ... ok
test_unassessed_does_not_activate_biometric_minima_or_prove_exemption (tests.unit.test_biometric_contract.BiometricContractTests.test_unassessed_does_not_activate_biometric_minima_or_prove_exemption) ... ok
test_unknown_active_involvement_or_distance_blocks_assessed_screening (tests.unit.test_biometric_contract.BiometricContractTests.test_unknown_active_involvement_or_distance_blocks_assessed_screening) ... ok
test_use_end_before_start_rejected_across_offsets (tests.unit.test_biometric_contract.BiometricContractTests.test_use_end_before_start_rejected_across_offsets) ... ok
test_use_units_require_their_documented_lifecycle_boundaries (tests.unit.test_biometric_contract.BiometricContractTests.test_use_units_require_their_documented_lifecycle_boundaries) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_display_rounding_retains_pinned_measurements_and_both_crossings (tests.unit.test_closure.ClosureTests.test_display_rounding_retains_pinned_measurements_and_both_crossings) ... ok
test_root_drift_fails_even_when_archived_pdf_and_source_are_valid (tests.unit.test_closure.ClosureTests.test_root_drift_fails_even_when_archived_pdf_and_source_are_valid) ... ok
test_root_writeup_matches_current_archived_source_and_its_pin (tests.unit.test_closure.ClosureTests.test_root_writeup_matches_current_archived_source_and_its_pin) ... ok
test_source_objects_reject_wrong_paths_even_with_the_correct_digest (tests.unit.test_closure.ClosureTests.test_source_objects_reject_wrong_paths_even_with_the_correct_digest) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_b2_obligation_types_and_totals_are_explicit_without_score_changes (tests.unit.test_control_summary.ControlSummaryTests.test_b2_obligation_types_and_totals_are_explicit_without_score_changes) ... ok
test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved (tests.unit.test_control_summary.ControlSummaryTests.test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved) ... ok
test_distinct_sites_and_applications_have_separate_denominators (tests.unit.test_control_summary.ControlSummaryTests.test_distinct_sites_and_applications_have_separate_denominators) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_editorial_budget_is_word_neutral_and_rejects_relaxed_caps (tests.unit.test_editorial.EditorialTests.test_editorial_budget_is_word_neutral_and_rejects_relaxed_caps) ... ok
test_every_repetition_pins_outcomes_without_counting_new_trials (tests.unit.test_editorial.EditorialTests.test_every_repetition_pins_outcomes_without_counting_new_trials) ... ok
test_expected_exit_inventory_scope_and_source_pins_are_explicit (tests.unit.test_editorial.EditorialTests.test_expected_exit_inventory_scope_and_source_pins_are_explicit) ... ok
test_origin_epoch_is_retained_and_missing_reciprocal_edge_fails (tests.unit.test_editorial.EditorialTests.test_origin_epoch_is_retained_and_missing_reciprocal_edge_fails) ... ok
test_pins_ignore_timing_but_detect_terminal_and_attribution_mutations (tests.unit.test_editorial.EditorialTests.test_pins_ignore_timing_but_detect_terminal_and_attribution_mutations) ... ok
test_portable_metric_ids_preserve_every_numerical_payload (tests.unit.test_editorial.EditorialTests.test_portable_metric_ids_preserve_every_numerical_payload) ... ok
test_render_retains_c12_prose_fallback_and_both_tables (tests.unit.test_editorial.EditorialTests.test_render_retains_c12_prose_fallback_and_both_tables) ... ok
test_lineage_overlay_is_reciprocal_and_hash_pinned (tests.unit.test_epoch_o.EpochOTests.test_lineage_overlay_is_reciprocal_and_hash_pinned) ... ok
test_metrics_are_projected_from_new_raw_outputs (tests.unit.test_epoch_o.EpochOTests.test_metrics_are_projected_from_new_raw_outputs) ... ok
test_recorded_runtime_reproduces_zero_without_inflating_denominator (tests.unit.test_epoch_o.EpochOTests.test_recorded_runtime_reproduces_zero_without_inflating_denominator) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_bare_changed_comparison_count_fails_but_raw_output_is_preserved (tests.unit.test_function_granularity.FunctionGranularityTests.test_bare_changed_comparison_count_fails_but_raw_output_is_preserved) ... ok
test_site_function_changes_are_distinct_from_demonstrated_behavior (tests.unit.test_function_granularity.FunctionGranularityTests.test_site_function_changes_are_distinct_from_demonstrated_behavior) ... ok
test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed) ... ok
test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested) ... ok
test_source_extraction_preserves_decorators_and_function_boundary (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_source_extraction_preserves_decorators_and_function_boundary) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_step_requires_strict_simultaneous_change_and_reports_each_state (tests.unit.test_latency_states.LatencyStateTests.test_step_requires_strict_simultaneous_change_and_reports_each_state) ... ok
test_competing_missing_edges_and_cycles_fail (tests.unit.test_lineage.LineageTests.test_competing_missing_edges_and_cycles_fail) ... ok
test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads (tests.unit.test_lineage.LineageTests.test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_multi_fault_order_moves_attribution_without_changing_terminal (tests.unit.test_ordering.OrderingTests.test_multi_fault_order_moves_attribution_without_changing_terminal) ... ok
test_recorded_s2_s4_have_equal_terminals_under_both_orderings (tests.unit.test_ordering.OrderingTests.test_recorded_s2_s4_have_equal_terminals_under_both_orderings) ... ok
test_external_budget_preserves_all_claims_and_contextual_limitations (tests.unit.test_page_budget.PageBudgetTests.test_external_budget_preserves_all_claims_and_contextual_limitations) ... ok
test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun (tests.unit.test_page_budget.PageBudgetTests.test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun) ... ok
test_missing_budget_relaxed_limit_and_table_inventory_fail_closed (tests.unit.test_page_budget.PageBudgetTests.test_missing_budget_relaxed_limit_and_table_inventory_fail_closed) ... ok
test_missing_or_corrupted_content_pin_fails_the_gate (tests.unit.test_page_reports.PageReportTests.test_missing_or_corrupted_content_pin_fails_the_gate) ... ok
test_reports_pin_content_and_flag_density_without_recutting (tests.unit.test_page_reports.PageReportTests.test_reports_pin_content_and_flag_density_without_recutting) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence (tests.unit.test_prose.ProseTests.test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_deployer_retention_and_production_key_evidence_remain_missing (tests.unit.test_regulator.RegulatorTests.test_deployer_retention_and_production_key_evidence_remain_missing) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_proposed_biometric_fields_define_retrieval_and_distinct_persons (tests.unit.test_regulator.RegulatorTests.test_proposed_biometric_fields_define_retrieval_and_distinct_persons) ... ok
test_remote_scope_and_two_person_exception_follow_both_sources (tests.unit.test_regulator.RegulatorTests.test_remote_scope_and_two_person_exception_follow_both_sources) ... ok
test_versioned_map_pins_sources_without_changing_the_frozen_artifact (tests.unit.test_regulator.RegulatorTests.test_versioned_map_pins_sources_without_changing_the_frozen_artifact) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_claim_coverage_fractions_are_derived_from_real_sites (tests.unit.test_site_controls.SiteControlTests.test_claim_coverage_fractions_are_derived_from_real_sites) ... ok
test_each_real_site_has_a_control_and_mutation_sensitivity (tests.unit.test_site_controls.SiteControlTests.test_each_real_site_has_a_control_and_mutation_sensitivity) ... ok
test_instrumentation_covers_pinned_denominator_without_moving_stages (tests.unit.test_site_controls.SiteControlTests.test_instrumentation_covers_pinned_denominator_without_moving_stages) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

----------------------------------------------------------------------
Ran 100 tests in 123.691s

OK
exit: 0
```

## Recorded command: regulator_v3_3 / docs_gate

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 23,
  "tagged_tests_percent": 100.0,
  "tests_available": 100,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

## Recorded command: regulator_v3_3 / evidence_review

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.regulator_review
{
  "map": {
    "path": "AUDIT_PACK/regulator/art12_map.md",
    "sha256": "7877ebe089057888ea717921ed3a1dfaa25cf4e2b7dd6ec53411b7fdd9caf17a"
  },
  "map_version": "3.3",
  "map_git_blob_oid": "a16b9dfb4e099ad09fdbcf5dd17d138cbe8bf7f7",
  "artifact_state": "FROZEN",
  "requirement_rows": 11,
  "status_counts": {
    "PARTIAL": 4,
    "NOT_IMPLEMENTED": 7
  },
  "source_count": 17,
  "frozen_changes": [],
  "unchanged_artifact_paths": [
    "WRITEUP.md",
    "data/WRITEUP.pdf",
    "data/writeup_pages.json",
    "data/semantic_repeat_epoch_o.json",
    "data/semantic_metrics_epoch_o.json",
    "data/semantic_metrics_phase_f.json",
    "data/semantic_metrics_v2.json",
    "data/epoch_o_provenance.json",
    "data/repetition_pins_epoch_o.json",
    "data/page_claim_report_closure.json"
  ],
  "frozen_manifest": {
    "path": "data/frozen_evidence_phase_a.json",
    "sha256": "56079d95bd724c0f18a7bff5b330efc4c59fc24dc5b8be8a43182a30259c58ca"
  },
  "frozen_files_checked": 86,
  "paragraph_count": 50,
  "paragraph_pins": {
    "path": "data/regulator_paragraphs_v3.json",
    "sha256": "0349d6d4d72b2721a65ad17fa1209593324d9de8522eb06a9d73405d723ffcb0"
  },
  "artifact_hashes": [
    {
      "path": "WRITEUP.md",
      "sha256": "a6d131e86e3e25f321c565ed16693b24f55620ef25babafb19311e0ea970300f"
    },
    {
      "path": "data/WRITEUP.pdf",
      "sha256": "289b7e74cdf7954c9a79d03ab9f8e90a6008213587b450eb170b8b01b42eae2c"
    },
    {
      "path": "data/writeup_pages.json",
      "sha256": "7a780824a159056353be3a4f75adfb89939e4402b370fe19ca929b9d40767102"
    },
    {
      "path": "data/semantic_repeat_epoch_o.json",
      "sha256": "80b65cd13ddbedba3cb1e804d0f57b6375d96ddc059b742c7614b201e64a8965"
    },
    {
      "path": "data/semantic_metrics_epoch_o.json",
      "sha256": "701c754e016da3e674b955676d28ae02219a8f1df90f01e1f7e2d05ff7009489"
    },
    {
      "path": "data/semantic_metrics_phase_f.json",
      "sha256": "8180271e0db76d04670667c8d1b15191e340315fbe77c2d178d06f94d5d085b0"
    },
    {
      "path": "data/semantic_metrics_v2.json",
      "sha256": "16932a2d7e6d27dd707c5053ede913082535db1f6df0e1101a654cfc38f28657"
    },
    {
      "path": "data/epoch_o_provenance.json",
      "sha256": "fb47a7a282610e324f947d33f540bfa2f1875ce26441286d64e1ba66144d4fab"
    },
    {
      "path": "data/repetition_pins_epoch_o.json",
      "sha256": "e3c42a1285b8f91a6943f12713f2919f9c5afb9a31eb9323ebbf0205a49eed17"
    },
    {
      "path": "data/page_claim_report_closure.json",
      "sha256": "4762a92aa3f44090ae237c5fff16b893032e2aaf1e26213470b5852c0d90af80"
    }
  ],
  "tournament_rerun": false,
  "pdf_rendered": false,
  "discrimination": "FAIL/TIE",
  "recorded_exit": 1,
  "effective_n_semantic": 360,
  "earlier_rejections": 180,
  "latency_verdict": "latency limb unstable",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN",
  "legal_compliance_verified": false
}
exit: 0
```
