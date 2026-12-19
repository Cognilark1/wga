import json
import unittest
from pathlib import Path

from tests.tag import level
from wga.docs_gate import function_granularity_claims


class FunctionGranularityTests(unittest.TestCase):
    @level("L0")
    def test_site_function_changes_are_distinct_from_demonstrated_behavior(self) -> None:
        link = json.loads(Path("data/instrumentation_link.json").read_bytes())
        pins = json.loads(Path("data/site_logic_pins.json").read_bytes())
        self.assertNotIn("changed_comparison_sites", link)
        self.assertEqual(set(link["sites_in_changed_functions"]), {s["site"] for s in pins["sites"] if not s["enclosing_source_unchanged"]})
        self.assertEqual(len(link["sites_in_changed_functions"]), 34)
        self.assertEqual(link["demonstrated_behavior_changes"], len(link["demonstrated_behavior_change_details"]))
        self.assertEqual((link["demonstrated_behavior_changes"], link["hunks_logic"], link["hunks_additive"]), (2, 3, 2))
        self.assertTrue(link["post_hoc"])
        self.assertTrue(link["epoch_o_reproduced_0_of_360"])

    @level("L0")
    def test_bare_changed_comparison_count_fails_but_raw_output_is_preserved(self) -> None:
        self.assertTrue(function_granularity_claims("34 changed comparison sites", "test"))
        self.assertEqual(function_granularity_claims("34 sites in changed functions; 2 demonstrated behavior changes", "test"), [])
        self.assertEqual(function_granularity_claims("```text\n34 changed comparison sites\n```", "test"), [])
