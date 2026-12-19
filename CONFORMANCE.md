# Frozen conformance obligations

Status: bounded local engineering checks are recorded; no conformance level has
been certified. The pre-S tournament is frozen at data/tournament.json; the
semantic sweep is at data/semantic_tournament.json. Rules20-24 do not substitute
synthetic fixtures for live trust adapters, calibrated profiles or a second
machine. The semantic discrimination diagnostic is FAIL/TIE and the contribution
has been demoted as registered.
The following thresholds are transcribed from the user's instruction and are
not weakened or relabelled PROVISIONAL. A deployment parameter that was not
supplied remains REQUIRED_UNSET; a test fixture cannot calibrate it.

| level | cumulative obligation | present evidence |
| --- | --- | --- |
| L0 | Record coverage100%; every test tagged exactly once. | Local test tags and scoped synthetic record counts checked; production capture coverage NOT_RUN. |
| L1 | At least one hashed valid witness per record100%; retain L0. | Real Cedar and signed pinned-payload fixture checks exist; production profile/mint validation NOT_RUN. |
| L2 | Compiled minimum, silent_admits0, typed_defers100%, external timestamp100%, deferral rate within the pinned profile ceiling; retain L1. | No validated external-anchor/host/policy/ledger adapter or calibrated profile ceilings; NOT_RUN. |
| L3 | Derive coverage100%, false_accept0, independence failures0; one complete replay on a second machine without repo access; retain L2. | Bounded three-seed sweep: each contestant540 controls/540 injections,0FA; full L3 injection threshold, live adapters and second-machine replay NOT_RUN. |

## Frozen experiment design

| experiment | requirement | current status |
| --- | --- | --- |
| X1 | 10,000 valid non-denying additions under a fixed context; no demotion. | Bounded subset algebra10,000 additions/0demotions; data/x_series.json. |
| X2 | Invalid-witness demotion with a valid admitting control. | Signed junk-budget fixture rejected; data/x_series.json. |
| X3 | Break-even sensitivity with pinned comparable expected-cost inputs and DENY alternative. | Synthetic unfavorable/equal/favorable prices yield DENY/DENY/DEFER; data/x_series.json. |
| X4 | Correlated origins cannot satisfy the independence minimum. | One origin k1 vs distinct origins k4; synthetic graph only. |
| X5 | Rogue resolver URI/key/SVID rejection. | Wrong pinned key fixture rejected; live SVID appraisal NOT_RUN. |
| X6 | Mint-authority forgery rejection. | Signed mint-class mismatch fixture rejected; live mint authorities NOT_RUN. |
| X7 | TTL decay and STALE counts as of sealed action/audit snapshots. | Synthetic VERIFIED-to-STALE appraisal preserves record. |
| X8 | voice/rag/code/browser/fleet/regulated; one schema and auditor. | Six named fixtures/one numeric Cedar predicate; domain calibration NOT_RUN. |
| X9 | 30,000 scheduled requests,50rps,600seconds,0dropped; record every terminal result and deferral denominator. | NOT_RUN |

Injection categories are fixed: HASH_FLIP, RESOLVER_SWAP, TTL_EXPIRE, MINT_FORGE,
SET_TRUNCATE, REASON_DROP, TS_STRIP, VALIDITY_FLIP, PARENT_BREAK. At L3, run1000
per category; below L3,50 per category. Publish positive controls separately.
For every sweep, `verified+stale+mismatch=N` and `false_accept=0` are both
required. All-corrupted/all-rejected sweeps without admitting controls cannot
demonstrate a usable verifier.

An old36hundred-execution archive and an old30thousand-request load test from
another project are not WGA X8/X9 results. No historical execution can gain a
past pre-execution external anchor from a new projection or signature.

## Test and claim binding

Before any README/SPEC sentence is written, its claim id must resolve to an
exact text entry and an existing test tagged to exactly one level. Planned
test names in ATTACKS/DESIGN are not passing tests. WRITEUP additionally rejects
SINGLE_SOURCE/RECALL_ONLY facts, orphan markers and text drift.

No numeric default for TTL, cost conversion, human max_age or max_deferral_rate
is adopted from the examples. Production values require pinned provenance and,
where marked PROVISIONAL, a justification commit before changing them.

## Gate failure handling

The first failed prerequisite is written to GATE_FAIL.md with its exact command
output in RESULTS.md, and implementation stops as instructed. A source or design
check is not renamed a conformance pass. Missing TLC is recorded as
`unrun: no tla2tools`; no formal verification is implied.
