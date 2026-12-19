# Rule 1 — attacks, design changes and kill conditions

Status: Rules0-14 design review, retained with current implementation annotations.
Planned test identifiers below describe the original design, not the current
suite's execution status. Rules15-24 implemented a bounded tournament and37
baseline tests; exact outputs are in RESULTS. A source-specific difference is
not a global novelty claim.
Every retained proposal names what would kill it.

## P1 — “This is SLSA for agents”

| Object | SLSA build attestation | Proposed WGA decision record |
| --- | --- | --- |
| Subject | Build artifact and build provenance | One action, pinned request, policy and resolver snapshot |
| Producer | Builder/provenance producer under its assurance model | Host recorder with separately appraised evidence authorities |
| Acceptance question | Whether build provenance meets the requested level | Whether this action's valid, bound evidence satisfies its compiled minimum |
| External review | Verify attestation and builder trust | Re-derive a recorded verdict using a self-contained audit pack and separately pinned roots |

Design change: inherit provenance through a resolver instead of claiming to
replace SLSA. Build provenance can be one code-profile evidence item. The live
gate and later audit are the integration to test, not proof of invention.
[F24; F06 is an AAT boundary, not a SLSA absence claim.]

Kill condition: if a SLSA-based host with the same evidence and trust roots
implements the same gate/audit with equivalent cost and error behavior, the
claimed structural advantage is killed. Planned test: T-P1-EQUIVALENT-BASELINE.

## P2 — “Just OPA plus a log”

The proposed categorical defense fails. OPA can return application-defined
structured results, and an integration can anchor and bind those results.
Its decision log is not inherently incapable of evidence references or priced
deferral. “OPA cannot do this” is therefore removed. [F23]

Design change: Cedar evaluates pinned validity predicates, OPA composes their
results, and WGA verifies evidence bindings and audit closure around that result.
No policy language or general policy evaluator is built. The comparison baseline
must be OPA plus the same anchors, witness inputs and action barrier.

Kill condition: if this enriched baseline meets the same closure, false-accept
and throughput gates with no measurable disadvantage, a superiority claim fails.
Original planned identifier: T-P2-OPA-BOUND-LOG. The implemented real OPA bound-log
baseline and semantic sweep are recorded under Rules16/20; both comparisons
remain TIE. This does not imply measured production throughput.

## P3 — “Completeness is just required fields / assertions”

The subset algebra is required-field checking; it is not by itself a new theorem.
The testable system proposal is a pinned evidence inventory, authenticated
re-resolution, actual Cedar predicate results, independent-origin appraisal,
typed costed repair and a separately executable auditor. A required field whose
contents are invalid contributes nothing to the valid-evidence set.

Design change: store validity predicate digest, verdict and authenticated inputs.
The auditor repeats the predicate evaluation rather than trusting `witness_valid`.
Adopted Cedar must be available; a stub cannot satisfy a conformance claim.

Kill condition: a changed predicate, missing operand, junk TTFT budget or forged
validity flag receives VERIFIED/ADMIT. Planned tests: T-D2-JUNK, T-VALIDITY-FLIP,
T-PREDICATE-REPLAY. A zero-false-accept sweep also requires admitting controls.

## P4 — “Deferral just shifts work”

The supplied universal break-even claim is killed. Conditional loss of a wrong
admit is not its expected cost, and DENY has a different opportunity cost.
Milliseconds, dollars and human effort also cannot be added without an explicit
conversion model. The arithmetic counterexample is in DESIGN.md, D4.

Design change: a sealed, versioned economic snapshot defines comparable
expected costs and conversion assumptions. Safety completeness is checked
first. Economic optimization may select DEFER only when all required terms are
known and its expected cost beats both relevant alternatives. It cannot authorize
an incomplete action. If prices or probabilities are unknown, use DENY for
this protocol rather than fabricating a profitable DEFER.

Kill condition: a DEFER is emitted with unknown pricing, inconsistent units,
an inequality that does not hold, or a deferral rate above the configured ceiling.
Planned tests: T-D4-EXPECTED-COST, T-D4-UNKNOWN, T-D5-CEILING.

## P5 — “The minima are arbitrary”

FMEA.md binds every proposed profile item to a named failure class. These are
reasoned hazards, not a fabricated empirical corpus. Their presence does not
prove completeness against unknown failures. Each minimum needs an ablation
where removing that item changes detection of its corresponding failure.

Design change: compile profile minima only from versioned FMEA-linked entries,
predicate bindings and resolver policies. No numeric TTL, latency limit or
deferral ceiling is silently chosen from the landscape examples.

Kill condition: an item has no failure class, or removal leaves its specified
failure undetected without affecting valid controls. Planned tests:
T-PROFILE-FMEA, T-FMEA-ABLATION; empirical calibration NOT_RUN.

## P6 — “Completeness is satisfied by junk”

Existence is not validity. A source signature does not make a payload true.
Resolve the actual object, verify request/policy/nonce and authority bindings,
evaluate the Cedar predicate, and then appraise freshness under a sealed time
snapshot. A human witness also needs a challenge nonce and bounded age.

Design change: an invalid required witness becomes an unmet requirement; an
invalid supplemental item is an integrity issue and can demote the decision.
Neither case is covered by the restricted monotonicity theorem. A trusted
issuer can still sign a lie; THREATS must retain that residual risk.

Kill condition: `ttft_budget=999999` passes a stricter pinned budget predicate,
or changing only a producer's validity flag changes the auditor's outcome.
Planned tests: T-D2-JUNK, T-D8-HUMAN-NONCE, T-VALIDITY-FLIP.

## P7 — “A proposed standard already covers this”

Consistent authenticated history does not itself decide evidence sufficiency.
That scoped distinction survives the RFC 9943 comparison. However, it does not
prove SCITT implementations cannot enforce application-specific acceptance
policies. AAT already covers several mechanisms claimed as empty cells, and
the actual work at2610.00327 already scores malicious-packet acceptance.
[F01, corrected F07, corrected F19]

Design change: use SCITT as an adopted envelope/transparency substrate, AAT
as the record shape, and compare the proposed action gate plus typed repair,
control-origin appraisal and portable audit pack with implemented baselines.
CONTRIBUTIONS records falsifiers instead of asserting a vacant field.

Kill condition: a prior system passes all three operational definitions under
the same trust model, or WGA's positive/negative wire vectors fail. Planned
tests: T-NOVELTY-ROW, T-SCITT, T-AAT-SHAPE. Unknown matrix cells must keep the
novelty gate non-green; they are not evidence of absence.

## Written review result

KILLED: categorical OPA incapability, novelty from subset checking, universal
deferral superiority, missing-AAT-mechanisms premise, no-false-accept prior-art
premise, and “consistent checkpoint = trusted time”.

STRENGTHENED: adopted-policy boundary, cost snapshot, restricted monotonicity,
origin graph, independently pinned auditor inputs and baseline requirements.
This is the pre-build Rule1 review, not the post-experiment circulation pass.
