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
