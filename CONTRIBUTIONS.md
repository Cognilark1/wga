# Portable semantic appraisal at measured parity

## Rule20 pre-registration (before semantic results)

Seeds are fixed at 20261219, 20261220 and 20261221. Each S1-S6 category has
30 original controls and 30 operator-re-signed injections per seed. Every
contestant audits identical post-attack bytes against the same independently
pinned snapshot, roots and execution barrier. B2 receives a renewed completeness
statement and its full re-check; B1 retains real, pinned OPA policy replay.

The hypotheses, not expected outcomes, are: S1 RESIGNED_VERDICT may expose B2;
S2 SET_TRUNCATE_RESIGN may expose B2/B1; S3 INDEPENDENCE_COLLAPSE,
S4 ANCHOR_DECLARED_ONLY, S5 BREAK_EVEN_FORGED and S6 CHEAPER_REPAIR_EXISTS may
expose B1/B2. Existing shared checks will not be removed to obtain discrimination.
An integrity/signature-only rejection is distinguished from a semantic rejection.

Kill condition: if B0, B1 and B2 all have zero false accepts in all six categories
across all three seeds, the contribution becomes **documented extension to
OPA-bound logs** and WRITEUP is rewritten. If B0 has zero false accepts everywhere
and B1 has at least one in a semantic category, semantic re-derivation remains a
candidate contribution, subject to the unchanged latency rule. Any B0 false
accept defeats the tested B0 assurance claim. B0 wins only at strictly fewer
false accepts and no more than 2x the baseline median_ms. More than 2x latency
is reported as technically correct, practically expensive, not a win.

`--require-discrimination` is a research diagnostic and exits1 when every
comparison is TIE. The user's Rules20-24 explicitly require writing a TIE and
then completing PDF, archive and Art12 work; that diagnostic does not stop those
authorized steps or become a conformance PASS.

## Historical candidate recount: two strong, three contested, two covered

These labels rank investigation priority. STRONG does not mean demonstrated
novelty or superiority. The current bounded tournament gives B0-B1 and B0-B2
TIE on the prescribed false-accept/latency rule; measured results are in RESULTS.

## Current outcome: bounded null and portable appraisal

The registered machine status stays DOCUMENTED_EXTENSION_TO_OPA_BOUND_LOGS and
discrimination stays FAIL/TIE. Semantic appraisal is portable to OPA-bound logs
and AAT-shaped records at measured false-accept parity on the tested synthetic
endpoint; the OPA path pays observed latency cost, with no observed correctness
cost. This is a measured transfer result, not a claim of full feature equivalence.

Actual auditor attribution separates 540 submitted injections from 360 effective
semantic injections per contestant. S2's 90 were rejected by shared binding and
S4's 90 by control-origin appraisal; S1/S3/S5/S6 reached semantic replay. All
three had zero false accepts on those 360 effective vectors. The rule-of-three
gives an approximate marginal 95% upper bound of 3/360, about 0.83 percentage
points, conditional on independent identically distributed Bernoulli trials.
Seeded templates may be correlated. This is neither proof of equivalence nor a
power calculation or confidence interval for pairwise differences. Smaller
differences remain unresolved; five repeated audits do not increase the unique N.

Five fresh-process W8 repetitions in data/latency_phase_c.json gave B1/B0
min/median/max 1.9034933567643846 / 1.9124562621683074 / 2.0419906900328586,
so the latency limb is unstable. B2/B0 stayed inside 2x. No latency win follows
from zero-FA parity, and the threshold remains unchanged.

## Rule20 measured outcome (historical): registered status applied

The pre-registered sweep gave all three contestants zero false accepts in every
S1-S6 cell across all three seeds: 540 original controls and 540 injections per
contestant, 30 of each per category per seed. Every original was VERIFIED and
admitted through the barrier. Every injection had valid record/anchor signatures
and a renewed, re-checked completeness statement. S1/S3/S5/S6 also passed shared
closure and were rejected by decision replay; S2 failed pinned set binding and
S4 failed the common anchor control-origin requirement.

The contribution is now **documented extension to OPA-bound logs**, as required
by the registered kill. The investigation labels below are historical candidate
priorities, not surviving exclusive-capability claims. Both B0 and real OPA B1
now replay the cheapest offered repair route; B2 retains its strongest binary
completeness/decision check. No baseline check was removed. The six semantic
categories do not establish a WGA-exclusive re-derivation advantage.

W8 audit medians from this sweep are B0 2.06195 ms, B1 13.5471 ms and B2
2.6494 ms. They exclude common capture/signing, fixture minting and the barrier;
they cannot be compared directly with the older W1-W4 plus W8 medians. Equal
false accepts remain TIE irrespective of those timing differences.

| candidate | status | nearest works | proposed delta | falsifier |
| --- | --- | --- | --- | --- |
| Costed repair and break-even | STRONG | OPA decision logs; ACS/Agent Hooks; AAT-11 ?8.5 | Bind named unmet evidence and comparable expected repair costs to the blocked decision; unknown economics means DENY. | Enriched OPA offers the same behavior at the same error rate/cost, or DEFER is chosen with unknown prices or a false inequality. Current B1 has matching repair behavior, so no measured exclusive capability is established. |
| Control-origin appraisal | STRONG | SPIFFE trust domains; C2SP cosigning; AAT-11 recording independence | Appraise correlated administrative control origins, not witness/URI/key counts, under a pinned graph. | A one-origin evidence set satisfies the required independent-origin minimum, or a baseline already performs the same appraisal with equivalent outcomes. Current baselines deliberately share this appraisal. |
| Predicate replay | CONTESTED | Fixed-Key Typed Audit Programs2610.00327; ClaimReceipt2609.01992; Cedar | Re-evaluate authenticated validity inputs for an action gate and compare the stored decision, retaining exact policy versions. | Missing operands or changed policy produces VERIFIED; an existing typed audit program meets the same contract. |
| L0-L3 conformance ladder | CONTESTED | SLSAv1.0; AAT-11 ??13.1-13.6; Agent Hooks conformance | Assign cumulative WGA obligations with explicit frozen thresholds and tagged tests. | A level passes without its required evidence; identity trust levels are confused with conformance. No WGA level is certified here. |
| Portable pack and second-machine audit | CONTESTED | AAT-11 ??6.3,8.5,13; ClaimReceipt; Fixed-Key Typed Audit Programs | Export exact records, snapshots, roots and verifier inputs for review without operator repository access. | A second machine cannot independently reproduce the verdicts, or omitted evidence silently verifies. Second-machine replay remains NOT_RUN. |
| External anchor | COVERED | RFC3161; C2SP checkpoint cosignatures; RFC9943/9942; AAT-11 ?3.2 | Adopt verified authority/signature/inclusion/time mechanisms; specify the required trust boundary. | An unrelated imprint, operator-only declaration or bare quorum passes. The tournament uses a labelled synthetic signed anchor, not these production adapters. |
| Completeness statement | COVERED | AAT-11 ?8.5 and ?14.7; ClaimReceipt | Adopt scope/as_of/count/root and retain falsifiability of omission claims. | Scope/count/root mismatch verifies or a statement is treated as proof of source truth. B2 implements the bounded single-record AAT-shaped comparison. |

The tournament is the deliverable that tests these deltas. B1 is an actual OPA
engine with bound evidence and the same barrier, not an unbound log straw man.
B2 is our AAT-shaped comparison adapter; its behavior does not describe all AAT
implementations. Hostile re-derivation and malicious-packet scoring are already
present in the reviewed prior work and are not claimed as absent.

Nineteen document targets, expanded catalog entities and deployed systems are
different units. The scoped probe checks zero unknown in-scope operational bits
and zero all-three collisions in reviewed documents; it does not certify global
novelty or infer unreviewed integration capabilities.
