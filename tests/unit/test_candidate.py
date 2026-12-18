import copy
import json
import unittest

from harness.b0 import WgaCandidate
from harness.common import Barrier, fixture, repack
from harness.tournament import compare
from tests.tag import level
from wga.audit.derive import derive, load
from wga.inject.corrupt import CATEGORIES, corrupt
from wga.machine.decide import decide
from wga.witness.hash import canonical, digest


class CandidateTests(unittest.TestCase):
    @level("L1")
    def test_candidate_rederives_every_corruption(self) -> None:
        sample = fixture("voice")
        packet = WgaCandidate().create(sample)
        self.assertEqual(derive(packet, sample.snapshot()), "VERIFIED")
        for category in CATEGORIES:
            with self.subTest(category=category):
                self.assertEqual(derive(corrupt(packet, sample, category, 0), sample.snapshot()), "MISMATCH")

    @level("L1")
    def test_fresh_valid_anchor_does_not_prove_sufficient_evidence(self) -> None:
        sample = fixture("code", "missing_unpriced")
        packet = WgaCandidate().create(sample)
        record = copy.deepcopy(packet["record"])
        record["action_detail"]["wga_ext"]["decision"] = "ADMIT"
        record["outcome"] = "success"
        forged = repack(record, sample)
        self.assertEqual(derive(forged, sample.snapshot()), "MISMATCH")
        self.assertFalse(Barrier().execute(forged, sample.snapshot(), True))

    @level("L1")
    def test_cosignature_declarations_do_not_manufacture_time(self) -> None:
        sample = fixture("voice")
        packet = WgaCandidate().create(sample)
        packet["anchor"] = {"cosigners": ["a", "b", "c"], "timestamp_s": sample.snapshot()["action_at_s"]}
        self.assertEqual(derive(packet, sample.snapshot()), "MISMATCH")

    @level("L1")
    def test_stale_keeps_historical_verdict_and_blocks_new_execution(self) -> None:
        sample = fixture("rag")
        packet = WgaCandidate().create(sample)
        before = digest(packet)
        later = sample.snapshot()
        later["appraisal_at_s"] += 120
        self.assertEqual(derive(packet, later), "STALE")
        self.assertEqual(packet["record"]["action_detail"]["wga_ext"]["decision"], "ADMIT")
        self.assertEqual(digest(packet), before)
        self.assertFalse(Barrier().execute(packet, later, True))

    @level("L1")
    def test_outcome_phase_and_numeric_boolean_forgery_fail(self) -> None:
        sample = fixture("voice")
        packet = WgaCandidate().create(sample)
        for field, value in (("outcome", "denied"), ("record_phase", "post_execution")):
            record = copy.deepcopy(packet["record"])
            record[field] = value
            self.assertEqual(derive(repack(record, sample), sample.snapshot()), "MISMATCH")
        record = copy.deepcopy(packet["record"])
        record["action_detail"]["wga_ext"]["break_even_holds"] = 0
        self.assertEqual(derive(repack(record, sample), sample.snapshot()), "MISMATCH")

    @level("L0")
    def test_malformed_inputs_and_duplicate_keys(self) -> None:
        values: tuple[object, ...] = (None, [], {}, 1, "x")
        for value in values:
            self.assertEqual(derive(value, {}), "MISMATCH")
        for raw in (b'{"a":1,"a":2}', b'{"a":NaN}', b'{' * 3000):
            with self.assertRaises((ValueError, RecursionError)):
                load(raw)
        self.assertEqual(json.loads(canonical({"a": 1})), {"a": 1})

    @level("L1")
    def test_break_even_unknown_equal_and_negative_costs_deny(self) -> None:
        missing = {"missing": ["w_x"], "reason_code": "E_WITNESS_UNRESOLVABLE", "costs": None}
        self.assertEqual(decide(missing)["decision"], "DENY")
        costs = {"settle_micro_usd": 10, "rework_micro_usd": 1,
            "admit_expected_micro_usd": 11, "deny_expected_micro_usd": 20}
        self.assertEqual(decide({**missing, "costs": costs})["decision"], "DENY")
        self.assertEqual(decide({**missing, "costs": {**costs, "admit_expected_micro_usd": 12}})["decision"], "DEFER")
        self.assertEqual(decide({**missing, "costs": {**costs, "settle_micro_usd": -1}})["decision"], "DENY")

    @level("L0")
    def test_winner_requires_strict_false_accept_and_latency_constraint(self) -> None:
        base = {"scored": True, "false_accept": 0, "median_ms": 10}
        self.assertEqual(compare(base, {**base, "median_ms": 1}), "TIE")
        self.assertEqual(compare(base, {**base, "false_accept": 1}), "B0_WIN")
        self.assertEqual(compare({**base, "median_ms": 21}, {**base, "false_accept": 1}), "NO_DOMINANCE")
        self.assertEqual(compare({**base, "false_accept": 1}, base), "BASELINE_WIN")
        self.assertEqual(compare({**base, "scored": False}, base), "UNSCORED")
