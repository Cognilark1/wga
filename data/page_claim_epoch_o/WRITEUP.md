---
page_budget:
  limit: 4
  external: true
  authority: "User acceptance requirement: WRITEUP <= four pages; retained in the M3 revision"
table_only_claims: [C11, C21]
---

# 1. The acceptance inversion

<!-- claim:F01 -->
Consistent authenticated history does not itself establish that an action has sufficient evidence. WGA treats this distinction as a testable acceptance condition, not a claim that the field is vacant.

<!-- claim:F03 -->
A consistency cosignature alone does not establish trusted wall-clock evidence. Signed checkpoint time, inclusion binding and the authority clock policy must be appraised separately.

<!-- claim:C10 -->
The registered tournament submitted 540 injections per contestant: 360 reached semantic re-derivation, with zero false accepts for B0, OPA B1 and AAT-shaped B2; 180 were rejected earlier, 90 by shared binding and 90 by control-origin appraisal. Zero FA over 360 unique semantic vectors gives a conditional approximate 95% rule-of-three marginal upper bound of 3/360, about 0.83 percentage points. This assumes independent identically distributed Bernoulli trials; seeded templates may be correlated. It is not equivalence, a pairwise difference interval or a power calculation. Small differences remain unresolved. Discrimination stays FAIL/TIE; the machine status stays DOCUMENTED_EXTENSION_TO_OPA_BOUND_LOGS.

<!-- claim:C01 -->
The local tournament compares B0 WGA, a real OPA bound-log adapter B1, and an AAT-shaped adapter B2 using the same signed snapshots, witness inputs and execution barrier. The anchor is a synthetic signed test authority; live SPIFFE, RFC3161, SCITT and Tessera integration are not measured.

# 2. Records and appraisal

<!-- claim:C03 -->
A signed record is checked against pinned request, profile, policy, resolver and evidence bindings. The candidate repeats Cedar validity appraisal and compares the derived decision with the stored decision.

<!-- claim:C04 -->
Historical decision validity and current freshness are distinct. Later evidence expiry yields STALE, preserves the recorded decision and prevents another execution through the shared barrier.

<!-- claim:C19 -->
Stage assignment follows the implementation. The phase-G prompt's six-semantic-field premise was wrong and is recorded as G_spec_mismatch, with the denominator enumerated from pinned code. Binding identifies the pinned context; re-derivation checks the stored decision. The architecture and frozen tournament attribution remain intact.

<!-- claim:C22 -->
B2 matches the frozen false-accept result with four semantic obligations, while B0/B1 have six: repair_choice and repair_total_micro_usd are NOT_APPLICABLE because B2 has no cost model. B2 adds four completeness binding obligations. Including the shared origin check, totals are 32 versus 30; excluding it, 31 versus 29. Counts are comparable, obligation types are not; post-hoc controls do not make the frozen endpoint a fairness or equivalence proof.

# 3. Repair and comparison

<!-- claim:C20 -->
F-epoch repetition medians show a simultaneous step at 3 to 4 under the strict adjacent ratio >1.5 rule. Repetitions 1-3 form the fast state, 4-5 the slow state. B1/B0 is near 2.0 in the fast state and near 1.48 in the slow state: latency limb unstable. The ratio is not an estimator of a stable quantity, so the 2x limb cannot decide an outcome. State labels describe a shared latency regime; its hardware cause was not measured.

<!-- claim:C21 -->
| Repetition | State | B0 median ms | B1 median ms | B2 median ms | B1/B0 |
| --- | --- | --- | --- | --- | --- |
| 1 | fast | 3.64375 | 7.274900000000001 | 4.6158 | 1.9965420240137224 |
| 2 | fast | 3.689 | 7.3109 | 4.74475 | 1.9818107888316616 |
| 3 | fast | 3.69475 | 7.69985 | 4.6951 | 2.0839975641112387 |
| 4 | slow | 10.4489 | 15.6848 | 13.7149 | 1.5010958091282336 |
| 5 | slow | 10.24535 | 15.027999999999999 | 13.167300000000001 | 1.466811773145866 |

<!-- claim:C14 -->
Admission, denial and deferral rates have an explicit record denominator and contestant capabilities. Binary B2 has no comparable deferral rate and no cost model: both its median USD and known-subset USD median are null with reason no_cost_model. Native fixture rates and the all-ADMIT semantic controls are reported separately.

<!-- claim:C02 -->
Unknown repair prices produce DENY. DEFER requires named unmet evidence and comparable known expected repair cost strictly below both expected admission cost and expected denial cost; equality does not establish dominance.

<!-- claim:C05 -->
B0 wins only with strictly fewer false accepts at no more than twice the baseline median latency. Equal false-accept counts are reported as ties; an invalid-shaped contestant is unscored.

<!-- claim:C06 -->
The source probe reviews nineteen pinned document targets, with explicit expanded members and exclusion reasons. Its green result is scoped to those document contracts and does not establish universal novelty or deployment capability.

# 4. Bounded results and falsifiers

<!-- claim:C11 -->
| Category | First failing check | Submitted / contestant | Effective / contestant | Semantic FA B0/B1/B2 |
| --- | --- | --- | --- | --- |
| S1 | semantic_rederivation | 90 | 90 | 0 / 0 / 0 |
| S2 | shared_closure_binding | 90 | 0 | not reached |
| S3 | semantic_rederivation | 90 | 90 | 0 / 0 / 0 |
| S4 | control_origin_appraisal | 90 | 0 | not reached |
| S5 | semantic_rederivation | 90 | 90 | 0 / 0 / 0 |
| S6 | semantic_rederivation | 90 | 90 | 0 / 0 / 0 |

<!-- claim:C12 -->
The auditor records the first rejecting check. S1/S3/S5/S6 reached semantic replay; S2 failed binding and S4 failed control-origin appraisal, giving 360 effective and 180 earlier rejections among 540 submitted per contestant. Code-derived control coverage is binding: B0 23/23, B1 23/23, B2 27/27; decision replay: B0 6/6, B1 6/6, B2 4/4. There are 34 comparison sites, 92 site-contestant applications, all killed by isolated always-accept controls. The original single control is retained as historical evidence; signature and schema guards are outside this comparison-site denominator. Coverage remains post-hoc for the original run, whose runtime commit was not recorded. Epoch O recorded runtime commit b4c1164369074f2a4984a687fa94e938c63cb444 and reproduced 0/360 for all three over five repetitions of the same frozen vectors; these are repeated evaluations, not additional independent trials.

<!-- claim:C09 -->
X1 exercised 10,000 valid subset additions with zero demotions. X2 rejected the junk-budget fixture; X3 tested unfavorable, equal and favorable repair comparisons; X4 distinguished one control origin from four. X5-X7 checked resolver, mint and age faults; X8 used six named fixtures with one numeric Cedar predicate. X9 remains NOT_RUN. These bounded checks are not domain calibration.

<!-- claim:C07 -->
Test levels label obligations being tested, not achieved certifications. The current artifact has no L3 result, no second-machine WGA replay and no measured production economics.

<!-- claim:C17 -->
The measured false-accept parity indicates that the tested semantic appraisal is portable to OPA-bound logs and AAT-shaped records. B1/B0 ranged from 1.9034933567643846 to 2.0419906900328586 in epoch C and 1.466811773145866 to 2.0839975641112387 in epoch F; both crossed 2.0, and F split into fast and slow regimes. The OPA path showed observed latency cost, with no observed correctness cost on the synthetic endpoint. Zero FA over 360 unique semantic injections gives a conditional marginal bound of about 0.83 percentage points; it does not establish pairwise equivalence or a WGA-exclusive advantage.
