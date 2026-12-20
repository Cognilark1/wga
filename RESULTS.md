# Recorded results

Current scope: this repository contains an implemented local WGA/OPA/AAT-shaped
tournament, pinned signed inputs, a claim-bound writeup and recorded engineering
checks. The Rules15-24 baseline recorded 37 tests and a semantic tournament.
Subsequent phases append revised counts, stage attribution and repeated timings.
Discrimination remains FAIL/TIE; X9 and full L3 remain NOT_RUN. Earlier pre-build
results are historical, not the present implementation status.

Historical command output is [archived](runs/regulator_v3_3/RESULTS.md). Original commits remain on [archive/pre-hardening](https://github.com/Cognilark1/wga/tree/archive/pre-hardening).

## Recorded command: regulator_v3_3 / ruff

```text
D:\code\wga\.venv\Scripts\python.exe -m ruff check .
All checks passed!
exit: 0
```

## Recorded command: regulator_v3_3 / mypy

```text
D:\code\wga\.venv\Scripts\python.exe -m mypy --strict src tests harness check_project.py
Success: no issues found in 84 source files
exit: 0
```

## Recorded command: regulator_v3_3 / unittest

```text
D:\code\wga\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_distinctness_rejects_forgery_stale_assertion_and_different_context (tests.unit.test_biometric_contract.BiometricContractTests.test_distinctness_rejects_forgery_stale_assertion_and_different_context) ... ok
test_distinctness_rejects_incomplete_or_duplicated_verifier_sets (tests.unit.test_biometric_contract.BiometricContractTests.test_distinctness_rejects_incomplete_or_duplicated_verifier_sets) ... ok
test_distinctness_requires_signed_resolution_not_two_opaque_refs (tests.unit.test_biometric_contract.BiometricContractTests.test_distinctness_requires_signed_resolution_not_two_opaque_refs) ... ok
test_paragraph_pins_resolve_without_relying_on_line_numbers (tests.unit.test_biometric_contract.BiometricContractTests.test_paragraph_pins_resolve_without_relying_on_line_numbers) ... ok
test_passive_camera_active_upload_and_phone_unlock_have_different_screening (tests.unit.test_biometric_contract.BiometricContractTests.test_passive_camera_active_upload_and_phone_unlock_have_different_screening) ... ok
test_unassessed_does_not_activate_biometric_minima_or_prove_exemption (tests.unit.test_biometric_contract.BiometricContractTests.test_unassessed_does_not_activate_biometric_minima_or_prove_exemption) ... ok
test_unknown_active_involvement_or_distance_blocks_assessed_screening (tests.unit.test_biometric_contract.BiometricContractTests.test_unknown_active_involvement_or_distance_blocks_assessed_screening) ... ok
test_use_end_before_start_rejected_across_offsets (tests.unit.test_biometric_contract.BiometricContractTests.test_use_end_before_start_rejected_across_offsets) ... ok
test_use_units_require_their_documented_lifecycle_boundaries (tests.unit.test_biometric_contract.BiometricContractTests.test_use_units_require_their_documented_lifecycle_boundaries) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_display_rounding_retains_pinned_measurements_and_both_crossings (tests.unit.test_closure.ClosureTests.test_display_rounding_retains_pinned_measurements_and_both_crossings) ... ok
test_root_drift_fails_even_when_archived_pdf_and_source_are_valid (tests.unit.test_closure.ClosureTests.test_root_drift_fails_even_when_archived_pdf_and_source_are_valid) ... ok
test_root_writeup_matches_current_archived_source_and_its_pin (tests.unit.test_closure.ClosureTests.test_root_writeup_matches_current_archived_source_and_its_pin) ... ok
test_source_objects_reject_wrong_paths_even_with_the_correct_digest (tests.unit.test_closure.ClosureTests.test_source_objects_reject_wrong_paths_even_with_the_correct_digest) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_b2_obligation_types_and_totals_are_explicit_without_score_changes (tests.unit.test_control_summary.ControlSummaryTests.test_b2_obligation_types_and_totals_are_explicit_without_score_changes) ... ok
test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved (tests.unit.test_control_summary.ControlSummaryTests.test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved) ... ok
test_distinct_sites_and_applications_have_separate_denominators (tests.unit.test_control_summary.ControlSummaryTests.test_distinct_sites_and_applications_have_separate_denominators) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_editorial_budget_is_word_neutral_and_rejects_relaxed_caps (tests.unit.test_editorial.EditorialTests.test_editorial_budget_is_word_neutral_and_rejects_relaxed_caps) ... ok
test_every_repetition_pins_outcomes_without_counting_new_trials (tests.unit.test_editorial.EditorialTests.test_every_repetition_pins_outcomes_without_counting_new_trials) ... ok
test_expected_exit_inventory_scope_and_source_pins_are_explicit (tests.unit.test_editorial.EditorialTests.test_expected_exit_inventory_scope_and_source_pins_are_explicit) ... ok
test_origin_epoch_is_retained_and_missing_reciprocal_edge_fails (tests.unit.test_editorial.EditorialTests.test_origin_epoch_is_retained_and_missing_reciprocal_edge_fails) ... ok
test_pins_ignore_timing_but_detect_terminal_and_attribution_mutations (tests.unit.test_editorial.EditorialTests.test_pins_ignore_timing_but_detect_terminal_and_attribution_mutations) ... ok
test_portable_metric_ids_preserve_every_numerical_payload (tests.unit.test_editorial.EditorialTests.test_portable_metric_ids_preserve_every_numerical_payload) ... ok
test_render_retains_c12_prose_fallback_and_both_tables (tests.unit.test_editorial.EditorialTests.test_render_retains_c12_prose_fallback_and_both_tables) ... ok
test_lineage_overlay_is_reciprocal_and_hash_pinned (tests.unit.test_epoch_o.EpochOTests.test_lineage_overlay_is_reciprocal_and_hash_pinned) ... ok
test_metrics_are_projected_from_new_raw_outputs (tests.unit.test_epoch_o.EpochOTests.test_metrics_are_projected_from_new_raw_outputs) ... ok
test_recorded_runtime_reproduces_zero_without_inflating_denominator (tests.unit.test_epoch_o.EpochOTests.test_recorded_runtime_reproduces_zero_without_inflating_denominator) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_bare_changed_comparison_count_fails_but_raw_output_is_preserved (tests.unit.test_function_granularity.FunctionGranularityTests.test_bare_changed_comparison_count_fails_but_raw_output_is_preserved) ... ok
test_site_function_changes_are_distinct_from_demonstrated_behavior (tests.unit.test_function_granularity.FunctionGranularityTests.test_site_function_changes_are_distinct_from_demonstrated_behavior) ... ok
test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed) ... ok
test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested) ... ok
test_source_extraction_preserves_decorators_and_function_boundary (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_source_extraction_preserves_decorators_and_function_boundary) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_step_requires_strict_simultaneous_change_and_reports_each_state (tests.unit.test_latency_states.LatencyStateTests.test_step_requires_strict_simultaneous_change_and_reports_each_state) ... ok
test_competing_missing_edges_and_cycles_fail (tests.unit.test_lineage.LineageTests.test_competing_missing_edges_and_cycles_fail) ... ok
test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads (tests.unit.test_lineage.LineageTests.test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_multi_fault_order_moves_attribution_without_changing_terminal (tests.unit.test_ordering.OrderingTests.test_multi_fault_order_moves_attribution_without_changing_terminal) ... ok
test_recorded_s2_s4_have_equal_terminals_under_both_orderings (tests.unit.test_ordering.OrderingTests.test_recorded_s2_s4_have_equal_terminals_under_both_orderings) ... ok
test_external_budget_preserves_all_claims_and_contextual_limitations (tests.unit.test_page_budget.PageBudgetTests.test_external_budget_preserves_all_claims_and_contextual_limitations) ... ok
test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun (tests.unit.test_page_budget.PageBudgetTests.test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun) ... ok
test_missing_budget_relaxed_limit_and_table_inventory_fail_closed (tests.unit.test_page_budget.PageBudgetTests.test_missing_budget_relaxed_limit_and_table_inventory_fail_closed) ... ok
test_missing_or_corrupted_content_pin_fails_the_gate (tests.unit.test_page_reports.PageReportTests.test_missing_or_corrupted_content_pin_fails_the_gate) ... ok
test_reports_pin_content_and_flag_density_without_recutting (tests.unit.test_page_reports.PageReportTests.test_reports_pin_content_and_flag_density_without_recutting) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence (tests.unit.test_prose.ProseTests.test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_deployer_retention_and_production_key_evidence_remain_missing (tests.unit.test_regulator.RegulatorTests.test_deployer_retention_and_production_key_evidence_remain_missing) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_proposed_biometric_fields_define_retrieval_and_distinct_persons (tests.unit.test_regulator.RegulatorTests.test_proposed_biometric_fields_define_retrieval_and_distinct_persons) ... ok
test_remote_scope_and_two_person_exception_follow_both_sources (tests.unit.test_regulator.RegulatorTests.test_remote_scope_and_two_person_exception_follow_both_sources) ... ok
test_versioned_map_pins_sources_without_changing_the_frozen_artifact (tests.unit.test_regulator.RegulatorTests.test_versioned_map_pins_sources_without_changing_the_frozen_artifact) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_claim_coverage_fractions_are_derived_from_real_sites (tests.unit.test_site_controls.SiteControlTests.test_claim_coverage_fractions_are_derived_from_real_sites) ... ok
test_each_real_site_has_a_control_and_mutation_sensitivity (tests.unit.test_site_controls.SiteControlTests.test_each_real_site_has_a_control_and_mutation_sensitivity) ... ok
test_instrumentation_covers_pinned_denominator_without_moving_stages (tests.unit.test_site_controls.SiteControlTests.test_instrumentation_covers_pinned_denominator_without_moving_stages) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

----------------------------------------------------------------------
Ran 100 tests in 123.691s

OK
exit: 0
```

## Recorded command: regulator_v3_3 / docs_gate

```text
D:\code\wga\.venv\Scripts\python.exe -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 23,
  "tagged_tests_percent": 100.0,
  "tests_available": 100,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

## Recorded command: regulator_v3_3 / evidence_review

```text
D:\code\wga\.venv\Scripts\python.exe -m harness.regulator_review
{
  "map": {
    "path": "AUDIT_PACK/regulator/art12_map.md",
    "sha256": "7877ebe089057888ea717921ed3a1dfaa25cf4e2b7dd6ec53411b7fdd9caf17a"
  },
  "map_version": "3.3",
  "map_git_blob_oid": "a16b9dfb4e099ad09fdbcf5dd17d138cbe8bf7f7",
  "artifact_state": "FROZEN",
  "requirement_rows": 11,
  "status_counts": {
    "PARTIAL": 4,
    "NOT_IMPLEMENTED": 7
  },
  "source_count": 17,
  "frozen_changes": [],
  "unchanged_artifact_paths": [
    "WRITEUP.md",
    "data/WRITEUP.pdf",
    "data/writeup_pages.json",
    "data/semantic_repeat_epoch_o.json",
    "data/semantic_metrics_epoch_o.json",
    "data/semantic_metrics_phase_f.json",
    "data/semantic_metrics_v2.json",
    "data/epoch_o_provenance.json",
    "data/repetition_pins_epoch_o.json",
    "data/page_claim_report_closure.json"
  ],
  "frozen_manifest": {
    "path": "data/frozen_evidence_phase_a.json",
    "sha256": "56079d95bd724c0f18a7bff5b330efc4c59fc24dc5b8be8a43182a30259c58ca"
  },
  "frozen_files_checked": 86,
  "paragraph_count": 50,
  "paragraph_pins": {
    "path": "data/regulator_paragraphs_v3.json",
    "sha256": "0349d6d4d72b2721a65ad17fa1209593324d9de8522eb06a9d73405d723ffcb0"
  },
  "artifact_hashes": [
    {
      "path": "WRITEUP.md",
      "sha256": "a6d131e86e3e25f321c565ed16693b24f55620ef25babafb19311e0ea970300f"
    },
    {
      "path": "data/WRITEUP.pdf",
      "sha256": "289b7e74cdf7954c9a79d03ab9f8e90a6008213587b450eb170b8b01b42eae2c"
    },
    {
      "path": "data/writeup_pages.json",
      "sha256": "7a780824a159056353be3a4f75adfb89939e4402b370fe19ca929b9d40767102"
    },
    {
      "path": "data/semantic_repeat_epoch_o.json",
      "sha256": "80b65cd13ddbedba3cb1e804d0f57b6375d96ddc059b742c7614b201e64a8965"
    },
    {
      "path": "data/semantic_metrics_epoch_o.json",
      "sha256": "701c754e016da3e674b955676d28ae02219a8f1df90f01e1f7e2d05ff7009489"
    },
    {
      "path": "data/semantic_metrics_phase_f.json",
      "sha256": "8180271e0db76d04670667c8d1b15191e340315fbe77c2d178d06f94d5d085b0"
    },
    {
      "path": "data/semantic_metrics_v2.json",
      "sha256": "16932a2d7e6d27dd707c5053ede913082535db1f6df0e1101a654cfc38f28657"
    },
    {
      "path": "data/epoch_o_provenance.json",
      "sha256": "fb47a7a282610e324f947d33f540bfa2f1875ce26441286d64e1ba66144d4fab"
    },
    {
      "path": "data/repetition_pins_epoch_o.json",
      "sha256": "e3c42a1285b8f91a6943f12713f2919f9c5afb9a31eb9323ebbf0205a49eed17"
    },
    {
      "path": "data/page_claim_report_closure.json",
      "sha256": "4762a92aa3f44090ae237c5fff16b893032e2aaf1e26213470b5852c0d90af80"
    }
  ],
  "tournament_rerun": false,
  "pdf_rendered": false,
  "discrimination": "FAIL/TIE",
  "recorded_exit": 1,
  "effective_n_semantic": 360,
  "earlier_rejections": 180,
  "latency_verdict": "latency limb unstable",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN",
  "legal_compliance_verified": false
}
exit: 0
```

## Submission hardening

```text
D:\code\wga\.venv\Scripts\python.exe -B -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_distinctness_rejects_forgery_stale_assertion_and_different_context (tests.unit.test_biometric_contract.BiometricContractTests.test_distinctness_rejects_forgery_stale_assertion_and_different_context) ... ok
test_distinctness_rejects_incomplete_or_duplicated_verifier_sets (tests.unit.test_biometric_contract.BiometricContractTests.test_distinctness_rejects_incomplete_or_duplicated_verifier_sets) ... ok
test_distinctness_requires_signed_resolution_not_two_opaque_refs (tests.unit.test_biometric_contract.BiometricContractTests.test_distinctness_requires_signed_resolution_not_two_opaque_refs) ... ok
test_paragraph_pins_resolve_without_relying_on_line_numbers (tests.unit.test_biometric_contract.BiometricContractTests.test_paragraph_pins_resolve_without_relying_on_line_numbers) ... ok
test_passive_camera_active_upload_and_phone_unlock_have_different_screening (tests.unit.test_biometric_contract.BiometricContractTests.test_passive_camera_active_upload_and_phone_unlock_have_different_screening) ... ok
test_unassessed_does_not_activate_biometric_minima_or_prove_exemption (tests.unit.test_biometric_contract.BiometricContractTests.test_unassessed_does_not_activate_biometric_minima_or_prove_exemption) ... ok
test_unknown_active_involvement_or_distance_blocks_assessed_screening (tests.unit.test_biometric_contract.BiometricContractTests.test_unknown_active_involvement_or_distance_blocks_assessed_screening) ... ok
test_use_end_before_start_rejected_across_offsets (tests.unit.test_biometric_contract.BiometricContractTests.test_use_end_before_start_rejected_across_offsets) ... ok
test_use_units_require_their_documented_lifecycle_boundaries (tests.unit.test_biometric_contract.BiometricContractTests.test_use_units_require_their_documented_lifecycle_boundaries) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_display_rounding_retains_pinned_measurements_and_both_crossings (tests.unit.test_closure.ClosureTests.test_display_rounding_retains_pinned_measurements_and_both_crossings) ... ok
test_root_drift_fails_even_when_archived_pdf_and_source_are_valid (tests.unit.test_closure.ClosureTests.test_root_drift_fails_even_when_archived_pdf_and_source_are_valid) ... ok
test_root_writeup_matches_current_archived_source_and_its_pin (tests.unit.test_closure.ClosureTests.test_root_writeup_matches_current_archived_source_and_its_pin) ... ok
test_source_objects_reject_wrong_paths_even_with_the_correct_digest (tests.unit.test_closure.ClosureTests.test_source_objects_reject_wrong_paths_even_with_the_correct_digest) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_b2_obligation_types_and_totals_are_explicit_without_score_changes (tests.unit.test_control_summary.ControlSummaryTests.test_b2_obligation_types_and_totals_are_explicit_without_score_changes) ... ok
test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved (tests.unit.test_control_summary.ControlSummaryTests.test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved) ... ok
test_distinct_sites_and_applications_have_separate_denominators (tests.unit.test_control_summary.ControlSummaryTests.test_distinct_sites_and_applications_have_separate_denominators) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_editorial_budget_is_word_neutral_and_rejects_relaxed_caps (tests.unit.test_editorial.EditorialTests.test_editorial_budget_is_word_neutral_and_rejects_relaxed_caps) ... ok
test_every_repetition_pins_outcomes_without_counting_new_trials (tests.unit.test_editorial.EditorialTests.test_every_repetition_pins_outcomes_without_counting_new_trials) ... ok
test_expected_exit_inventory_scope_and_source_pins_are_explicit (tests.unit.test_editorial.EditorialTests.test_expected_exit_inventory_scope_and_source_pins_are_explicit) ... ok
test_origin_epoch_is_retained_and_missing_reciprocal_edge_fails (tests.unit.test_editorial.EditorialTests.test_origin_epoch_is_retained_and_missing_reciprocal_edge_fails) ... ok
test_pins_ignore_timing_but_detect_terminal_and_attribution_mutations (tests.unit.test_editorial.EditorialTests.test_pins_ignore_timing_but_detect_terminal_and_attribution_mutations) ... ok
test_portable_metric_ids_preserve_every_numerical_payload (tests.unit.test_editorial.EditorialTests.test_portable_metric_ids_preserve_every_numerical_payload) ... ok
test_render_retains_c12_prose_fallback_and_both_tables (tests.unit.test_editorial.EditorialTests.test_render_retains_c12_prose_fallback_and_both_tables) ... ok
test_lineage_overlay_is_reciprocal_and_hash_pinned (tests.unit.test_epoch_o.EpochOTests.test_lineage_overlay_is_reciprocal_and_hash_pinned) ... ok
test_metrics_are_projected_from_new_raw_outputs (tests.unit.test_epoch_o.EpochOTests.test_metrics_are_projected_from_new_raw_outputs) ... ok
test_recorded_runtime_reproduces_zero_without_inflating_denominator (tests.unit.test_epoch_o.EpochOTests.test_recorded_runtime_reproduces_zero_without_inflating_denominator) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_bare_changed_comparison_count_fails_but_raw_output_is_preserved (tests.unit.test_function_granularity.FunctionGranularityTests.test_bare_changed_comparison_count_fails_but_raw_output_is_preserved) ... ok
test_site_function_changes_are_distinct_from_demonstrated_behavior (tests.unit.test_function_granularity.FunctionGranularityTests.test_site_function_changes_are_distinct_from_demonstrated_behavior) ... ok
test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed) ... ok
test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested) ... ok
test_source_extraction_preserves_decorators_and_function_boundary (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_source_extraction_preserves_decorators_and_function_boundary) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_step_requires_strict_simultaneous_change_and_reports_each_state (tests.unit.test_latency_states.LatencyStateTests.test_step_requires_strict_simultaneous_change_and_reports_each_state) ... ok
test_competing_missing_edges_and_cycles_fail (tests.unit.test_lineage.LineageTests.test_competing_missing_edges_and_cycles_fail) ... ok
test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads (tests.unit.test_lineage.LineageTests.test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_multi_fault_order_moves_attribution_without_changing_terminal (tests.unit.test_ordering.OrderingTests.test_multi_fault_order_moves_attribution_without_changing_terminal) ... ok
test_recorded_s2_s4_have_equal_terminals_under_both_orderings (tests.unit.test_ordering.OrderingTests.test_recorded_s2_s4_have_equal_terminals_under_both_orderings) ... ok
test_external_budget_preserves_all_claims_and_contextual_limitations (tests.unit.test_page_budget.PageBudgetTests.test_external_budget_preserves_all_claims_and_contextual_limitations) ... ok
test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun (tests.unit.test_page_budget.PageBudgetTests.test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun) ... ok
test_missing_budget_relaxed_limit_and_table_inventory_fail_closed (tests.unit.test_page_budget.PageBudgetTests.test_missing_budget_relaxed_limit_and_table_inventory_fail_closed) ... ok
test_missing_or_corrupted_content_pin_fails_the_gate (tests.unit.test_page_reports.PageReportTests.test_missing_or_corrupted_content_pin_fails_the_gate) ... ok
test_reports_pin_content_and_flag_density_without_recutting (tests.unit.test_page_reports.PageReportTests.test_reports_pin_content_and_flag_density_without_recutting) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence (tests.unit.test_prose.ProseTests.test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_deployer_retention_and_production_key_evidence_remain_missing (tests.unit.test_regulator.RegulatorTests.test_deployer_retention_and_production_key_evidence_remain_missing) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_proposed_biometric_fields_define_retrieval_and_distinct_persons (tests.unit.test_regulator.RegulatorTests.test_proposed_biometric_fields_define_retrieval_and_distinct_persons) ... FAIL
test_remote_scope_and_two_person_exception_follow_both_sources (tests.unit.test_regulator.RegulatorTests.test_remote_scope_and_two_person_exception_follow_both_sources) ... ok
test_versioned_map_pins_sources_without_changing_the_frozen_artifact (tests.unit.test_regulator.RegulatorTests.test_versioned_map_pins_sources_without_changing_the_frozen_artifact) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_claim_coverage_fractions_are_derived_from_real_sites (tests.unit.test_site_controls.SiteControlTests.test_claim_coverage_fractions_are_derived_from_real_sites) ... ok
test_each_real_site_has_a_control_and_mutation_sensitivity (tests.unit.test_site_controls.SiteControlTests.test_each_real_site_has_a_control_and_mutation_sensitivity) ... ok
test_instrumentation_covers_pinned_denominator_without_moving_stages (tests.unit.test_site_controls.SiteControlTests.test_instrumentation_covers_pinned_denominator_without_moving_stages) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

======================================================================
FAIL: test_proposed_biometric_fields_define_retrieval_and_distinct_persons (tests.unit.test_regulator.RegulatorTests.test_proposed_biometric_fields_define_retrieval_and_distinct_persons)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "D:\code\wga\tests\unit\test_regulator.py", line 165, in test_proposed_biometric_fields_define_retrieval_and_distinct_persons
    self.assertIn("no authentic OJ copy was fetched", " ".join(scope_opening.split()))
AssertionError: 'no authentic OJ copy was fetched' not found in 'The pinned legal text is the Commission service rendering, corroborated by an independent reproduction. No authentic Official Journal copy was fetched: EUR-Lex returned HTTP 202 without legal text. Paragraph hashes establish the identity of those reproductions, not official authenticity or current consolidation.'

----------------------------------------------------------------------
Ran 100 tests in 46.659s

FAILED (failures=1)
exit: 1
```

## Final submission verification

```text
D:\code\wga\.venv\Scripts\python.exe -B -m unittest discover -s tests -t . -v
test_historical_failure_is_archived_without_rewriting_its_scope (tests.unit.test_archive.ArchiveTests.test_historical_failure_is_archived_without_rewriting_its_scope) ... ok
test_effective_denominator_and_actual_first_failures (tests.unit.test_attribution.AttributionTests.test_effective_denominator_and_actual_first_failures) ... ok
test_semantic_positive_control_is_rejected_only_by_replay (tests.unit.test_attribution.AttributionTests.test_semantic_positive_control_is_rejected_only_by_replay) ... ok
test_b1_real_opa_bound_records_and_barrier (tests.unit.test_baseline.BaselineTests.test_b1_real_opa_bound_records_and_barrier) ... ok
test_b2_completeness_and_no_costed_repair (tests.unit.test_baseline.BaselineTests.test_b2_completeness_and_no_costed_repair) ... ok
test_resigned_corruptions_cannot_pass_b1 (tests.unit.test_baseline.BaselineTests.test_resigned_corruptions_cannot_pass_b1) ... ok
test_shape_rejects_invalid_identity_and_missing_decision_detail (tests.unit.test_baseline.BaselineTests.test_shape_rejects_invalid_identity_and_missing_decision_detail) ... ok
test_distinctness_rejects_forgery_stale_assertion_and_different_context (tests.unit.test_biometric_contract.BiometricContractTests.test_distinctness_rejects_forgery_stale_assertion_and_different_context) ... ok
test_distinctness_rejects_incomplete_or_duplicated_verifier_sets (tests.unit.test_biometric_contract.BiometricContractTests.test_distinctness_rejects_incomplete_or_duplicated_verifier_sets) ... ok
test_distinctness_requires_signed_resolution_not_two_opaque_refs (tests.unit.test_biometric_contract.BiometricContractTests.test_distinctness_requires_signed_resolution_not_two_opaque_refs) ... ok
test_paragraph_pins_resolve_without_relying_on_line_numbers (tests.unit.test_biometric_contract.BiometricContractTests.test_paragraph_pins_resolve_without_relying_on_line_numbers) ... ok
test_passive_camera_active_upload_and_phone_unlock_have_different_screening (tests.unit.test_biometric_contract.BiometricContractTests.test_passive_camera_active_upload_and_phone_unlock_have_different_screening) ... ok
test_unassessed_does_not_activate_biometric_minima_or_prove_exemption (tests.unit.test_biometric_contract.BiometricContractTests.test_unassessed_does_not_activate_biometric_minima_or_prove_exemption) ... ok
test_unknown_active_involvement_or_distance_blocks_assessed_screening (tests.unit.test_biometric_contract.BiometricContractTests.test_unknown_active_involvement_or_distance_blocks_assessed_screening) ... ok
test_use_end_before_start_rejected_across_offsets (tests.unit.test_biometric_contract.BiometricContractTests.test_use_end_before_start_rejected_across_offsets) ... ok
test_use_units_require_their_documented_lifecycle_boundaries (tests.unit.test_biometric_contract.BiometricContractTests.test_use_units_require_their_documented_lifecycle_boundaries) ... ok
test_bound_uses_unique_semantic_n_not_repeated_evaluations (tests.unit.test_bounded.BoundedTests.test_bound_uses_unique_semantic_n_not_repeated_evaluations) ... ok
test_new_metrics_keep_attribution_capabilities_and_source_hashes (tests.unit.test_bounded.BoundedTests.test_new_metrics_keep_attribution_capabilities_and_source_hashes) ... ok
test_portability_claim_is_scoped_to_parity_and_observed_latency (tests.unit.test_bounded.BoundedTests.test_portability_claim_is_scoped_to_parity_and_observed_latency) ... ok
test_break_even_unknown_equal_and_negative_costs_deny (tests.unit.test_candidate.CandidateTests.test_break_even_unknown_equal_and_negative_costs_deny) ... ok
test_candidate_rederives_every_corruption (tests.unit.test_candidate.CandidateTests.test_candidate_rederives_every_corruption) ... ok
test_cosignature_declarations_do_not_manufacture_time (tests.unit.test_candidate.CandidateTests.test_cosignature_declarations_do_not_manufacture_time) ... ok
test_fresh_valid_anchor_does_not_prove_sufficient_evidence (tests.unit.test_candidate.CandidateTests.test_fresh_valid_anchor_does_not_prove_sufficient_evidence) ... ok
test_malformed_inputs_and_duplicate_keys (tests.unit.test_candidate.CandidateTests.test_malformed_inputs_and_duplicate_keys) ... ok
test_outcome_phase_and_numeric_boolean_forgery_fail (tests.unit.test_candidate.CandidateTests.test_outcome_phase_and_numeric_boolean_forgery_fail) ... ok
test_stale_keeps_historical_verdict_and_blocks_new_execution (tests.unit.test_candidate.CandidateTests.test_stale_keeps_historical_verdict_and_blocks_new_execution) ... ok
test_winner_requires_strict_false_accept_and_latency_constraint (tests.unit.test_candidate.CandidateTests.test_winner_requires_strict_false_accept_and_latency_constraint) ... ok
test_display_rounding_retains_pinned_measurements_and_both_crossings (tests.unit.test_closure.ClosureTests.test_display_rounding_retains_pinned_measurements_and_both_crossings) ... ok
test_root_drift_fails_even_when_archived_pdf_and_source_are_valid (tests.unit.test_closure.ClosureTests.test_root_drift_fails_even_when_archived_pdf_and_source_are_valid) ... ok
test_root_writeup_matches_current_archived_source_and_its_pin (tests.unit.test_closure.ClosureTests.test_root_writeup_matches_current_archived_source_and_its_pin) ... ok
test_source_objects_reject_wrong_paths_even_with_the_correct_digest (tests.unit.test_closure.ClosureTests.test_source_objects_reject_wrong_paths_even_with_the_correct_digest) ... ok
test_denominators_come_from_pinned_code_and_preserve_granularity (tests.unit.test_control_sites.ControlSiteTests.test_denominators_come_from_pinned_code_and_preserve_granularity) ... ok
test_b2_obligation_types_and_totals_are_explicit_without_score_changes (tests.unit.test_control_summary.ControlSummaryTests.test_b2_obligation_types_and_totals_are_explicit_without_score_changes) ... ok
test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved (tests.unit.test_control_summary.ControlSummaryTests.test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved) ... ok
test_distinct_sites_and_applications_have_separate_denominators (tests.unit.test_control_summary.ControlSummaryTests.test_distinct_sites_and_applications_have_separate_denominators) ... ok
test_actual_pdf_has_four_current_pages (tests.unit.test_docs.DocsTests.test_actual_pdf_has_four_current_pages) ... ok
test_exact_claims_and_source_scope (tests.unit.test_docs.DocsTests.test_exact_claims_and_source_scope) ... ok
test_recorded_tournament_counts (tests.unit.test_docs.DocsTests.test_recorded_tournament_counts) ... ok
test_stale_prebuild_claim_fails_even_across_wrapped_lines (tests.unit.test_docs.DocsTests.test_stale_prebuild_claim_fails_even_across_wrapped_lines) ... ok
test_text_drift_missing_test_and_single_source_fail (tests.unit.test_docs.DocsTests.test_text_drift_missing_test_and_single_source_fail) ... ok
test_editorial_budget_is_word_neutral_and_rejects_relaxed_caps (tests.unit.test_editorial.EditorialTests.test_editorial_budget_is_word_neutral_and_rejects_relaxed_caps) ... ok
test_every_repetition_pins_outcomes_without_counting_new_trials (tests.unit.test_editorial.EditorialTests.test_every_repetition_pins_outcomes_without_counting_new_trials) ... ok
test_expected_exit_inventory_scope_and_source_pins_are_explicit (tests.unit.test_editorial.EditorialTests.test_expected_exit_inventory_scope_and_source_pins_are_explicit) ... ok
test_origin_epoch_is_retained_and_missing_reciprocal_edge_fails (tests.unit.test_editorial.EditorialTests.test_origin_epoch_is_retained_and_missing_reciprocal_edge_fails) ... ok
test_pins_ignore_timing_but_detect_terminal_and_attribution_mutations (tests.unit.test_editorial.EditorialTests.test_pins_ignore_timing_but_detect_terminal_and_attribution_mutations) ... ok
test_portable_metric_ids_preserve_every_numerical_payload (tests.unit.test_editorial.EditorialTests.test_portable_metric_ids_preserve_every_numerical_payload) ... ok
test_render_retains_c12_prose_fallback_and_both_tables (tests.unit.test_editorial.EditorialTests.test_render_retains_c12_prose_fallback_and_both_tables) ... ok
test_lineage_overlay_is_reciprocal_and_hash_pinned (tests.unit.test_epoch_o.EpochOTests.test_lineage_overlay_is_reciprocal_and_hash_pinned) ... ok
test_metrics_are_projected_from_new_raw_outputs (tests.unit.test_epoch_o.EpochOTests.test_metrics_are_projected_from_new_raw_outputs) ... ok
test_recorded_runtime_reproduces_zero_without_inflating_denominator (tests.unit.test_epoch_o.EpochOTests.test_recorded_runtime_reproduces_zero_without_inflating_denominator) ... ok
test_final_repetition_claim_keeps_failed_gate_and_stage_denominators (tests.unit.test_final.FinalTests.test_final_repetition_claim_keeps_failed_gate_and_stage_denominators) ... ok
test_bare_changed_comparison_count_fails_but_raw_output_is_preserved (tests.unit.test_function_granularity.FunctionGranularityTests.test_bare_changed_comparison_count_fails_but_raw_output_is_preserved) ... ok
test_site_function_changes_are_distinct_from_demonstrated_behavior (tests.unit.test_function_granularity.FunctionGranularityTests.test_site_function_changes_are_distinct_from_demonstrated_behavior) ... ok
test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed) ... ok
test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested) ... ok
test_source_extraction_preserves_decorators_and_function_boundary (tests.unit.test_instrumentation_link.InstrumentationLinkTests.test_source_extraction_preserves_decorators_and_function_boundary) ... ok
test_five_fresh_processes_do_not_inflate_effective_n (tests.unit.test_latency.LatencyTests.test_five_fresh_processes_do_not_inflate_effective_n) ... ok
test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed (tests.unit.test_latency.LatencyTests.test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed) ... ok
test_step_requires_strict_simultaneous_change_and_reports_each_state (tests.unit.test_latency_states.LatencyStateTests.test_step_requires_strict_simultaneous_change_and_reports_each_state) ... ok
test_competing_missing_edges_and_cycles_fail (tests.unit.test_lineage.LineageTests.test_competing_missing_edges_and_cycles_fail) ... ok
test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads (tests.unit.test_lineage.LineageTests.test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads) ... ok
test_binary_deferral_and_absent_cost_model_are_not_zero_cost (tests.unit.test_metrics.MetricTests.test_binary_deferral_and_absent_cost_model_are_not_zero_cost) ... ok
test_frozen_projection_preserves_timings_and_records_capabilities (tests.unit.test_metrics.MetricTests.test_frozen_projection_preserves_timings_and_records_capabilities) ... ok
test_multi_fault_order_moves_attribution_without_changing_terminal (tests.unit.test_ordering.OrderingTests.test_multi_fault_order_moves_attribution_without_changing_terminal) ... ok
test_recorded_s2_s4_have_equal_terminals_under_both_orderings (tests.unit.test_ordering.OrderingTests.test_recorded_s2_s4_have_equal_terminals_under_both_orderings) ... ok
test_external_budget_preserves_all_claims_and_contextual_limitations (tests.unit.test_page_budget.PageBudgetTests.test_external_budget_preserves_all_claims_and_contextual_limitations) ... ok
test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun (tests.unit.test_page_budget.PageBudgetTests.test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun) ... ok
test_missing_budget_relaxed_limit_and_table_inventory_fail_closed (tests.unit.test_page_budget.PageBudgetTests.test_missing_budget_relaxed_limit_and_table_inventory_fail_closed) ... ok
test_missing_or_corrupted_content_pin_fails_the_gate (tests.unit.test_page_reports.PageReportTests.test_missing_or_corrupted_content_pin_fails_the_gate) ... ok
test_reports_pin_content_and_flag_density_without_recutting (tests.unit.test_page_reports.PageReportTests.test_reports_pin_content_and_flag_density_without_recutting) ... ok
test_delayed_partial_pdf_is_not_published_early (tests.unit.test_pdf.PdfTests.test_delayed_partial_pdf_is_not_published_early) ... ok
test_metadata_variance_is_allowed_but_geometry_drift_is_detected (tests.unit.test_pdf.PdfTests.test_metadata_variance_is_allowed_but_geometry_drift_is_detected) ... ok
test_two_real_renders_pin_source_and_extracted_content_not_bytes (tests.unit.test_pdf.PdfTests.test_two_real_renders_pin_source_and_extracted_content_not_bytes) ... ok
test_wrong_header_stable_partial_and_absent_files_time_out (tests.unit.test_pdf.PdfTests.test_wrong_header_stable_partial_and_absent_files_time_out) ... ok
test_live_opa_cannot_reinterpret_a_different_pinned_policy (tests.unit.test_policy_pin.PolicyPinTests.test_live_opa_cannot_reinterpret_a_different_pinned_policy) ... ok
test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence (tests.unit.test_prose.ProseTests.test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence) ... ok
test_seven_candidates_keep_the_requested_status_partition (tests.unit.test_recount.RecountTests.test_seven_candidates_keep_the_requested_status_partition) ... ok
test_all_cited_source_bodies_match_pinned_hashes (tests.unit.test_regulator.RegulatorTests.test_all_cited_source_bodies_match_pinned_hashes) ... ok
test_deployer_retention_and_production_key_evidence_remain_missing (tests.unit.test_regulator.RegulatorTests.test_deployer_retention_and_production_key_evidence_remain_missing) ... ok
test_map_matches_normative_paragraphs_and_biometric_scope (tests.unit.test_regulator.RegulatorTests.test_map_matches_normative_paragraphs_and_biometric_scope) ... ok
test_present_paths_exist_and_proposed_biometric_fields_are_absent (tests.unit.test_regulator.RegulatorTests.test_present_paths_exist_and_proposed_biometric_fields_are_absent) ... ok
test_proposed_biometric_fields_define_retrieval_and_distinct_persons (tests.unit.test_regulator.RegulatorTests.test_proposed_biometric_fields_define_retrieval_and_distinct_persons) ... ok
test_remote_scope_and_two_person_exception_follow_both_sources (tests.unit.test_regulator.RegulatorTests.test_remote_scope_and_two_person_exception_follow_both_sources) ... ok
test_versioned_map_pins_sources_without_changing_the_frozen_artifact (tests.unit.test_regulator.RegulatorTests.test_versioned_map_pins_sources_without_changing_the_frozen_artifact) ... ok
test_expansion_and_evidence_tampering_fail (tests.unit.test_scope.ScopeTests.test_expansion_and_evidence_tampering_fail) ... ok
test_frozen_scope_has_no_unknowns (tests.unit.test_scope.ScopeTests.test_frozen_scope_has_no_unknowns) ... ok
test_unknowns_collisions_and_uninspected_targets_fail (tests.unit.test_scope.ScopeTests.test_unknowns_collisions_and_uninspected_targets_fail) ... ok
test_kill_is_not_softened_after_tie (tests.unit.test_semantic.SemanticTests.test_kill_is_not_softened_after_tie) ... ok
test_pinned_opa_selects_cheapest_repair_like_candidate (tests.unit.test_semantic.SemanticTests.test_pinned_opa_selects_cheapest_repair_like_candidate) ... ok
test_recorded_sweep_counts_identical_inputs_and_positive_controls (tests.unit.test_semantic.SemanticTests.test_recorded_sweep_counts_identical_inputs_and_positive_controls) ... ok
test_resigned_attacks_pass_authentication_before_replay (tests.unit.test_semantic.SemanticTests.test_resigned_attacks_pass_authentication_before_replay) ... ok
test_writeup_outcome_is_bound_to_recorded_semantic_metrics (tests.unit.test_semantic.SemanticTests.test_writeup_outcome_is_bound_to_recorded_semantic_metrics) ... ok
test_claim_coverage_fractions_are_derived_from_real_sites (tests.unit.test_site_controls.SiteControlTests.test_claim_coverage_fractions_are_derived_from_real_sites) ... ok
test_each_real_site_has_a_control_and_mutation_sensitivity (tests.unit.test_site_controls.SiteControlTests.test_each_real_site_has_a_control_and_mutation_sensitivity) ... ok
test_instrumentation_covers_pinned_denominator_without_moving_stages (tests.unit.test_site_controls.SiteControlTests.test_instrumentation_covers_pinned_denominator_without_moving_stages) ... ok
test_mismatch_uses_real_denominators_and_preserves_frozen_attribution (tests.unit.test_spec_mismatch.SpecMismatchTests.test_mismatch_uses_real_denominators_and_preserves_frozen_attribution) ... ok
test_every_real_test_is_tagged (tests.unit.test_tags.TagTests.test_every_real_test_is_tagged) ... ok
test_missing_and_duplicate_tags_fail (tests.unit.test_tags.TagTests.test_missing_and_duplicate_tags_fail) ... ok
test_bounded_xseries_and_unrun_load_stay_distinct (tests.unit.test_xseries.XSeriesTests.test_bounded_xseries_and_unrun_load_stay_distinct) ... ok
test_xseries_cli_preserves_existing_evidence (tests.unit.test_xseries.XSeriesTests.test_xseries_cli_preserves_existing_evidence) ... ok

----------------------------------------------------------------------
Ran 100 tests in 127.845s

OK
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -B -m ruff check . --no-cache
All checks passed!
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -B -m mypy --strict src tests harness check_project.py
Success: no issues found in 84 source files
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -B -m wga.docs_gate
{
  "status": "PASS",
  "claims_used": 23,
  "tagged_tests_percent": 100.0,
  "tests_available": 100,
  "failures": [],
  "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."
}
exit: 0
```

```text
D:\code\wga\.venv\Scripts\python.exe -B -m harness.regulator_review
{
  "map": {
    "path": "AUDIT_PACK/regulator/art12_map.md",
    "sha256": "104ba61f122ff621dcdcf7c88ad6527889a35a3fca801c902e2a774dd0524df7"
  },
  "map_version": "3.3",
  "map_git_blob_oid": "4807315388b972dbb2c155491eb8d768f4db6134",
  "artifact_state": "FROZEN",
  "requirement_rows": 11,
  "status_counts": {
    "PARTIAL": 4,
    "NOT_IMPLEMENTED": 7
  },
  "source_count": 17,
  "frozen_changes": [],
  "unchanged_artifact_paths": [
    "WRITEUP.md",
    "data/WRITEUP.pdf",
    "data/writeup_pages.json",
    "data/semantic_repeat_epoch_o.json",
    "data/semantic_metrics_epoch_o.json",
    "data/semantic_metrics_phase_f.json",
    "data/semantic_metrics_v2.json",
    "data/epoch_o_provenance.json",
    "data/repetition_pins_epoch_o.json",
    "data/page_claim_report_closure.json"
  ],
  "frozen_manifest": {
    "path": "data/frozen_evidence_phase_a.json",
    "sha256": "56079d95bd724c0f18a7bff5b330efc4c59fc24dc5b8be8a43182a30259c58ca"
  },
  "frozen_files_checked": 86,
  "paragraph_count": 50,
  "paragraph_pins": {
    "path": "data/regulator_paragraphs_v3.json",
    "sha256": "10ee455ace4b4cde5c32eff1ea3bfc38b84cffc81a8b1d8494fafaa59f5bf616"
  },
  "artifact_hashes": [
    {
      "path": "WRITEUP.md",
      "sha256": "a6d131e86e3e25f321c565ed16693b24f55620ef25babafb19311e0ea970300f"
    },
    {
      "path": "data/WRITEUP.pdf",
      "sha256": "289b7e74cdf7954c9a79d03ab9f8e90a6008213587b450eb170b8b01b42eae2c"
    },
    {
      "path": "data/writeup_pages.json",
      "sha256": "7a780824a159056353be3a4f75adfb89939e4402b370fe19ca929b9d40767102"
    },
    {
      "path": "data/semantic_repeat_epoch_o.json",
      "sha256": "80b65cd13ddbedba3cb1e804d0f57b6375d96ddc059b742c7614b201e64a8965"
    },
    {
      "path": "data/semantic_metrics_epoch_o.json",
      "sha256": "701c754e016da3e674b955676d28ae02219a8f1df90f01e1f7e2d05ff7009489"
    },
    {
      "path": "data/semantic_metrics_phase_f.json",
      "sha256": "8180271e0db76d04670667c8d1b15191e340315fbe77c2d178d06f94d5d085b0"
    },
    {
      "path": "data/semantic_metrics_v2.json",
      "sha256": "16932a2d7e6d27dd707c5053ede913082535db1f6df0e1101a654cfc38f28657"
    },
    {
      "path": "data/epoch_o_provenance.json",
      "sha256": "fb47a7a282610e324f947d33f540bfa2f1875ce26441286d64e1ba66144d4fab"
    },
    {
      "path": "data/repetition_pins_epoch_o.json",
      "sha256": "e3c42a1285b8f91a6943f12713f2919f9c5afb9a31eb9323ebbf0205a49eed17"
    },
    {
      "path": "data/page_claim_report_closure.json",
      "sha256": "4762a92aa3f44090ae237c5fff16b893032e2aaf1e26213470b5852c0d90af80"
    }
  ],
  "tournament_rerun": false,
  "pdf_rendered": false,
  "discrimination": "FAIL/TIE",
  "recorded_exit": 1,
  "effective_n_semantic": 360,
  "earlier_rejections": 180,
  "latency_verdict": "latency limb unstable",
  "X9": "NOT_RUN",
  "L3": "NOT_RUN",
  "legal_compliance_verified": false
}
exit: 0
```

Final submission checks (2026-12-20): the re-pinned map passed all 100 tests in 125.843 seconds. Ruff and strict mypy passed (84 files), as did the manifest check and git fsck --full. All 23 cited paths are tracked and resolve. The 86 frozen files are unchanged; no tournament was run.

| Prose measure | Original archived artifact | Submission |
| --- | ---: | ---: |
| Words (total / prose) | 2910 / 1487 | 2919 / 1497 |
| Em dashes | 0 | 0 |
| Semicolons (total / prose) | 75 / 22 | 65 / 12 |
| Prose triads, manually classified | 12 | 8 |
| Sentences | 89 | 92 |
| Sentence mean / population SD | 16.708 / 6.618 | 16.272 / 6.919 |
| Sentences below 8 / above 28 words | 5 / 5 | 8 / 6 |
| Paragraph pairs within 3 words | 7 | 5 |
| Bold / backtick spans | 5 / 95 | 5 / 96 |
| Table rows, excluding separators | 26 | 26 |
| Prose lines containing colon fragments | 5 | 5 |

The inventory splits at terminal punctuation followed by whitespace before removing Markdown emphasis. Front matter, headings, tables and source-list bullets are excluded from prose. The original archive reproduces the measured baseline. Neither document contains non-ASCII characters, the flagged lexical terms or the specified contrast constructions.

The lowercase OJ literal is retained inside a grammatical sentence. source_commit names the original archived v3.2 source; this_commit is absent. Clauses were split only with compensating combinations, and repeated source-pointer wording was cut. The tables and 4 PARTIAL / 7 NOT_IMPLEMENTED partition are unchanged. The SHA-256 is `443a1a1b5538764e9bff3fbbfe789fa5c6e60218e0eee042557cc0891e0a5eb0`; the Git blob is `89119493f68c6f3585e3918d13664ae1c4573c94`.

Seven recent main commits have the supplied author email; original archive commits were not rewritten. The archive's added README note identifies `1658c25` as the v3.2 source, since its original subject does not name the version. A CR-contaminated tree in that new note commit was repaired before publication, with only README.md differing from the original archive tip.

Cold read: the short warnings about missing evidence, the signed-token trust limitation and the legal purpose qualifications stay because they delimit the evidence. No further register-only change justified disturbing the pin. Technical module names stay because documents and tests import them. Raw legal sources stay byte-exact; escaped JSON preserves parsed values and paragraph hashes. Older command logs remain public in runs/regulator_v3_3/RESULTS.md, while current checks stay here.

The revised map consolidates the three commit-scope fields into `commit_scope` and keeps the original source identity. All table rows and paragraph pins are unchanged. Repeated caveats were removed or expressed directly; the trust limits on distinct-person assertions and use boundaries remain. The current map supersedes the prose recorded at `be9c1a9`, with SHA-256 `4063f44b299a73731bb1b4334805b5b6c7f091ddfa2f6b97f3d4b4519257118b` and blob `e9067b61d877d9675b8bc3037b1ca40bf9c2718c`.

All 100 tests passed in 50.340 seconds. Ruff and strict mypy passed, and the manifest verified all 86 frozen files unchanged. All 23 cited paths resolve. The original `1658c25` source remains on the public archive; no tournament was run. The combined commit-scope test still verifies the actual original Git source and its SHA-256 against the predecessor manifest.
