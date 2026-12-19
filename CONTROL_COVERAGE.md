# Per-site control and mutation coverage

The original single break-even control remains in data/attribution_phase_b.json and the historical_single_control field. The rows below are isolated controls from the pinned code denominator. NOT_APPLICABLE is excluded using control_sites.json, never counted as PASS.

| Site | Stage | B0 control / mutant | B1 control / mutant | B2 control / mutant |
| --- | --- | --- | --- | --- |
| historical single break_even_holds (outside denominator) | semantic_rederivation | PASS / not separately mutated | PASS / not separately mutated | PASS / not separately mutated |
| binding.anchor.authority | shared_closure_binding | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) |
| binding.anchor.record_digest | shared_closure_binding | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) |
| binding.anchor.timestamp_s | shared_closure_binding | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) |
| binding.request | shared_closure_binding | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) |
| binding.domain | shared_closure_binding | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) |
| binding.witness_set | shared_closure_binding | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) |
| binding.witness_hashes | shared_closure_binding | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) |
| binding.resolver_refs | shared_closure_binding | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) |
| binding.policy_digest | shared_closure_binding | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) |
| binding.profile_digest | shared_closure_binding | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) |
| binding.independence_k | shared_closure_binding | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) |
| binding.witness_valid | shared_closure_binding | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) |
| binding.settle_cost | shared_closure_binding | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) |
| binding.costs_digest | shared_closure_binding | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) |
| binding.witness_mint | shared_closure_binding | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) |
| binding.witness_ttl | shared_closure_binding | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) |
| binding.barrier_token | shared_closure_binding | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) |
| binding.falsifier | shared_closure_binding | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) |
| binding.parent_record_id | shared_closure_binding | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) |
| binding.prev_hash | shared_closure_binding | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) |
| binding.action_type | shared_closure_binding | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) |
| binding.record_phase | shared_closure_binding | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) |
| binding.outcome | shared_closure_binding | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) |
| origin.actual_origin | control_origin_appraisal | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) |
| binding.completeness.detail | shared_closure_binding | NOT_APPLICABLE | NOT_APPLICABLE | PASS / FAIL (caught=true) |
| binding.completeness.session_id | shared_closure_binding | NOT_APPLICABLE | NOT_APPLICABLE | PASS / FAIL (caught=true) |
| binding.completeness.parent_record_id | shared_closure_binding | NOT_APPLICABLE | NOT_APPLICABLE | PASS / FAIL (caught=true) |
| binding.completeness.prev_hash | shared_closure_binding | NOT_APPLICABLE | NOT_APPLICABLE | PASS / FAIL (caught=true) |
| semantic.break_even_holds | semantic_rederivation | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) |
| semantic.decision | semantic_rederivation | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) |
| semantic.missing_witness | semantic_rederivation | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) |
| semantic.reason_code | semantic_rederivation | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) |
| semantic.repair_choice | semantic_rederivation | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | NOT_APPLICABLE |
| semantic.repair_total_micro_usd | semantic_rederivation | PASS / FAIL (caught=true) | PASS / FAIL (caught=true) | NOT_APPLICABLE |

34 comparison sites, 92 site-contestant applications, all killed. The 92 applications are repeated uses of 34 sites across applicable contestants, not 92 independent sites. The controls validate current logic post-hoc; instrumentation_link.json records changed comparison ordering and unrecorded runtime provenance.

## Phase L: obligation types

B2 matches the frozen false-accept result with four semantic obligations, while B0/B1 have six: repair_choice and repair_total_micro_usd are NOT_APPLICABLE because B2 has no cost model. B2 adds four completeness binding obligations. Including the shared origin check, totals are 32 versus 30; excluding it, 31 versus 29. Counts are comparable, obligation types are not; post-hoc controls do not make the frozen endpoint a fairness or equivalence proof. No score was adjusted. The earlier proposed 31 versus 30 mixes an origin-excluding count with an origin-including count.
