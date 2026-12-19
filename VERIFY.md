# Rule 0 — source register

Review date: 2026-12-19. Source bodies, requested/final URLs, retrieval times,
HTTP statuses and SHA-256 digests are in `data/sources/index.json`. The digest
preserves what was fetched; it does not establish that a page is true.

`CONFIRMED_2PLUS` means the stated proposition is supported by two independent
originators fetched during this turn. Two pages, versions, mirrors, official
repositories or papers by the same originating group do not meet that rule.
An authoritative normative source can still be `SINGLE_SOURCE`. This does not
make it unreliable; it does prevent its use in WRITEUP under the requested rule.
Compound claims take the weakest necessary component's status.

`used_in` lists actual downstream use, including design documents. The Rule18
WRITEUP uses corroborated F01/F03 and locally tested claims. SINGLE_SOURCE and
RECALL_ONLY findings stay outside WRITEUP; historical prerequisite failures are
retained in RESULTS.
Statements labelled CONTRADICTED are retained here as rejected inputs; only
their corrected alternatives can enter later documents.

| fact_id | claim / corrected finding | sources[] | status | used_in |
| --- | --- | --- | --- | --- |
| F01 | Consistent authenticated history does not itself establish sufficiency of payload evidence. RFC 9943 §3 defines non-equivocation and §9.2 separates statement accuracy; ClaimReceipt's abstract distinguishes sufficiency and coverage from generic hash-linked logs. | rfc9943, claimreceipt | CONFIRMED_2PLUS | TERMINOLOGY, ATTACKS, WRITEUP |
| F02 | A SCITT transparency receipt is a COSE object; a WGA DR is payload, not that receipt. RFC 9943 §§3,6,7 and RFC 9942 define the wire boundary. The RFCs share originators, so this is one independent source group. | rfc9943, rfc9942 | SINGLE_SOURCE | TERMINOLOGY |
| F03 | A consistency cosignature alone does not supply trusted wall-clock evidence. Timestamped checkpoint and timestamp-free subtree cosignatures differ; RFC 3161 separately requires a trustworthy time source and token verification. | c2sp_cosign, c2sp_checkpoint, rfc3161 | CONFIRMED_2PLUS | TERMINOLOGY, ATTACKS, WRITEUP |
| F04 | C2SP identifies cosigners as checkpoint/subtree signers; its witnesses are consistency-checking cosigners. WGA's evidence-item meaning must be distinguished. | c2sp_cosign, c2sp_checkpoint, c2sp_policy | SINGLE_SOURCE | TERMINOLOGY |
| F05 | RFC 3161 §2.1 requires a trustworthy time source; §2.2 requires checking token fields, signature and requested imprint. It proves a time bound on a datum, not execution or truth of its content. | rfc3161 | SINGLE_SOURCE | TERMINOLOGY, ATTACKS |
| F06 | AAT-11 is dated 21 November 2026. §3.1 mandatory fields, §3.2 signature/external_timestamp, §7.3 decision details are pinned. AAT trust levels classify identity/authentication, not WGA conformance. | aat11 | SINGLE_SOURCE | TERMINOLOGY |
| F07 | Rejected landscape claim: AAT lacks external anchoring, completeness and independent re-derivation concepts. AAT §§3.2,6.3,8.5,13,13.6,14.7 already describe anchoring, completeness statements, reproducibility and false completeness claims. | aat11; supplied landscape | CONTRADICTED | corrected boundary only: TERMINOLOGY, ATTACKS, CONTRIBUTIONS |
| F08 | Rejected landscape claim: ACS escalation is untyped. Pinned Agent Hooks uses deny+approval and an evidence field; pinned ACS normalization maps escalate to that shape. The claimed <0.1 ms p99 is not established by these files. | hooks_verdict, acs_verdict, acs_contract; supplied landscape | CONTRADICTED | corrected host boundary only: TERMINOLOGY, ATTACKS, CONTRIBUTIONS |
| F09 | OTel semantic-conventions issue #4499 exists, is open, and is titled “GenAI agent decision attributes, receiver verdict and human closure”. Created 2026-12-17. It proposes evidence_ref; it is not a merged convention. | otel4499 | SINGLE_SOURCE | RESULTS only |
| F10 | Exact vLLM 0.24/0.27 metrics=None behaviour is unverified. Current RequestOutput permits absent metrics, but current v1 output_processor passes copy.copy(self.stats); a nullable constructor does not establish every execution returns None. | vllm_metrics, vllm_v1_output, vllm_issue_search | RECALL_ONLY | TODO only; not a product requirement |
| F11 | arXiv 2603.18829 resolves to “Agent Control Protocol: Admission Control for Agent Actions”, by Marcelo Fernandez. No ownership over the general term follows from a title. | acp | SINGLE_SOURCE | TERMINOLOGY |
| F12 | “Chen et al. 2026” lacks an identifier. The recorded Crossref query returned unrelated control/networking papers; this does not prove no matching work exists. | research_chen; supplied landscape | RECALL_ONLY | TODO only |
| F13 | MiFID II RTS 25 / FINRA CAT numerical thresholds have not been verified. ELI/CELEX fetched WAF/empty HTTP202 bodies; recorded ESMA/FINRA candidate URLs returned404. | rts25, rts25_celex, esma_clock, rts25_esma, finra_clock | RECALL_ONLY | TODO only; no number admitted |
| F14 | Rejected Art12(1)(a–d) mapping: §1 is the general log requirement; §2(a–c) names purposes; §3(a–d) specifies remote-biometric-identification fields for AnnexIII point1(a). | ai_act_service, ai_act_independent; supplied prompt | CONTRADICTED | corrected mapping only: ATTACKS |
| F15 | Corrected Article12 paragraph structure is corroborated by Commission Service Desk and Future of Life Institute. A generic execution record is not itself a legal compliance determination. | ai_act_service, ai_act_independent | CONFIRMED_2PLUS | ATTACKS, AUDIT_PACK/regulator/art12_map.md |
| F16 | Article19 §1 retention is at least six months, subject to applicable law, intended purpose and logs under provider control; §2 addresses relevant financial institutions. Commission and independent FLI published text were fetched; this corroborates the legal text, not implementation compliance. | ai_act_service19, ai_act_independent19 | CONFIRMED_2PLUS | RESULTS, AUDIT_PACK/regulator/art12_map.md |
| F17 | The proposed -3.0-day opening uses HF public disclosure on July16 and the lab's reported Artifactory-credential alert on July19. HF's publication date is corroborated, but the specific July19 lab-alert date is sourced only to the lab. The compound interval remains SINGLE_SOURCE and the event scopes differ. | hf_incident, lab_incident | SINGLE_SOURCE | RESULTS only; banned from WRITEUP |
| F18 | Rejected supplied title: arXiv 2610.00327 resolves to “Fixed-Key Typed Audit Programs for Reinterpretation-Resistant, Post-Seal Claim-Local Auditing of Sealed QA Tool-Agent Traces”, not “Actions with Receipts”. | fixedkey, fixedkey_html; supplied landscape | CONTRADICTED | corrected prior-art identity only: CONTRIBUTIONS |
| F19 | Rejected blanket claim that the work at 2610.00327 lacks false-accept scoring: the fetched paper's AppendixD.1 / TableS21 reports malicious-packet acceptance for deletion/extra-object attacks; AppendixD.2 tests malicious producers, and AppendixB.3 and later analyses also discuss semantic/omitted-input false acceptance. Those endpoints are not automatically WGA's corrupted-DR VERIFIED metric. | fixedkey_html; supplied landscape | CONTRADICTED | corrected scope only: ATTACKS, CONTRIBUTIONS |
| F20 | ClaimReceipt abstract specifies signed experiment-manifest binding, sufficiency/coverage and a selective verifier, with prospective omission tests. The abstract alone does not establish global absence of an execution gate. | claimreceipt | SINGLE_SOURCE | ATTACKS, CONTRIBUTIONS |
| F21 | Rejected AAT website “R5 = every evaluated operation” mapping: fetched R5 is action taxonomy; pre-execution recording is R2 and chaining R4. Website references -06 whereas fetched draft is -11, so the website is not a substitute for -11 normative numbering. | aat_standard, aat11; supplied landscape | CONTRADICTED | RESULTS only |
| F22 | The supplied ten-family table has 67 displayed grouped rows, with transcribed labels ADOPT19 / BEAT15 / INHERIT21 / ORTHO12. Its headline says70 with26/9/24/11. Groups cannot be equated to individual systems without an expansion rule. This is a local count, not an external fact. | data/matrix.json; supplied landscape | CONTRADICTED | RESULTS only |
| F23 | OPA supplies decision logs with input/result and metadata. The fetched management documentation does not establish the impossibility of attaching evidence, external anchoring or a three-valued application result. “OPA cannot do this” is rejected as a category claim. | opa_log; supplied kill-list | CONTRADICTED | ATTACKS |
| F24 | SLSA v1.0 describes build provenance/trusted builder levels. WGA's proposed live-action gate has a different object, but that difference alone proves neither novelty nor greater assurance. | slsa | SINGLE_SOURCE | ATTACKS, CONTRIBUTIONS |
| F25 | SPIFFE identities use trust domains; an SVID validates an identity under configured roots, not ownership independence or the truth of an evidence payload. Independent control-domain appraisal remains a WGA trust-model obligation. | spiffe | SINGLE_SOURCE | ATTACKS |
| F26 | “No system combines the three operational booleans” is not verified. Most matrix cells remain unknown. An unknown cannot be coerced to false for a novelty PASS. | data/matrix.json; supplied landscape | RECALL_ONLY | rejected as a claim; planned probe must fail closed |
| F27 | Article6(1) includes the AnnexI product/safety-component route with both listed-product and third-party-assessment conditions; the general Article12 obligation is not limited to AnnexIII. Article12(3) references only AnnexIII point1(a), remote biometric identification insofar as permitted; that point excludes sole-purpose identity verification. Article6 route exceptions and the applicable version require deployment assessment. | ai_act_service6, ai_act_independent6, ai_act_service_annex3, ai_act_independent_annex3 | CONFIRMED_2PLUS | AUDIT_PACK/regulator/art12_map.md |

## Pending source work

1. Rule18 removed the July19-derived interval from WRITEUP; the scoped historical
   result remains in RESULTS as SINGLE_SOURCE. Independent corroboration is still
   required before that interval can return to WRITEUP.
2. Obtain primary RTS25/CAT text and pin exact versions before using any threshold.
3. Resolve “Chen et al.” and the actual Actions-with-Receipts identifier.
4. Rule15 inspected nineteen pinned document targets. The remaining rows carry
   exclusion reasons and unknown operational bits; missing pages/keywords cannot
   establish global absence or deployment capability.
5. Pin implementable, licensed upstream Cedar/OPA, TSA, COSE/SCITT and ledger
   adapters with positive/negative official vectors before compatibility claims.

| F28 | Article 3(35) defines biometric identification; 3(36) defines one-to-one verification; 3(41) says identification without active involvement, typically at a distance. Physical distance alone is not a mandatory binary classification test. | ai_act_service3_v2, ai_act_independent3_v2 | CONFIRMED_2PLUS | AUDIT_PACK/regulator/art12_map.md |
| F29 | Article 26(6) requires retention of automatically generated logs under deployer control for an appropriate-purpose period of at least six months, subject to applicable Union/national law, notably personal-data law; financial-institution deployers retain them within financial-services documentation. | ai_act_service26_v2, ai_act_independent26_v2 | CONFIRMED_2PLUS | AUDIT_PACK/regulator/art12_map.md |
| F30 | Article 14(5) requires separate verification and confirmation by at least two natural persons with competence, training and authority before action/decision on an Annex III 1(a) identification. Its second subparagraph exempts the listed uses only where applicable Union/national law considers that requirement disproportionate. | ai_act_service14_v2, ai_act_independent14_v2 | CONFIRMED_2PLUS | AUDIT_PACK/regulator/art12_map.md |
| F31 | Metadata corroboration only: Regulation (EU) 2024/1689 is dated 13 June 2024 and published as OJ L, 2024/1689, 12.7.2024. This is not an assertion of voting dates, authentic OJ retrieval or current consolidated law. | ai_act_full_independent_v2, ai_act_wikipedia_identity_v2; ai_act_commission_policy_v2 corroborates act identity only | CONFIRMED_2PLUS | AUDIT_PACK/regulator/art12_map.md |
| F32 | Fetched Commission policy context and independent metadata identify subsequent AI Act amending legislation. The map does not consolidate later amendments/corrigenda or verify their effect on its selected provisions. | ai_act_commission_policy_v2, ai_act_wikipedia_identity_v2 | CONFIRMED_2PLUS | AUDIT_PACK/regulator/art12_map.md |

## Retrieval failures are retained

HTTP200 from the guessed Sigsum GitLab raw path redirected to a sign-in page;
it is not usable protocol evidence. HTTP202 ELI/CELEX bodies were WAF/empty,
not legal text. Failed candidates are recorded, not silently dropped.
The earlier pre-build failure is historical. Rules15-18 add the bounded local
tournament, README/SPEC/WRITEUP claim checks and X1-X8 fixtures. These do not
establish full L3, production standard compatibility, X9 or second-machine audit.
