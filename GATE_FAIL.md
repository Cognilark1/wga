# Historical engineering check — FAIL (Rule18 PDF)

Rules20-24 authorize continuation. Rule22 fixes the PDF completion race using
Chrome, stable validated temporary bytes and atomic rename. Its exact command
and four-page result are retained in RESULTS.md and verification/rule22/.
This supersedes the stop below without converting the historical FAIL to PASS.

User Rule13: "Gate fails -> GATE_FAIL.md with the cause and stop."

Command: `.venv/Scripts/python.exe check_project.py --phase rule18_pdf`.
Exact command outputs and the FAIL report are pasted in RESULTS.md and retained
under verification/rule18_pdf/. Ruff and strict mypy exited0. The PDF renderer
exited1 with FileNotFoundError because Edge's launcher returned before its child
finished writing data/WRITEUP.pdf. The artifact subsequently appeared and a
read-only inspection counted four pages; this does not make the failed renderer
or the unrun remaining checks PASS.

Required correction: wait for the owned PDF writer's completed output before
reading it, then rerun all changed checks under a fresh verification phase.
At the Rule18 failure, implementation stopped and Rule19 was pending. Rules22-24
subsequently repaired the race, completed the regulator map and recorded local
engineering checks. The historical stop remains FAIL; full L3 and production
compatibility are still unverified.

# Historical pre-build source gate — FAIL

Historical result retained. Rule18 removes the required SINGLE_SOURCE opening,
and Rule15 replaces the all-row absence gate with nineteen scoped inspections.
The old stop is superseded by the user's Rules15-19 authorization; current
engineering checks are recorded separately in RESULTS. This does not promote
the old run to PASS or establish L3 conformance.

Command: the exact PowerShell/Python here-string in RESULTS.md.
Observed process exit:1. Machine-readable historical result is now archived at
data/archive/prebuild_gate_rules0_14.json (Rule23); its contents are unchanged.

## Causes

1. Rule0 forbids SINGLE_SOURCE facts in WRITEUP, but the required opening uses
   the lab's July19 alert date, still sourced only to the lab's own account.
   HF's July16 publication date has separate corroboration; that does not
   corroborate the other endpoint. The required -3.0-day compound claim cannot
   currently satisfy both instructions.
2. The supplied matrix has67 grouped rows. Each still has at least one unknown
   operational boolean. Known prior-art corrections do not establish absence
   elsewhere. Unknowns cannot be coerced to false to obtain a novelty-green input.

## Work retained

TERMINOLOGY, VERIFY, the transcribed matrix, hashed source bodies, seven written
attack responses, D1–D10 corrections, FMEA-linked candidate minima, prior-art
falsifiers and frozen conformance thresholds are committed. No threshold was
lowered; no source-status promotion was fabricated.

## Required changes before further implementation

Obtain independent evidence for the required opening's lab-alert endpoint or
explicitly revise that opening requirement. Complete scoped operational reviews
of matrix rows or explicitly narrow the comparison set. Resolve version-pinned
adopted adapters and remaining fragile citations before claims about them.

At Rules0-14, implementation stopped after the failed source gate. Rules15-24
later added the bounded machine/auditor, synthetic trust adapters, X1-X8 fixtures
and docs checks. X9, the formal model and full L3/second-machine verification
remain NOT_RUN. No public release or push has been made.

## Current research diagnostic: FAIL/TIE (phase F)

`harness.tournament --semantic --require-discrimination --repeat 5 --out data/semantic_repeat_phase_f.json` exited 1. B0-B1 and B0-B2 both remained TIE with zero FA, so the registered discrimination condition failed. The machine status remains DOCUMENTED_EXTENSION_TO_OPA_BOUND_LOGS. B1/B0 crossed 2.0 across repetitions. Exact output is in RESULTS.md and runs/phase_F_full/check_7.txt. Engineering checks are recorded separately; X9 and full L3 are NOT_RUN. The requested A-F follow-up records this failed diagnostic without weakening its threshold.
