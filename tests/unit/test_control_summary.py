import json
import unittest
from pathlib import Path

import yaml

from harness.control_summary import summary
from tests.tag import level
from wga.docs_gate import mutation_count_claims


class ControlSummaryTests(unittest.TestCase):
    @level("L0")
    def test_distinct_sites_and_applications_have_separate_denominators(self) -> None:
        result = summary(Path.cwd())
        self.assertEqual(result, json.loads(Path("data/controls_phase_g.json").read_bytes()))
        self.assertEqual((result["distinct_sites"], result["applications"], result["applications_killed"]), (34, 92, 92))
        self.assertFalse(result["tournament_rerun"])
        self.assertIn("post-hoc", result["validation"])

    @level("L0")
    def test_bare_mutation_counts_fail_but_frozen_raw_output_is_preserved(self) -> None:
        for text in ("92/92 killed", "92 mutants killed"):
            self.assertTrue(mutation_count_claims(text, "test"))
        self.assertEqual(mutation_count_claims("34 comparison sites; 92/92 applications killed", "test"), [])
        self.assertEqual(mutation_count_claims("```text\n92/92 killed\n```\n", "test"), [])
        self.assertTrue(mutation_count_claims("92/92 killed\n\napplications", "test"))

    @level("L0")
    def test_b2_obligation_types_and_totals_are_explicit_without_score_changes(self) -> None:
        result = summary(Path.cwd())
        mix = result["obligation_mix"]
        b2 = mix["B2 aat_shape"]
        b0 = mix["B0 wga"]
        self.assertEqual((b2["semantic_obligations"], b2["extra_completeness_obligations"]), (4, 4))
        self.assertEqual(b2["not_applicable_semantic"], ["repair_choice", "repair_total_micro_usd"])
        self.assertEqual(b2["not_applicable_reason"], "no_cost_model")
        self.assertEqual((b2["total_including_origin"], b0["total_including_origin"]), (32, 30))
        self.assertEqual((b2["total_excluding_origin"], b0["total_excluding_origin"]), (31, 29))
        self.assertFalse(result["score_adjustment"])
        scores = json.loads(Path("data/attribution_phase_b.json").read_bytes())["scores"]
        self.assertTrue(all(s["false_accept_semantic"] == 0 for s in scores.values()))
        text = yaml.safe_load(Path("claims/claims.yaml").read_text(encoding="utf-8"))["C22"]["text"]
        for phrase in ("four semantic obligations", "four completeness", "32 versus 30", "31 versus 29", "types are not", "post-hoc"):
            self.assertIn(phrase, text)
