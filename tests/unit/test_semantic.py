import copy
import json
import unittest
from pathlib import Path

import yaml

from harness.aat import attach_completeness
from harness.b0 import WgaCandidate
from harness.b1 import OpaBoundLog
from harness.b2 import AatShape
from harness.common import fixture
from harness.opa import Opa
from harness.semantic import CATEGORIES, SEEDS, attack, demotion, stages
from harness.tournament import Contestant
from tests.tag import level
from wga.machine.decide import decide


class SemanticTests(unittest.TestCase):
    @level("L0")
    def test_writeup_outcome_is_bound_to_recorded_semantic_metrics(self) -> None:
        report = json.loads(Path("data/attribution_phase_b.json").read_text(encoding="utf-8"))
        ledger = yaml.safe_load(Path("claims/claims.yaml").read_text(encoding="utf-8"))
        self.assertEqual(report["contribution_status"], "DOCUMENTED_EXTENSION_TO_OPA_BOUND_LOGS")
        for name, score in report["scores"].items():
            self.assertEqual(score["false_accept_semantic"], 0)
            self.assertEqual(score["original_verified"], 540)
            self.assertEqual(score["effective_n_semantic"], 360)
            self.assertIn("360", ledger["C10"]["text"])
        self.assertIn("FAIL/TIE", ledger["C10"]["text"])

    @level("L1")
    def test_resigned_attacks_pass_authentication_before_replay(self) -> None:
        with Opa(Path.cwd()) as opa:
            contestants: list[Contestant] = [WgaCandidate(), OpaBoundLog(opa), AatShape()]
            for category in CATEGORIES:
                sample = fixture("voice")
                original = attach_completeness(contestants[0].create(sample), sample)
                packet, post = attack(original, sample, category, 0)
                checks = stages(packet, post.snapshot())
                self.assertTrue(checks["signature_and_anchor_bytes"], category)
                self.assertTrue(checks["completeness_statement"], category)
                self.assertEqual(checks["shared_closure"], category not in (CATEGORIES[1], CATEGORIES[3]))
                for contender in contestants:
                    self.assertEqual(contender.derive(original, sample.snapshot()), "VERIFIED")
                    self.assertEqual(contender.derive(copy.deepcopy(packet), post.snapshot()), "MISMATCH")

    @level("L1")
    def test_pinned_opa_selects_cheapest_repair_like_candidate(self) -> None:
        with Opa(Path.cwd()) as opa:
            sample = fixture("rag", "missing_priced")
            costs = sample.snapshot()["costs"]
            value = {"missing": ["w_x"], "reason_code": "E_WITNESS_UNRESOLVABLE", "costs": costs,
                "repair_options": [{**costs, "choice": "b"}, {**costs, "choice": "a"}]}
            expected = decide(value)
            self.assertEqual(expected["repair_choice"], "a")
            self.assertEqual(opa.evaluate(value, opa.policy_sha256), expected)
            value["repair_options"] = [{**costs, "choice": "expensive", "settle_micro_usd": 10000},
                {**costs, "choice": "cheap", "settle_micro_usd": 500}]
            self.assertEqual(decide(value)["repair_choice"], "cheap")
            self.assertEqual(opa.evaluate(value, opa.policy_sha256), decide(value))

    @level("L0")
    def test_kill_is_not_softened_after_tie(self) -> None:
        scores = {name: {"scored": True, "false_accept": 0} for name in ("B0 wga", "B1 opa_bound_log", "B2 aat_shape")}
        self.assertEqual(demotion(scores), "DOCUMENTED_EXTENSION_TO_OPA_BOUND_LOGS")
        scores["B1 opa_bound_log"]["false_accept"] = 1
        self.assertEqual(demotion(scores), "SEMANTIC_REDERIVATION_CANDIDATE")
        scores["B0 wga"]["false_accept"] = 1
        self.assertEqual(demotion(scores), "B0_ASSURANCE_KILLED")

    @level("L1")
    def test_recorded_sweep_counts_identical_inputs_and_positive_controls(self) -> None:
        report = json.loads(Path("data/semantic_tournament.json").read_text(encoding="utf-8"))
        self.assertEqual(report["seeds"], list(SEEDS))
        self.assertEqual(len(report["cells"]), 54)
        for cell in report["cells"]:
            for key in ("originals", "original_verified", "original_admits", "injections", "authenticated_injections", "renewed_completeness"):
                self.assertEqual(cell[key], 30, (cell["category"], key))
            self.assertEqual(sum(cell["terminals"].values()), 30)
            self.assertEqual(cell["false_accept"], 0)
        grouped: dict[tuple[int, str, int, str], list[dict[str, object]]] = {}
        for row in report["raw"]:
            vector_key = (row["seed"], row["category"], row["index"], row["kind"])
            grouped.setdefault(vector_key, []).append(row)
        for rows in grouped.values():
            self.assertEqual(len(rows), 3)
            self.assertEqual(len({row["packet_digest"] for row in rows}), 1)
            self.assertEqual(len({row["snapshot_digest"] for row in rows}), 1)
