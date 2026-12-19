---
map_version: "2.0"
reviewed_on: "2026-12-19"
review_base_commit: "bebef72196aba3c8572bb7a75d2ec5b624ec3f83"
publication_commit: "Resolve with git log -1 --format=%H -- AUDIT_PACK/regulator/art12_map.md"
legal_baseline: "Regulation (EU) 2024/1689; act dated 13 June 2024"
official_journal: "OJ L, 2024/1689, 12.7.2024"
consolidation_status: "Later amendments and corrigenda are not reflected; their effect on mapped provisions is unverified"
---

# Article 12, Article 19 and Article 26(6) evidence map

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
as its use is permitted by relevant law. Both the biometric-identification
definition in Article 3(35) and the remote-system definition in Article 3(41)
must be assessed. The latter says "without their active involvement, typically
at a distance"; distance alone is not a mandatory yes/no classification test.
Annex III point 1(a) excludes biometric verification whose sole purpose is
confirming a person's claimed identity, as distinct from identification;
Article 3(36) defines that one-to-one verification. A local, actively used phone
verification and remote database identification cannot be classified from the
camera's presence alone. Every Article 12(3) row below is conditional on an
assessed Annex III point 1(a) deployment.

Do not restrict the general Article 12 obligation to Annex III: Article 6(1)
also identifies an Annex I product/safety-component route requiring both the
listed-product condition and third-party conformity assessment. Article 6(2-3)
addresses the Annex III route and its exceptions. Deployment classification and
the applicable legal version must be determined before this map is used; WGA
neither classifies a deployment nor establishes that a biometric use is lawful.

This map covers only evidence fields WGA can supply as a component. The legal
obligations concern the high-risk AI system and its responsible provider or
deployer, not WGA independently of that system. Their control over logs must be
established separately for Article 19(1) and Article 26(6).

Reference intended-purpose assumption: a synthetic host executes autonomous
requests and retains decision evidence for later audit; it performs no biometric
identification. This supports structural field mapping only. The actual
provider-declared intended purpose, context and conditions of use under Article
3(12) remain unassessed. Thus every Article 12(2) PARTIAL row still needs a
deployment-specific traceability and purpose assessment.

F15 (Article 12 structure), F16 (Article 19 retention) and F27 (Article 6/Annex
III scope) are CONFIRMED_2PLUS in VERIFY.md. This denotes corroborated published
legal text, not two empirical studies. The Commission and independent FLI
reproductions were fetched and pinned in data/sources/index.json. Article 12
normative paragraphs are at lines 408-417 of
`data/sources/ai_act_service.readable.txt`; Article 19 paragraphs are at lines
408-409 of the separate `data/sources/ai_act_service19.readable.txt`. Article
3(35), 3(36), 3(41) are at lines 251, 252, 257 of
`data/sources/regulator_v2/ai_act_service3_v2.readable.txt`; Article 14(5) is at
lines 223-224 of `data/sources/regulator_v2/ai_act_service14_v2.readable.txt`;
Article 26(6), including its financial-institution paragraph, is at lines
219-220 of `data/sources/regulator_v2/ai_act_service26_v2.readable.txt`.
Summaries and navigation text are not used as the requirements.

F28-F30 corroborate these additional clauses with the separately fetched
independent reproduction. F31 concerns citation/date metadata only: the act is
dated 13 June 2024 and published in OJ L, 2024/1689 on 12 July 2024. That act
date is not a claim about the Parliament or Council voting dates. EUR-Lex
requests returned HTTP 202 without legal text; no authentic OJ copy was fetched.
The FLI publication page and independent encyclopedia corroborate the metadata,
not legal authenticity. The fetched Commission policy page and independent
metadata also identify later amending legislation (F32). Later amendments and
corrigenda are not reflected here; their effect on the mapped clauses has not
been verified. This is a selected baseline evidence map, not consolidated
current law. Resolve its publication commit with the command in the metadata;
the review base is explicitly the preceding commit, not a claimed runtime.

## Field mapping

| Requirement | Purpose / minimum | Present field or evidence | Additional evidence needed | Status |
| --- | --- | --- | --- | --- |
| Article 12(1) | Automatic event recording over system lifetime | `record_id`, `timestamp`, `record_phase`; signed DR and action snapshot | Host lifecycle capture with coverage denominator, durable storage and event boundaries; signing-key origin, issuer/trust-root linkage, custody, rotation and revocation evidence before relying on signatures; a signed individual DR does not prove complete capture | PARTIAL |
| Article 12(2)(a) | Identify situations presenting Article 79(1) risk or substantial modification | `action_detail.wga_ext.reason_code`, `missing_witness`, `witness_valid`, `policy_digest` | Intended-purpose risk taxonomy and modification-event mapping; missing-witness reasons alone do not establish legal risk classification | PARTIAL |
| Article 12(2)(b) | Facilitate Article 72 post-market monitoring | `action_detail.wga_ext.domain`, `request`, `witness_hashes`, `resolver_refs` | Deployment/version linkage, longitudinal collection and the actual post-market monitoring process; signing-key provenance, custody/rotation and trust-root history are missing production assurance | PARTIAL |
| Article 12(2)(c) | Monitor operation referred to in Article 26(5) | `outcome`, `record_phase`, `action_detail.wga_ext.decision`; VERIFIED/STALE/MISMATCH audit output | Operational monitoring, escalation ownership and deployer access; a local audit is not that operating process | PARTIAL |
| Article 12(3)(a) | Conditional: only Annex III point 1(a) deployments; each use's start and end date/time | One DR `timestamp` and synthetic anchor time | Proposed `action_detail.biometric.use_start` and `use_end`, absent here; an anchored decision time is not a complete use period | NOT_IMPLEMENTED |
| Article 12(3)(b) | Conditional: only Annex III point 1(a) deployments; reference database against which input was checked | Resolver pointers are available as a general binding mechanism | Proposed `action_detail.biometric.reference_database_ref` plus immutable version, absent here; a numeric RAG fixture is not a biometric reference database | NOT_IMPLEMENTED |
| Article 12(3)(c) | Conditional: only Annex III point 1(a) deployments; input data whose search led to a match | Payload digests are available as a general binding mechanism | Proposed `action_detail.biometric.matched_input_ref` with authorized retrieval, absent here; an irrecoverable digest does not supply input data | NOT_IMPLEMENTED |
| Article 12(3)(d) | Conditional: only Annex III point 1(a) deployments; identify natural persons verifying results under Article 14(5) | A synthetic `w_human_signoff` fixture | Proposed `action_detail.biometric.verifier_person_refs`: at least two distinct natural persons with competence, training and authority before action/decision on an identification, unless the documented Article 14(5) exception applies; identity and distinct-person count must be verifiable. No such identities are present here | NOT_IMPLEMENTED |
| Article 19(1) | Provider-controlled automatically generated Article 12(1) logs; appropriate-purpose retention of at least six months, unless applicable Union/national law provides otherwise, notably data-protection law | Signed records and immutable historical snapshots in the local experiment | Actual retention configuration, provider-control boundaries, legal overrides and durable retrieval; no retention period is enforced here | NOT_IMPLEMENTED |
| Article 26(6) | Deployer-controlled automatically generated logs; appropriate-purpose retention of at least six months, unless applicable Union/national law provides otherwise, notably data-protection law; relevant financial-institution deployers maintain them within required documentation | Local signed records can be exported | Deployer-control boundaries, applicable purpose, legal override, durable retention/retrieval and financial-services documentation integration; provider retention does not establish deployer retention | NOT_IMPLEMENTED |
| Article 19(2) | Relevant financial-institution providers keep logs within documentation under Union financial services law | Exportable local experiment records | Integration into the institution's required governance/documentation process | NOT_IMPLEMENTED |

All `action_detail.biometric.*` paths above are proposed downstream evidence
fields, not fields emitted by this repository. No biometric data or identities
are included in the synthetic fixtures. The generic execution record's
`principal` identifies a caller, not automatically the natural persons required
by Article 12(3)(d). Re-deriving the decision does not create missing use periods,
reference databases, matched inputs or retention evidence.

## Proposed downstream field contract (not implemented)

The prefix below is `action_detail.biometric`. These are design proposals,
not an extension emitted by the current DR schema. An assessed applicability
record must distinguish outside-scope deployment from missing evidence; null
must never stand in for a required but unresolved value.

| Proposed field | Type / representation | Nullability and validation / access |
| --- | --- | --- |
| `applicability` | Enum `ANNEX_III_1_A`, `OUTSIDE_1_A`, `UNASSESSED`, plus opaque classification-assessment reference | Non-null; only an assessed `ANNEX_III_1_A` record activates the four biometric minimum rows. `UNASSESSED` does not establish exemption |
| `use_start`, `use_end` | RFC 3339 date-time strings with explicit UTC offset | Non-null for an applicable recorded use; end must not precede start. Clock authority and lifecycle boundaries require separate evidence |
| `reference_database_ref` | Object: `resolver_uri` (URI), `version_id` (non-empty string), `snapshot_digest` (64 lowercase hexadecimal SHA-256 characters) | Non-null for applicable use; binds an immutable database version and an authorized resolution pointer, not a digest alone |
| `matched_input_ref` | Object: opaque `resolver_uri`, `payload_digest` (SHA-256), `retrieval_policy_ref` (opaque URI) | Non-null when a search produced a match; null only for an explicitly evidenced no-match result, never an unavailable input. Resolver enforces authenticated role/purpose authorization, records access and applies lawful minimization/retention; public disclosure contains no raw biometric input |
| `verifier_person_refs` | Array of objects: opaque `person_ref` and `verification_receipt_ref` URIs | No null; count distinct resolved natural persons, not aliases or workload identities. Before action/decision on an identification, require at least two competent, trained, authorized natural persons unless a documented exception applies. Empty only for an evidenced no-verification-required event, not missing signoff |
| `oversight_exception_ref` | Nullable opaque URI to a legal applicability assessment | Required when relying on Article 14(5)'s second subparagraph; otherwise null. It must establish the listed purpose and applicable Union/national law's disproportionality determination, not operator self-declaration |

Article 14(5)'s two-person requirement does not apply to the specified law
enforcement, migration, border control or asylum uses **where Union or national
law considers the requirement disproportionate**. A listed use alone is not an
automatic exception. This proposal does not implement or adjudicate that legal
assessment. The synthetic `w_human_signoff` is neither a resolved natural-person
identity nor proof of two distinct qualified verifiers.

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
- [Commission Article 3](../../data/sources/regulator_v2/ai_act_service3_v2.readable.txt), paragraphs 12, 35, 36, 41; [independent reproduction](../../data/sources/regulator_v2/ai_act_independent3_v2.readable.txt).
- [Commission Article 14](../../data/sources/regulator_v2/ai_act_service14_v2.readable.txt), paragraph 5 and its exception; [independent reproduction](../../data/sources/regulator_v2/ai_act_independent14_v2.readable.txt).
- [Commission Article 26](../../data/sources/regulator_v2/ai_act_service26_v2.readable.txt), paragraph 6; [independent reproduction](../../data/sources/regulator_v2/ai_act_independent26_v2.readable.txt).
- [FLI base-text publication metadata](../../data/sources/regulator_v2/ai_act_full_independent_v2.readable.txt) and [independent encyclopedia metadata](../../data/sources/regulator_v2/ai_act_wikipedia_identity_v2.html): citation/date corroboration only, not normative authority.
- [Commission policy context](../../data/sources/regulator_v2/ai_act_commission_policy_v2.html): identifies later legislation; not a consolidated legal text.

The offline tests verify the paragraph inventory, scope distinctions, present
field paths, explicit implementation gaps and hashes of these source bodies.
Passing those tests establishes the integrity of this map, not legal compliance.
