# D1–D10 — pre-build design decisions

This is the Rules0-14 contract fixed before machine code. The listed identifiers
are the original planned tests; current implemented tests and bounded outcomes
are recorded separately in RESULTS/CONFORMANCE. Unimplemented obligations,
including full L3 and X9, remain explicit.
These changes alter invalid assumptions, not numerical acceptance thresholds.

| id | retained design and rationale | kill condition | planned test |
| --- | --- | --- | --- |
| D1 | DR is the WGA object; transparency receipt is the COSE artifact. AAT session-chain parent and semantic correction parent remain separate. | A corrected/settled DR silently rewrites a parent, or JSON is described as a valid COSE envelope. | T-AAT-PARENT, T-SCITT |
| D2 | Cedar evaluates each pinned predicate against authenticated operands at W2; replay repeats evaluation. Invalid required evidence is absent for completeness. | Junk TTFT budget or forged stored validity yields ADMIT/VERIFIED. | T-D2-JUNK, T-VALIDITY-FLIP |
| D3 | Monotonicity holds for valid, non-denying additions under the same compiled minimum, policy, economic inputs, trust graph and time snapshot. Invalid/conflicting additions are excluded and separately tested. | A permitted addition demotes an admitted set; an invalid addition is mistakenly treated as a permitted addition. | X1, X2 |
| D4 | DEFER is permitted only when a known, common-unit expected-cost comparison favors it. Completeness remains a prerequisite for ADMIT. Unknown economics does not silently become zero. | DEFER with false/unknown break-even, incomparable units, or an incomplete ADMIT justified by economics. | X3, T-D4-UNKNOWN |
| D5 | Each deployment supplies a pinned max_deferral_rate and a workload denominator; no default is invented. Positive controls and goodput accompany the ceiling. | A profile without a ceiling reaches L2/L3, or the runner drops defers/errors from the denominator. | T-D5-CEILING, X9 |
| D6 | Validate resolver SVID under pinned roots AND authorized signing key; bind request nonce, policy, profile and resolution generation. Never infer control independence from a URI or SVID alone. | A rogue key at a legitimate-looking URI is accepted, or replayed resolution satisfies a new action. | X5, T-RESOLUTION-REPLAY |
| D7 | Each profile item cites one FMEA failure_class, a Cedar predicate and resolver authority policy. Analytical hazards stay labelled analytical until observed. | A minimum contains an untraceable item or its ablation cannot expose its stated hazard. | T-PROFILE-FMEA, T-FMEA-ABLATION |
| D8 | Human evidence signs a request-bound nonce and carries appraised max_age; a key or click alone is insufficient. | Missing/reused nonce or expired human evidence is admitted. | T-D8-HUMAN-NONCE |
| D9 | W7 preserves the parent's original witness_set and hashes byte-for-byte. Additional settlement evidence is separate; a corrected executable action starts a fresh resolution generation. | A child replaces parent evidence, changes its request/policy, or pretends a later anchor proves a past pre-execution condition. | T-PARENT-BREAK, T-SETTLEMENT-REPLAY |
| D10 | At L2+, verified inclusion + bound commitment + valid signature + clock policy + an external control origin are required. Cosignatures without time semantics do not satisfy I6. | Own-infrastructure quorum, future timestamp, unrelated imprint or unsigned time satisfies I6. | T-TS-STRIP, T-ANCHOR-BIND, X4 |

## D4 counterexample and replacement comparison

Analytical counterexample, not a measured revenue claim: let conditional
wrong-admit loss be1000 USD, probability of a wrong admit0.001, settlement cost10
USD and expected rework0 USD. The supplied comparison `1000 > 10 + 0` is true,
while expected admit loss is1 USD and settlement costs10 USD. Add a zero-cost
DENY alternative and deferral is even less attractive. If `wrong_admit_cost`
already means expected cost, the probability example does not apply, but the
zero-cost DENY alternative still defeats universal dominance:1000>10 remains
true while0<10. The original “iff” lacks both a cost definition and a comparison
with DENY. The safety gate still forbids an incomplete ADMIT.

Define a versioned economic snapshot with:

* `C_admit = P(wrong|snapshot) * loss_wrong + expected_execution_cost`;
* `C_defer = settle_usd + expected_rework_usd + residual_loss_after_settlement`;
* `C_deny = expected_opportunity_loss_of_deny`.

For comparable known values, `break_even_holds := C_defer < min(C_admit,C_deny)`.
Equality is not superiority. `settle_cost.ms`, `.usd`, `.human` remain separate
components; any common-unit conversion has a pinned rate and assumption source.
A profile policy may choose DENY without estimating an unsafe ADMIT alternative;
then no economic dominance claim is made. These are model-conditional estimates,
not guarantees of realized savings.

## Pure evaluation boundary and freshness

`derive(record, snapshot)` performs no I/O and reads no ambient time, environment
or database. The snapshot must therefore include verified anchor appraisal time,
clock policy, issuer roots, resolver attestations, resolution generations,
predicate binaries/configuration, profile minima and economic inputs.

`decide()` takes a canonical bound input object committing to those inputs.
`policy_digest` is only an identifier; the auditor must possess and authenticate
the actual policy. An input digest alone cannot supply missing economics,
validity operands or origin provenance. I3 is stated over this complete sealed
input, rather than pretending the original five fields determine all decisions.

TTL at action time and TTL at audit time are distinct questions. Audit can mark
evidence STALE as of its sealed appraisal time without rewriting the historical
verdict or deleting its DR. `stale`, `mismatch`, `verified` are mutually exclusive
terminal categories with published precedence; a stale corruption is not a
false acceptance. Parse/schema failure maps to mismatch, not an exception that
shrinks the denominator.

## Independence algorithm and bound

Vertices are appraised control origins, coalescing multiple witnesses from one
origin. Edges indicate correlated control under a pinned model, including common
minting authority or administrative ownership where relevant. Missing provenance
is not a new independent vertex.

For at most six vertices, enumerate subsets exactly. For more vertices, a greedy
independent set is a **lower bound**, not the maximum independent set. Record the
algorithm, vertex count, certified set and bound. A certified lower bound of at
least three can meet the stated minimum; a smaller bound cannot prove failure
of the true maximum and must defer/deny conservatively. Preserve an existing
valid certificate when adding admissible vertices so a changed greedy order
cannot spuriously break D3.

## Missing contract fields that must be added explicitly

The supplied Witnessv1 shape cannot enforce request-bound nonce freshness,
predicate replay, human challenge or per-action re-resolution by itself.
Add versioned resolution metadata containing request/profile/policy digests,
resolution_id, nonce, signer key identifier, provenance reference and authenticated
payload/predicate references. Fields are adopted/pinned interfaces, not
substitutes for SPIFFE, Cedar or COSE.

Add `E_WITNESS_INVALID` to the closed reason enum as requested in D2; every
unmet requirement names its witness_id. Settlement preserves the old set and
introduces a separate settlement_evidence field. The record stores a falsifier
identifier and its authenticated inputs; free text is not a reason-code escape.

No execution machine, crypto wrapper, scheduler, UI or framework SDK is built
before these contract and source prerequisites pass.
