import json
import unittest
from pathlib import Path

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
