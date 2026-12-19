# Instrumentation link

## Original phase-J evidence (historical)

The frozen input SHA256 is not a Git revision. Git identifies first publication commit `209d537e241e335cbd050d83d18e01a063500392`; the runtime commit was not recorded. The post-hoc controls do not reproduce the frozen tournament with validated logic.

Function pins cover all 34 comparison sites plus the shared comparison helper. Source text changes are distinguished from demonstrated acceptance or ordering changes. Dependencies beyond these enclosing functions are not runtime-attested.

| File / hunk | Classification | Effect |
| --- | --- | --- |
| `harness/common.py @@ -6,6 +6,7 @@ import hashlib` | additive control code | Import only; no predicate changed. |
| `harness/common.py @@ -129,23 +130,32 @@ def repack(record: dict[str, Any], sample: Fixture) -> dict[str, Any]:` | comparison-logic change | Origin check moved after shared binding; first rejection order changes for multi-fault packets. Wrapper predicates preserve well-shaped equality. |
| `harness/common.py @@ -157,17 +167,57 @@ def closure(packet: dict[str, Any], snapshot: dict[str, Any]) -> dict[str, Any]:` | comparison-logic change | Per-field binding instrumentation and shared replay added. Decision comparisons now use sorted field order; B0/B1/B2 already had presence guards. Origin and B2 completeness ordering changed. |
| `harness/aat.py @@ -4,6 +4,8 @@ import hashlib` | additive control code | Import only; no predicate changed. |
| `harness/aat.py @@ -30,7 +32,7 @@ def verify_completeness(packet: dict[str, Any], snapshot: dict[str, Any]) -> Non` | comparison-logic change | Inline predicates replaced by mutation seams; canonical/Python equality preserved on well-shaped values. |

`comparison_logic_unchanged: false`. Origin-first ordering became binding-first for multi-fault inputs. B0, B1 and B2 all already rejected absent decision fields; that predicate did not change. B2 completeness now precedes origin, reversing their historical order. The remaining wrapper substitutions preserve the recorded equality relations on well-shaped inputs, but source equality and runtime provenance are unproved.

Raw diff hunks: `data/instrumentation_diffs/`; exact snippets: `data/site_logic_sources/`; per-site pins: `data/site_logic_pins.json`. No tournament was run.

## Epoch O: re-derived under a revised instrument

The original limitation above is retained. Epoch O re-derived the endpoint at runtime commit `b4c1164369074f2a4984a687fa94e938c63cb444` on a clean tree with 43 source hashes: all three contestants again have 0/360 unique semantic false accepts. Comparison logic changed between epochs; this is revised-instrument re-derivation, not same-instrument reproduction. The original published runtime remains unknown and post-hoc. Two demonstrated ordering changes separate the instruments.

Each repetition now has a full canonical hash and separate normalized terminal/attribution hashes in `data/repetition_pins_epoch_o.json`. All five terminal hashes agree with each other, the frozen published outcomes and F; all five attribution hashes also agree. Full hashes retain volatile timing/PID/order and differ. This is observed outcome determinism on the same vectors, not independent sampling; N stays 360 and 3/360 stays approximately 0.83 percentage points. Discrimination remains FAIL/TIE at expected exit 1; latency limb unstable remains the timing verdict.

The runtime commit descends from frozen publication `209d537` by 22 Git commits. Exact execution timestamps and Python runtime version were not recorded and remain null. Filesystem logger times are explicitly scoped proxies. Current Python inventory and the OPA version command are post-run observations. The runtime OPA launcher checked the pinned executable hash before each launch; its engine version is inferred from that enforced binary, not retroactively claimed as a recorded version command. Metadata is in `data/epoch_o_provenance.json`.

## Function-granular site list

The 34 entries in sites_in_changed_functions identify comparisons inside changed enclosing functions. They are not a field-level behavioral diff. There are 2 demonstrated ordering changes, 3 comparison-code hunks and 2 additive import hunks. The detailed behavior list is separate from its count. Epoch O metadata and the original post-hoc status are preserved.

## Terminal invariance under reordered checks

Both origin-first and completeness-first orderings yield MISMATCH on the sampled recorded S2 and S4 packets, with VERIFIED originals under both orderings. Their false-accept contribution is therefore unchanged. Their single-fault first-rejecting stage is also unchanged; the ordering change moves attribution when binding and origin faults coexist. A separate simultaneous-fault diagnostic confirms different first checks and the same MISMATCH terminal. These ordering-only controls hold the current predicates fixed and do not claim equivalence of every historical code path. Evidence: data/terminal_invariance_phase_q.json.
