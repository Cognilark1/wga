import copy
import unittest
from pathlib import Path

from harness.b1 import OpaBoundLog
from harness.b2 import AatShape
from harness.common import Barrier, fixture, repack
from harness.opa import Opa
from harness.schema import shape_errors
from tests.tag import level
from wga.inject.corrupt import CATEGORIES, corrupt


class BaselineTests(unittest.TestCase):
    @level("L1")
    def test_b2_completeness_and_no_costed_repair(self) -> None:
        baseline = AatShape()
        sample = fixture("code", "missing_priced")
        packet = baseline.create(sample)
        self.assertEqual(packet["record"]["action_detail"]["wga_ext"]["decision"], "DENY")
        self.assertEqual(baseline.derive(packet, sample.snapshot()), "VERIFIED")
        packet["completeness"]["action_detail"]["record_count"] = 2
        self.assertEqual(baseline.derive(packet, sample.snapshot()), "MISMATCH")

    @level("L1")
    def test_b1_real_opa_bound_records_and_barrier(self) -> None:
        with Opa(Path.cwd()) as engine:
            baseline = OpaBoundLog(engine)
            for condition, expected in (("valid", "ADMIT"), ("missing_priced", "DEFER"), ("missing_unpriced", "DENY"), ("invalid", "DEFER"), ("correlated", "DEFER")):
                sample = fixture("voice", condition)
                packet = baseline.create(sample)
                self.assertEqual(shape_errors(packet["record"]), [])
                self.assertEqual(packet["record"]["action_detail"]["wga_ext"]["decision"], expected)
                self.assertEqual(baseline.derive(packet, sample.snapshot()), "VERIFIED")
                barrier = Barrier()
                self.assertEqual(barrier.execute(packet, sample.snapshot(), True), expected == "ADMIT")
                self.assertFalse(barrier.execute(packet, sample.snapshot(), True))

    @level("L1")
    def test_resigned_corruptions_cannot_pass_b1(self) -> None:
        with Opa(Path.cwd()) as engine:
            baseline = OpaBoundLog(engine)
            sample = fixture("code")
            packet = baseline.create(sample)
            for category in CATEGORIES:
                with self.subTest(category=category):
                    self.assertEqual(baseline.derive(corrupt(packet, sample, category, 0), sample.snapshot()), "MISMATCH")
            # A dishonest operator can obtain a valid anchor for a false decision.
            bad = copy.deepcopy(packet["record"])
            bad["action_detail"]["wga_ext"]["break_even_holds"] = 0
            self.assertEqual(baseline.derive(repack(bad, sample), sample.snapshot()), "MISMATCH")

    @level("L0")
    def test_shape_rejects_invalid_identity_and_missing_decision_detail(self) -> None:
        with Opa(Path.cwd()) as engine:
            packet = OpaBoundLog(engine).create(fixture("voice"))
        bad = copy.deepcopy(packet["record"])
        bad["agent_id"] = "not a uri"
        self.assertTrue(shape_errors(bad))
        bad = copy.deepcopy(packet["record"])
        del bad["action_detail"]["decision_type"]
        self.assertTrue(shape_errors(bad))
