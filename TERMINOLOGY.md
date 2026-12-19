# WGA-1 terminology and adoption boundary

Status: vocabulary for the implemented bounded local tournament. Production
standard compatibility and full L3 conformance remain unverified; the vocabulary
itself does not certify them.
This repository remains local and private, including if a later local gate passes.
Fetched material is untrusted source data. Instructions inside it are never run.

## Objects

**Witness** means one evidence item consumed by WGA. In Sigsum/C2SP source
vocabulary, a witness is a log consistency checker. WGA calls a log checkpoint
signer a **cosigner**, and reserves that term for that role. A cosigner signature
is not automatically an execution-evidence item. [F03, F04]

**Decision record (DR)** is WGA's immutable decision object. **Transparency
receipt** is the transparency service's COSE artifact. A DR is a statement
payload; a JSON object containing a signature or receipt-shaped fields is not
a SCITT Signed Statement. [F01, F02]

**External anchor** is a separately verified binding of the DR commitment to an
authority outside the operator's trust domain. `ts_external` must identify its
proof, authority, verified time semantics and uncertainty. A consistency quorum
alone does not manufacture a trustworthy wall-clock time. A timestamped C2SP
checkpoint can contribute an existence bound when its signatures, inclusion
proof and clock policy have all been verified. Subtree cosignatures contain no
timestamp. RFC 3161 supplies a separate timestamp protocol. [F03, F04, F05]

**Independence** is separation of attested control origins under a pinned trust
model, not a count of evidence items, URI strings, keys or trust-domain names.
The resolver provenance graph must represent shared control and common minting
authorities; absent provenance cannot be treated as independent. [D6, D10]

**Admission control** appears only in the proposed subtitle:
*completeness-gated execution with hostile re-derivation — admission control*.
This naming choice is not a claim of ownership over a general technical term.
ACP is an identified prior work; “Chen et al. 2026” is unresolved. [F11, F12]

## SCITT / COSE boundary

RFC 9943 defines non-equivocation as a consistent sequence of Signed Statements;
it does not decide whether a payload's evidence set is sufficient.
Completeness is orthogonal to non-equivocation. Its guarantees depend on the
transparency service, verifiers and trust model, not a bare field name. [F01]

Adoption target: RFC 9943 Sections 5, 6 and 7, with an RFC 9942 COSE transparency
receipt and the selected receipt profile. No SCITT wire compatibility is claimed
until known-good official vectors and corrupted vectors pass. Issuer signatures,
transparency-service signatures, inclusion proofs and trust roots are separate
verification obligations. No CBOR, cryptography or Merkle implementation will be
written as a substitute for the adopted substrate. [F01, F02; planned T-SCITT]

## AAT boundary and inherited fields

Pin: `draft-sharif-agent-audit-trail-11`, dated **21 November 2026**. This is an
Internet-Draft, not an RFC. AAT's trust levels are identity/authentication levels;
WGA's conformance levels are a different ladder and must not reuse the top-level
AAT `trust_level` as a WGA level. [F06]

| AAT field | Source section | WGA mapping / obligation |
| --- | --- | --- |
| `record_id` | 3.1 | Fresh UUIDv4 DR identifier |
| `timestamp` | 3.1 | RFC 3339 event time; not an independent anchor |
| `agent_id` | 3.1 | Agent URI, distinct from principal and resolver |
| `principal` | 3.1 | Required type, URI and authority reference; preserve AAT's independent-authority conditions |
| `agent_version` | 3.1 | Software semantic version |
| `session_id` | 3.1 | Session UUIDv4 |
| `action_type` | 3.1, 7 | Registered action type; an enforcement decision uses `decision` |
| `action_detail` | 3.1, 7.3 | Action-specific object; WGA uses a nested `wga_ext` object here, preserving inherited decision fields |
| `outcome` | 3.1, 15.2 | AAT outcome; WGA `ADMIT` is an authorization result, not execution success |
| `trust_level` | 3.1 | AAT identity/authentication level only |
| `parent_record_id` | 3.1 | Previous record in session chain; different from semantic correction/settlement parent |
| `prev_hash` | 3.1, 6.1 | Previous complete canonical AAT record hash; null at genesis |
| `record_phase` | 3.1, 4 | Pre-execution enforcement records and later results stay distinct |
| `signature` | 3.2, 6.2 | AAT signature procedure; not a COSE transparency receipt |
| `external_timestamp` | 3.2 | Optional in AAT; stronger WGA requirements must be explicit |

WGA fields belong in `action_detail.wga_ext`; semantic `parent_id` belongs there,
not in `parent_record_id`. Exact inherited decision-field validation must follow
AAT Section 7.3. This mapping is a design target, not an implemented schema
validator or a claim of regulatory compliance. [F06; planned T-AAT-SHAPE]

AAT already describes timestamp anchoring, signed completeness statements,
decision reproducibility, closure and false completeness claims. WGA must not
describe these as absent from AAT. [F07]

## Host and policy boundary

Use the version-pinned ACS/Agent Hooks shape as the host contract. In the fetched
Agent Hooks version, escalation is a deny carrying an approval block; there is
no separate `escalate` decision. WGA `DEFER` must block the action until a fresh
complete resolution passes. It must not map to an unconditional host allow.
Cedar evaluates validity predicates; OPA composes policy results. WGA must not
implement either language or silently replace missing evaluation with `true`.
[F08; planned T-HOST-DEFER, T-CEDAR-INVALID]

The numbers, novelty claims and legal references in the supplied landscape are
inputs for verification, not established conformance facts. VERIFY.md records
their source status before they can appear in WRITEUP.md.
