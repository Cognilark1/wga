# Contribution recount: two strong candidates, three contested, two covered

These labels rank investigation priority. STRONG does not mean demonstrated
novelty or superiority. The current bounded tournament gives B0-B1 and B0-B2
TIE on the prescribed false-accept/latency rule; measured results are in RESULTS.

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
