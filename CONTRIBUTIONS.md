# Seven proposed cells — prior-art accounting before novelty claims

Status: candidate deltas. Source statuses are in VERIFY.md; operational matrix
cells remain unknown unless the exact definition has been checked. None of these
rows establishes a globally vacant cell or a superiority result.

| candidate | nearest works / identifiers | candidate delta to test | falsifier | attack |
| --- | --- | --- | --- | --- |
| External-anchor requirement | RFC3161; C2SP tlog-cosignature; AAT-11 §3.2 | Require an appraised external action-bound anchor at the WGA acceptance level, with time semantics distinct from consistency. | An unrelated imprint or operator-only origin is accepted; a baseline already supplies the same obligation. | P7 |
| Typed economic repair | ACS/Agent Hooks pinned commits; ACP2603.18829; OPA decision logs | Identify the unmet evidence item and comparable expected settlement cost while blocking the action. | Unknown prices produce profitable DEFER, or the enriched OPA/ACS baseline is equivalent. | P2, P4 |
| Completeness at action gate | ClaimReceipt2609.01992; AAT-11 §8.5; Cedar | Gate a live action on appraised evidence minima, not just a post-hoc record-completeness assertion. | An invalid required item admits; an existing implementation satisfies the same operational definition. | P3, P5, P6 |
| Corrupted-DR acceptance metric | Actual paper2610.00327, AppendixD.1/TableS21 and D.2; ClaimReceipt2609.01992 | Score whether the portable auditor VERIFIED a corrupted DR, with explicit denominators and valid controls. Do not claim prior art lacks malicious-packet scoring. | False accepts, missing denominator records, or an always-reject auditor passes. | P3, P7 |
| Conformance ladder | SLSAv1.0; AAT-11 identity trust levels; Agent Hooks conformance | Define WGA-specific cumulative action/audit obligations and independent-machine replay. | Levels reuse identity labels as assurance, or a level passes without its evidence. | P1, P7 |
| Witness-age appraisal | RFC3161; AAT-11 freshness/attestation appraisal; TUF expiry (unverified row) | Report historical decision validity and current evidence STALE separately without deleting records. | Audit-time expiry rewrites history or the freshness snapshot is mutable. | P6, P7 |
| Domain transfer with shared trust algebra | Cedar; ClaimReceipt2609.01992; W3C PROV (unverified row) | Reuse one auditor/schema over six FMEA-linked profiles, with controls for domain-specific invalid evidence. | A domain needs an undocumented special case or profile minimum lacks failure provenance. | P3, P5 |

The actual2610.00327 paper describes independently pinned run/root/key context,
malicious opening producers and acceptance measurements. Its trust boundary
remains a necessary comparison, not a missing-feature assertion.

No nearest-neighbour distance is reported while operational bits are unknown.
For a row with u unknown bits, its Hamming distance to (true,true,true) is an
interval from the number of known false bits to that count plus u. The probe
must retain the interval; it cannot fill unknowns with false.

If a prior row satisfies all three operational definitions, the novelty gate
fails and this table must be changed. Even a fully assessed finite table can
only support a scoped comparison with its reviewed rows, not universal novelty.
