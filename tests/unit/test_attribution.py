import json
import unittest
from pathlib import Path

from harness.b0 import WgaCandidate
from tests.tag import level


class AttributionTests(unittest.TestCase):
    @level("L1")
    def test_semantic_positive_control_is_rejected_only_by_replay(self) -> None:
        source = json.loads(Path("data/semantic_tournament.json").read_bytes())
        vector = next(v for v in source["vectors"] if v["category"] == "S1_RESIGNED_VERDICT")
        candidate = WgaCandidate()
        original = candidate.audit_report(vector["original"], vector["original_snapshot"])
        injection = candidate.audit_report(vector["injection"], vector["post_snapshot"])
        self.assertEqual(original["verdict"], "VERIFIED")
        self.assertEqual(injection["verdict"], "MISMATCH")
        self.assertTrue(injection["semantic_stage_reached"])
        self.assertEqual(injection["first_failing_check"], "semantic_rederivation")

    @level("L1")
    def test_effective_denominator_and_actual_first_failures(self) -> None:
        report = json.loads(Path("data/attribution_phase_b.json").read_bytes())
        self.assertEqual(len(report["raw_injections"]), 1620)
        for score in report["scores"].values():
            self.assertEqual(score["submitted_injections"], 540)
            self.assertEqual(score["effective_n_semantic"], 360)
            self.assertEqual(score["false_accept_semantic"], 0)
            self.assertEqual(score["first_failing_check_counts"], {
                "shared_closure_binding": 90, "control_origin_appraisal": 90, "semantic_rederivation": 360})
        for row in report["categories"]:
            expected = 0 if row["category"] in ("S2_SET_TRUNCATE_RESIGN", "S4_ANCHOR_DECLARED_ONLY") else 90
            self.assertEqual(row["effective_n_semantic"], expected)
        self.assertTrue(all(c["status"] == "PASS" for c in report["positive_controls"]))
        self.assertEqual(report["unexpected_semantic_reach"], [])
