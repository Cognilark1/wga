import copy
import json
import unittest
from pathlib import Path

from tests.tag import level
from wga.probe.novelty import evaluate

ROOT = Path(__file__).resolve().parents[2]


class ScopeTests(unittest.TestCase):
    @level("L0")
    def test_frozen_scope_has_no_unknowns(self) -> None:
        report = evaluate(json.loads((ROOT / "data/matrix.json").read_text(encoding="utf-8")), ROOT)
        self.assertEqual(report["status"], "PASS", report["failures"])
        self.assertEqual(report["targets"], 19)

    @level("L0")
    def test_unknowns_collisions_and_uninspected_targets_fail(self) -> None:
        matrix = json.loads((ROOT / "data/matrix.json").read_text(encoding="utf-8"))
        for kind in ("unknown", "collision", "uninspected"):
            changed = copy.deepcopy(matrix)
            target = changed["inspection_targets"][0]
            if kind == "unknown":
                target["members"][0]["has_external_anchor"] = None
            elif kind == "collision":
                for field in ("has_external_anchor", "has_typed_deferral", "has_hostile_rederive"):
                    target["members"][0][field] = True
            else:
                target["inspection_status"] = "UNINSPECTED"
            with self.subTest(kind=kind):
                self.assertEqual(evaluate(changed, ROOT)["status"], "FAIL")

    @level("L0")
    def test_expansion_and_evidence_tampering_fail(self) -> None:
        matrix = json.loads((ROOT / "data/matrix.json").read_text(encoding="utf-8"))
        changed = copy.deepcopy(matrix)
        changed["rows"][0]["group_size"] += 1
        self.assertEqual(evaluate(changed, ROOT)["status"], "FAIL")
        changed = copy.deepcopy(matrix)
        changed["inspection_targets"][0]["members"][0]["inspection_evidence"][0]["sha256"] = "0" * 64
        self.assertEqual(evaluate(changed, ROOT)["status"], "FAIL")
