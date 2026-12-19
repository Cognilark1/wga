import json
import unittest
from pathlib import Path

import yaml

from tests.tag import level


class FinalTests(unittest.TestCase):
    @level("L0")
    def test_final_repetition_claim_keeps_failed_gate_and_stage_denominators(self) -> None:
        report = json.loads(Path("data/semantic_repeat_phase_f.json").read_bytes())
        gate = json.loads(Path("data/final_gate_phase_f.json").read_bytes())
        ledger = yaml.safe_load(Path("claims/claims.yaml").read_text(encoding="utf-8"))
        self.assertEqual(report["repeat"], 5)
        self.assertEqual(report["discrimination"], "FAIL/TIE")
        self.assertEqual(set(report["comparisons"].values()), {"TIE"})
        self.assertFalse(report["kill_b1_beats_b0"])
        self.assertEqual(gate["commands"][-1]["exit"], 1)
        self.assertTrue(gate["commands"][-1]["expected_failed_diagnostic"])
        self.assertEqual(gate["frozen_changes"], [])
        self.assertEqual((gate["research_gate"], gate["X9"], gate["L3"]), ("FAIL", "NOT_RUN", "NOT_RUN"))
        for repetition in report["repetitions"]:
            for score in repetition["scores"].values():
                self.assertEqual(score["submitted_injections"], 540)
                self.assertEqual(score["effective_n_semantic"], 360)
                self.assertEqual(score["false_accept_semantic"], 0)
                self.assertEqual(score["original_verified"], 540)
            for cell in repetition["categories"]:
                self.assertEqual(cell["submitted"], 90)
                category = cell["category"].split("_")[0]
                early = {"S2": "shared_closure_binding", "S4": "control_origin_appraisal"}
                check = early.get(category, "semantic_rederivation")
                self.assertEqual(cell["first_failing_check_counts"][check], 90)
                self.assertEqual(cell["effective_n_semantic"], 0 if category in early else 90)
        for key in ("B1/B0", "B2/B0"):
            for field in ("min", "median", "max"):
                self.assertIn(str(report["ratio_distributions"][key][field]), ledger["C18"]["text"])
        self.assertIn(report["latency_verdict"], ledger["C18"]["text"])
