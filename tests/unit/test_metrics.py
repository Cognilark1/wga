import json
import unittest
from pathlib import Path

from harness.metrics import costs, project, rates
from tests.tag import level


class MetricTests(unittest.TestCase):
    @level("L0")
    def test_binary_deferral_and_absent_cost_model_are_not_zero_cost(self) -> None:
        result = rates(["ADMIT", "DENY", "DENY"], False)
        self.assertEqual(result["admit_rate"], 1 / 3)
        self.assertEqual(result["deny_rate"], 2 / 3)
        self.assertIsNone(result["deferral_rate"])
        self.assertIn("not comparable", result["deferral_warning"])
        self.assertEqual(costs([0.0, 0.0], False)["usd_reason"], "no_cost_model")
        self.assertIsNone(costs([0.0, 0.0], False)["known_usd_median"])
        self.assertIsNone(costs([0.1, None], True)["median_usd"])
        self.assertEqual(costs([0.1, None], True)["known_usd_median"], 0.1)
        with self.assertRaises(ValueError):
            rates(["DEFER"], False)

    @level("L0")
    def test_frozen_projection_preserves_timings_and_records_capabilities(self) -> None:
        old = json.loads(Path("data/tournament.json").read_text(encoding="utf-8"))
        corrected = project(old)
        saved = json.loads(Path("data/tournament_rules21.json").read_text(encoding="utf-8"))
        self.assertEqual(corrected, saved)
        self.assertEqual(len(corrected["warning_rows"]), 1)
        for name, score in corrected["scores"].items():
            self.assertEqual(score["median_ms"], old["scores"][name]["median_ms"])
            self.assertEqual(score["false_accept"], old["scores"][name]["false_accept"])
            self.assertAlmostEqual(score["admit_rate"] + score["deny_rate"] + score["observed_defer_fraction"], 1.0)
        self.assertIsNone(corrected["scores"]["B2 aat_shape"]["known_usd_median"])
