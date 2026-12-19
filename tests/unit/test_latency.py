import json
import unittest
from pathlib import Path

import yaml

from harness.repeated import ratio_distribution
from tests.tag import level


class LatencyTests(unittest.TestCase):
    @level("L0")
    def test_two_x_crossing_is_unstable_and_boundary_is_not_relaxed(self) -> None:
        self.assertEqual(ratio_distribution([1.8, 2.2])["limb"], "latency limb unstable")
        self.assertFalse(ratio_distribution([1.8, 2.0])["crosses_2"])
        self.assertTrue(ratio_distribution([2.0, 2.001])["crosses_2"])
        self.assertEqual(ratio_distribution([2.1, 2.2])["limb"], "stable outside 2x")

    @level("L1")
    def test_five_fresh_processes_do_not_inflate_effective_n(self) -> None:
        report = json.loads(Path("data/latency_phase_c.json").read_bytes())
        self.assertEqual(report["repeat"], 5)
        self.assertEqual(len({r["opa_pid"] for r in report["repetitions"]}), 5)
        for score in report["scores"].values():
            self.assertEqual(len(score["median_ms_distribution"]["values"]), 5)
            self.assertEqual(score["effective_n_semantic"], 360)
            self.assertEqual(score["semantic_evaluations"], 1800)
            self.assertEqual(score["submitted_injections"], 540)
            self.assertEqual(score["false_accept"], 0)
        for repetition in report["repetitions"]:
            for score in repetition["scores"].values():
                self.assertEqual(score["original_verified"], 540)
                self.assertEqual(score["positive_admits"], 540)
        self.assertEqual(report["latency_verdict"], "latency limb unstable")
        ledger = yaml.safe_load(Path("claims/claims.yaml").read_text(encoding="utf-8"))
        self.assertIn(report["latency_verdict"], ledger["C15"]["text"])
        for key in ("B1/B0", "B2/B0"):
            for field in ("min", "median", "max"):
                self.assertIn(str(report["ratio_distributions"][key][field]), ledger["C15"]["text"])
