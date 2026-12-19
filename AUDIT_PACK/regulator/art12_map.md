# Article 12 and Article 19 evidence map

This map addresses logging evidence, not a conformity assessment. The prototype
has signed synthetic decision records, pinned snapshots and local re-derivation;
it has no production lifecycle collector, biometric subsystem or retention
service. PARTIAL means that a field can support a review, not that an obligation
is satisfied. NOT_IMPLEMENTED marks required evidence absent from this artifact.

## Scope and source status

Article 12(1) concerns automatic logging over the lifetime of a **high-risk** AI
system. Article 12(2)(a-c) identifies the purposes those logging capabilities must
support. Article 12(3)(a-d) adds specific minimum fields only for the systems
referred to in **Annex III point 1(a)**: remote biometric identification, insofar
as its use is permitted by relevant law. That point excludes biometric
verification whose sole purpose is confirming a person's claimed identity.
Do not apply the biometric field list to every high-risk system.

Do not restrict the general Article 12 obligation to Annex III: Article 6(1)
also identifies an Annex I product/safety-component route requiring both the
listed-product condition and third-party conformity assessment. Article 6(2-3)
addresses the Annex III route and its exceptions. Deployment classification and
the applicable legal version must be determined before this map is used; WGA
neither classifies a deployment nor establishes that a biometric use is lawful.

F15 (Article 12 structure), F16 (Article 19 retention) and F27 (Article 6/Annex
III scope) are CONFIRMED_2PLUS in VERIFY.md. This denotes corroborated published
legal text, not two empirical studies. The Commission and independent FLI
reproductions were fetched and pinned in data/sources/index.json. Article 12
normative paragraphs are at lines 408-417 of the pinned Commission readable
file; Article 19 paragraphs are at lines 408-409. Summaries and navigation text
are not used as the requirements.

## Field mapping

| Requirement | Purpose / minimum | Present field or evidence | Additional evidence needed | Status |
| --- | --- | --- | --- | --- |
| Article 12(1) | Automatic event recording over system lifetime | `record_id`, `timestamp`, `record_phase`; signed DR and action snapshot | Host lifecycle capture with coverage denominator, durable storage and event boundaries; a signed individual DR does not prove complete capture | PARTIAL |
| Article 12(2)(a) | Identify situations presenting Article 79(1) risk or substantial modification | `action_detail.wga_ext.reason_code`, `missing_witness`, `witness_valid`, `policy_digest` | Intended-purpose risk taxonomy and modification-event mapping; missing-witness reasons alone do not establish legal risk classification | PARTIAL |
| Article 12(2)(b) | Facilitate Article 72 post-market monitoring | `action_detail.wga_ext.domain`, `request`, `witness_hashes`, `resolver_refs` | Deployment/version linkage, longitudinal collection and the actual post-market monitoring process | PARTIAL |
| Article 12(2)(c) | Monitor operation referred to in Article 26(5) | `outcome`, `record_phase`, `action_detail.wga_ext.decision`; VERIFIED/STALE/MISMATCH audit output | Operational monitoring, escalation ownership and deployer access; a local audit is not that operating process | PARTIAL |
| Article 12(3)(a) | Each use's start and end date/time, only Annex III point 1(a) | One DR `timestamp` and synthetic anchor time | Proposed `action_detail.biometric.use_start` and `use_end`, absent here; an anchored decision time is not a complete use period | NOT_IMPLEMENTED |
| Article 12(3)(b) | Reference database against which input was checked, only Annex III point 1(a) | Resolver pointers are available as a general binding mechanism | Proposed `action_detail.biometric.reference_database_ref` plus immutable version, absent here; a numeric RAG fixture is not a biometric reference database | NOT_IMPLEMENTED |
| Article 12(3)(c) | Input data whose search led to a match, only Annex III point 1(a) | Payload digests are available as a general binding mechanism | Proposed `action_detail.biometric.matched_input_ref` with authorized retrieval, absent here; an irrecoverable digest does not supply input data | NOT_IMPLEMENTED |
| Article 12(3)(d) | Natural persons verifying results under Article 14(5), only Annex III point 1(a) | A synthetic `w_human_signoff` fixture | Proposed `action_detail.biometric.verifier_person_refs`, absent here; a workload identity or synthetic signoff does not establish a natural person's identity | NOT_IMPLEMENTED |
| Article 19(1) | Provider-controlled automatically generated Article 12(1) logs; appropriate-purpose retention of at least six months, unless applicable Union/national law provides otherwise, notably data-protection law | Signed records and immutable historical snapshots in the local experiment | Actual retention configuration, provider-control boundaries, legal overrides and durable retrieval; no retention period is enforced here | NOT_IMPLEMENTED |
| Article 19(2) | Relevant financial-institution providers keep logs within documentation under Union financial services law | Exportable local experiment records | Integration into the institution's required governance/documentation process | NOT_IMPLEMENTED |

All `action_detail.biometric.*` paths above are proposed downstream evidence
fields, not fields emitted by this repository. No biometric data or identities
are included in the synthetic fixtures. The generic execution record's
`principal` identifies a caller, not automatically the natural persons required
by Article 12(3)(d). Re-deriving the decision does not create missing use periods,
reference databases, matched inputs or retention evidence.

## Failure mode

This mapping fails as evidence of compliance if the host omits events, a
resolver's signed payload is false, timestamps lack a validated independent time
source, personal-data access cannot be justified, or stored records cannot be
retrieved for the applicable period. Cryptographic binding and semantic replay
can detect specified inconsistencies in supplied records; they do not prove
payload truth, complete lifecycle capture, lawful biometric use or legal
conformity. A reviewer must inspect the missing operational evidence in each row.

## Pinned sources

- [Commission Article 12](../../data/sources/ai_act_service.readable.txt), paragraphs 1, 2(a-c), 3(a-d); [independent reproduction](../../data/sources/ai_act_independent.readable.txt).
- [Commission Article 19](../../data/sources/ai_act_service19.readable.txt), paragraphs 1-2; [independent reproduction](../../data/sources/ai_act_independent19.readable.txt).
- [Commission Article 6](../../data/sources/ai_act_service6.readable.txt), paragraphs 1-3; [independent reproduction](../../data/sources/ai_act_independent6.readable.txt).
- [Commission Annex III](../../data/sources/ai_act_service_annex3.readable.txt), point 1(a); [independent reproduction](../../data/sources/ai_act_independent_annex3.readable.txt).

The offline tests verify the paragraph inventory, scope distinctions, present
field paths, explicit implementation gaps and hashes of these source bodies.
Passing those tests establishes the integrity of this map, not legal compliance.
