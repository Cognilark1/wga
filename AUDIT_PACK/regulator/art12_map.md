---
map_version: "3.3"
artifact_state: "FROZEN"
reviewed_on: "2026-12-20"
review_base_commit: "bebef72196aba3c8572bb7a75d2ec5b624ec3f83"
publication_commit: "c1c1575"
publication_commit_scope: "Map v2 publication commit; separate from the frozen tournament publication commit"
revision_commit: "25d5f34"
revision_commit_scope: "Map v3 revision commit; this v3.3 closure is a later change, not content published at that commit"
source_commit: "1658c2560591c4a494167ea60c0ef29de97c8809"
source_commit_scope: "Exact published v3.2 source on archive/pre-hardening; the v3.3 addition is not contained in that source"
content_pin: "data/regulator_map_v3_3.json"
frozen_tournament_publication_commit: "209d537"
supersedes_manifest: "data/regulator_map_v3_2.json"
paragraph_pins: "data/regulator_paragraphs_v3.json"
legal_baseline: "Regulation (EU) 2024/1689; act dated 13 June 2024"
official_journal: "OJ L, 2024/1689, 12.7.2024"
consolidation_status: "Later amendments and corrigenda are not reflected; their effect on mapped provisions is unverified"
---

# Article 12, Article 19 and Article 26(6) evidence map

This map addresses logging evidence, not a conformity assessment, and the prototype signs synthetic decision records and pins snapshots for local re-derivation.
It has no production lifecycle collector, biometric subsystem or retention
service. PARTIAL means that a field can support a review, not that an obligation is satisfied, while NOT_IMPLEMENTED marks required evidence absent from this artifact.
FROZEN here means hash-pinned by `data/regulator_map_v3_3.json`, not membership
of the 86-file frozen evidence set.

## Scope and source status

The pinned legal text is the Commission service rendering, corroborated by an
independent reproduction. EUR-Lex returned HTTP 202 without legal text, and no authentic OJ copy was fetched. Paragraph hashes establish the identity of those reproductions, not official authenticity
or current consolidation.

Article 12(1) concerns automatic logging over the lifetime of a **high-risk** AI
system, and Article 12(2)(a-c) identifies the purposes those logging capabilities must support. Article 12(3)(a-d) adds specific minimum fields only for the systems
referred to in **Annex III point 1(a)**: remote biometric identification, insofar
as its use is permitted by relevant law. Both the biometric-identification
definition in Article 3(35) and the remote-system definition in Article 3(41)
must be assessed. The latter says "without their active involvement, typically
at a distance", and distance alone is not a mandatory yes/no classification test.
Annex III point 1(a) excludes biometric verification whose sole purpose is
confirming a person's claimed identity, as distinct from identification. Article 3(36) defines that one-to-one verification. A local, actively used phone
verification and remote database identification cannot be classified from the
camera's presence alone. Every Article 12(3) row below is conditional on an
assessed Annex III point 1(a) deployment.

Do not restrict the general Article 12 obligation to Annex III: Article 6(1)
also identifies an Annex I product/safety-component route requiring both the
listed-product condition and third-party conformity assessment. Article 6(2-3)
addresses the Annex III route and its exceptions. Deployment classification and
the applicable legal version must be determined before this map is used. WGA
neither classifies a deployment nor establishes that a biometric use is lawful.

This map covers only evidence fields WGA can supply as a component, and the legal obligations concern the high-risk AI system and its responsible provider or
deployer, not WGA independently of that system. Their control over logs must be
established separately for Article 19(1) (provider retention) and Article 26(6)
(deployer retention). Article 19(2) separately requires relevant financial-institution
providers to maintain logs within financial-services documentation. Article 26(6)'s
second subparagraph does so for relevant financial-institution deployers.

### Active involvement and distance are separate evidence

Article 3(41)'s **without active involvement** condition concerns how a person
participates in the identification, not where the server runs. **Typically at a
distance** describes the usual context, without an absolute distance threshold.
'Typically' qualifies distance only, not active involvement.
The proposed review records both facts and their assessment evidence. Unknown or
missing evidence for either blocks an assessed classification, although a known near
distance alone does not exclude remote identification. Article 3(35)'s identification
purpose and Article 3(36)'s one-to-one, sole-purpose verification exclusion must
also be assessed. These examples screen the described event. They do not assess every use of a mixed-purpose deployment, and Article 6 status and the legality of biometric use remain unassessed.

| Example | Active involvement | Distance context | Proposed assessment of the described use |
| --- | --- | --- | --- |
| Passive camera, reference-database identification | Absent, with evidence | Distant, typical | Remote biometric identification candidate; Annex III 1(a) and permitted-use assessment still required |
| User uploads a KYC photo to a remote server | Present in that identification, with evidence | Distant server; not proof of capture distance | Active involvement prevents this event satisfying the remote definition. KYC may be identification or one-to-one verification: assess the actual comparison/purpose, not the label |
| Actively used phone unlock, solely confirming a claimed identity | Present | Near | One-to-one sole-purpose verification; excluded from Annex III 1(a), not an exemption from every AI Act route |

The offline `harness/biometric_contract.py` checks the proposed evidence structure
and these screening rules. It does not decide a deployment's legal classification.

Reference intended-purpose assumption: a synthetic host executes autonomous
requests and retains decision evidence for later audit without performing biometric identification, which supports structural field mapping only. The actual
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
Each cited normative excerpt has its own path, normalized paragraph text and
SHA-256 in `data/regulator_paragraphs_v3.json`, including separately pinned
independent reproductions. Line numbers are auxiliary locators only; verification
resolves the text pin and fails on changed or ambiguous text. Whitespace is
collapsed for hashing; wording is unchanged. Independent-rendering inline definition expansions are identified as reproduction text, not new requirements, while summaries and navigation text are excluded from the requirements.

F28-F30 corroborate these additional clauses with the separately fetched
independent reproduction. F31 concerns citation/date metadata only: the act is
dated 13 June 2024 and published in OJ L, 2024/1689 on 12 July 2024. That act
date is not a claim about the Parliament or Council voting dates.
The FLI publication page and independent encyclopedia corroborate the metadata,
not legal authenticity. The fetched Commission policy page and independent
metadata also identify later amending legislation (F32). Later amendments and
corrigenda are not reflected here. Their effect on the mapped clauses has not been verified. This is a selected baseline evidence map, not consolidated
current law.

The map v2 publication commit is `c1c1575`; the map v3 revision commit
is `25d5f34`; the frozen tournament publication commit is `209d537`. The
`review_base_commit` (`bebef72`) identifies the WGA artifact baseline used for
the map review, not the commit carrying this map. These historical pointers resolve
on `archive/pre-hardening`. The `source_commit` pointer locates the original published v3.2 source
`1658c25` on the archive branch.
This v3.3 closure retains `data/regulator_map_v3_2.json` as its historical predecessor
and pins its own SHA-256 and Git blob identifier in `data/regulator_map_v3_3.json`.
The blob identifier resolves the exact map bytes without claiming a file contains
its own future commit hash. Neither commit metadata nor a text hash establishes
legal authenticity or a runtime.

## Field mapping

| Requirement | Purpose / minimum | Present field or evidence | Additional evidence needed | Status |
| --- | --- | --- | --- | --- |
| Article 12(1) | Automatic event recording over system lifetime | `record_id`, `timestamp`, `record_phase`; signed DR and action snapshot | Host lifecycle capture with coverage denominator, durable storage and event boundaries; signing-key origin, issuer/trust-root linkage, custody, rotation and revocation evidence before relying on signatures; a signed individual DR does not prove complete capture | PARTIAL |
| Article 12(2)(a) | Identify situations presenting Article 79(1) risk or substantial modification | `action_detail.wga_ext.reason_code`, `missing_witness`, `witness_valid`, `policy_digest` | Intended-purpose risk taxonomy and modification-event mapping; missing-witness reasons alone do not establish legal risk classification | PARTIAL |
| Article 12(2)(b) | Facilitate Article 72 post-market monitoring | `action_detail.wga_ext.domain`, `request`, `witness_hashes`, `resolver_refs` | Deployment/version linkage, longitudinal collection and the actual post-market monitoring process; signing-key provenance, custody/rotation and trust-root history are missing production assurance | PARTIAL |
| Article 12(2)(c) | Monitor operation referred to in Article 26(5) | `outcome`, `record_phase`, `action_detail.wga_ext.decision`; VERIFIED/STALE/MISMATCH audit output | Operational monitoring, escalation ownership and deployer access; a local audit is not that operating process | PARTIAL |
| Article 12(3)(a) | Conditional: only Annex III point 1(a) deployments; each use's start and end date/time | One DR `timestamp` and synthetic anchor time | Proposed `action_detail.biometric.use_unit`, `use_start` and `use_end`, with purpose-specific boundary assessment, absent here; an anchored decision time is not a complete use period | NOT_IMPLEMENTED |
| Article 12(3)(b) | Conditional: only Annex III point 1(a) deployments; reference database against which input was checked | Resolver pointers are available as a general binding mechanism | Proposed `action_detail.biometric.reference_database_ref` with database identity and immutable version, absent here; a numeric RAG fixture is not a biometric reference database | NOT_IMPLEMENTED |
| Article 12(3)(c) | Conditional: only Annex III point 1(a) deployments; input data whose search led to a match | Payload digests are available as a general binding mechanism | Proposed `action_detail.biometric.matched_input_ref` with authorized retrieval, absent here; an irrecoverable digest does not supply input data | NOT_IMPLEMENTED |
| Article 12(3)(d) | Conditional: only Annex III point 1(a) deployments; identify natural persons verifying results under Article 14(5) | A synthetic `w_human_signoff` fixture | Proposed `action_detail.biometric.verifier_person_refs` and signed `distinctness_assertion`: at least two distinct natural persons with competence, training and authority before action/decision on an identification, unless the documented Article 14(5) exception applies; aliases do not establish distinctness. No such identities are present here | NOT_IMPLEMENTED |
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
| `applicability` | Enum `ANNEX_III_1_A`, `OUTSIDE_1_A`, `UNASSESSED`, plus opaque classification-assessment reference | Non-null; only an assessed `ANNEX_III_1_A` record activates the four biometric minimum rows. `UNASSESSED` does not establish exemption. OUTSIDE_1_A deactivates only the four Article 12(3) rows; the general Article 12, 19 and 26(6) rows are unaffected |
| `classification_evidence` | Boolean `identification`, `sole_purpose_verification`, `active_involvement`; distance context enum `NEAR`, `DISTANT`; opaque `assessment_ref` URI | Missing/unknown facts prevent assessed screening. Identification and sole-purpose verification cannot both be asserted for the assessed system's intended purpose. Assert `sole_purpose_verification` only when the assessed system's intended purpose is entirely identity confirmation; a single one-to-one comparison inside an identification system is insufficient. Distance is required evidence, not a mandatory distant outcome; actual deployment/Article 6 assessment remains external |
| `use_ref`, `use_unit`, `boundary_assessment_ref` | Opaque use URI; enum `DETECTION`, `SESSION`, `OPERATING_WINDOW`; opaque boundary/purpose assessment URI | Non-null for an applicable use. The units are proposed operational choices, not statutory enumerations; see selection rules below |
| `use_start`, `use_end` | RFC 3339 date-time strings with explicit UTC offset | Non-null for an applicable recorded use; end must not precede start. Clock authority and lifecycle boundaries require separate evidence |
| `reference_database_ref` | Object: `database_identity` (non-empty string naming the database or managing authority), `resolver_uri` (URI), `version_id` (non-empty string), `snapshot_digest` (64 lowercase hexadecimal SHA-256 characters) | Non-null for applicable use; identity and version_id are required together, bound to the immutable snapshot and authorized resolution pointer. A digest alone does not name the reference database |
| `matched_input_ref` | Object: opaque `resolver_uri`, `payload_digest` (SHA-256), `retrieval_policy_ref` (opaque URI) | Non-null when a search produced a match; null only for an explicitly evidenced no-match result, never an unavailable input. Resolver enforces authenticated role/purpose authorization, records access and applies lawful minimization/retention; public disclosure contains no raw biometric input |
| `verifier_person_refs` | Array of objects: opaque `person_ref` and `verification_receipt_ref` URIs | No null; count distinct resolved natural persons, not aliases or workload identities. Before action/decision on an identification, require at least two competent, trained, authorized natural persons unless a documented exception applies. Empty only for an evidenced no-verification-required event, not missing signoff |
| `distinctness_assertion` | Signed object: trusted `issuer_ref`, `use_ref`, `persons[]` of `person_ref` and scoped non-empty `subject_token`, `identity_resolution_method_ref`, RFC 3339 `issued_at`/`expires_at`, P-256 `signature` over RFC 8785 canonical body | Required when relying on two-person verification; binds exactly the verifier ref set and this use. Verify against an independently configured resolver key and valid time interval; require distinct refs AND distinct resolved subject tokens. A resolver maps aliases of one person to the same token within this assertion scope. No national ID or public hash of it is disclosed |
| `oversight_exception_ref` | Nullable opaque URI to a legal applicability assessment | Required when relying on Article 14(5)'s second subparagraph; otherwise null. It must establish the listed purpose and applicable Union/national law's disproportionality determination, not operator self-declaration |

For an individual bounded search/identification attempt, select `DETECTION` and
record its actual start/end. For an explicitly bounded interaction containing
multiple searches, select `SESSION` only when the purpose assessment explains
that unit and links the searches to it. For continuous cameras, select
`OPERATING_WINDOW` only with documented activation/deactivation or other
purpose-justified boundaries, complete event linkage and coverage; an arbitrary
calendar day is not sufficient. The offline checker pairs those units with
`INDIVIDUAL_SEARCH`, `BOUNDED_SESSION`, `CONTINUOUS_OPERATION` lifecycle evidence
and rejects reversed or timezone-free intervals. It cannot prove that the chosen
boundaries satisfy the legal meaning of each use, that every event is linked or
that a running window has been closed. Missing ends remain missing evidence.

Opaque person URIs alone prove no distinctness. A resolver's signed assertion must be resolvable to its identity-resolution method and supporting evidence through authorized access. It must be scoped to this use and subject to issuer/key custody, rotation and revocation review. The offline checker rejects forged assertions,
expired assertions, a different use/ref set and two aliases carrying the same
subject token. Distinct tokens are an attestation, not independent proof of
identity: a dishonest resolver can invent them. Qualification, independent
verification and lawful identity processing remain additional evidence, not
properties established by the signature or this prototype.

Article 14(5)'s two-person requirement does not apply to the specified law
enforcement, migration, border control or asylum uses **where Union or national
law considers the requirement disproportionate**. A listed use alone is not an
automatic exception. This proposal does not implement or adjudicate that legal
assessment. The synthetic `w_human_signoff` is neither a resolved natural-person
identity nor proof of two distinct qualified verifiers.

## Failure mode

This mapping fails as evidence of compliance if the host omits events, a resolver's signed payload is false, timestamps lack a validated independent time source, personal-data access cannot be justified, or stored records cannot be retrieved for the applicable period. Cryptographic binding and semantic replay
can detect specified inconsistencies in supplied records; they do not prove
payload truth, complete lifecycle capture, lawful biometric use or legal
conformity. A reviewer must inspect the missing operational evidence in each row.
This map fails if a reviewer treats the proposed contract as implemented.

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
field paths, explicit implementation gaps and source/paragraph hashes. They also exercise UNASSESSED row activation, missing active-involvement/distance evidence, known near distance and unit/interval errors. Signed distinctness assertions are tested for aliases and signature faults. Separate tests reject context mismatches. These are proposed-contract semantics;
they do not implement a biometric collector or certify a legal interpretation.
Passing those tests establishes the integrity of this map, not legal compliance.
