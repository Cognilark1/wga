import json
import unittest
from pathlib import Path

from harness.ordering import report
from tests.tag import level


class OrderingTests(unittest.TestCase):
    @level("L0")
    def test_recorded_s2_s4_have_equal_terminals_under_both_orderings(self) -> None:
        result = report(Path.cwd())
        self.assertEqual(result, json.loads(Path("data/terminal_invariance_phase_q.json").read_bytes()))
        self.assertEqual(result["gate"], "PASS")
        self.assertEqual(len(result["sampled_injections"]), 2)
        for row in result["sampled_injections"]:
            self.assertEqual(row["origin_first"]["terminal"], "MISMATCH")
            self.assertEqual(row["completeness_first"]["terminal"], "MISMATCH")
            self.assertEqual(row["current_b2_terminal"], "MISMATCH")
            self.assertEqual(row["original_origin_first"], "VERIFIED")
            self.assertEqual(row["original_completeness_first"], "VERIFIED")

    @level("L0")
    def test_multi_fault_order_moves_attribution_without_changing_terminal(self) -> None:
        diagnostic = report(Path.cwd())["multi_fault_diagnostic"]
        self.assertEqual(diagnostic["origin_first"]["terminal"], diagnostic["completeness_first"]["terminal"])
        self.assertEqual(diagnostic["origin_first"]["first_failing_check"], "control_origin_appraisal")
        self.assertEqual(diagnostic["completeness_first"]["first_failing_check"], "shared_closure_binding")
