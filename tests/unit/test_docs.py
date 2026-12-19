import copy
import json
import unittest
from pathlib import Path

import yaml

from tests.tag import level
from wga.docs_gate import evaluate
from wga.writeup import pagination


class DocsTests(unittest.TestCase):
    @level("L0")
    def test_actual_pdf_has_four_current_pages(self) -> None:
        self.assertEqual(pagination(Path.cwd())["page_count"], 4)

    @level("L0")
    def test_recorded_tournament_counts(self) -> None:
        report = json.loads(Path("data/tournament.json").read_text(encoding="utf-8"))
        for score in report["scores"].values():
            self.assertEqual(score["false_accept"], 0)
            self.assertEqual(score["corrupted_records"], 450)
            self.assertEqual(score["positive_admits"], 6)
            self.assertEqual(score["audit_closure"], 1.0)
            self.assertIsNone(score["median_usd"])
        self.assertEqual(set(report["comparisons"].values()), {"TIE"})

    @level("L0")
    def test_exact_claims_and_source_scope(self) -> None:
        result = evaluate(Path.cwd())
        self.assertEqual(result["status"], "PASS", result["failures"])
        self.assertNotIn("-3.0", Path("WRITEUP.md").read_text(encoding="utf-8"))

    @level("L0")
    def test_text_drift_missing_test_and_single_source_fail(self) -> None:
        ledger = yaml.safe_load(Path("claims/claims.yaml").read_text(encoding="utf-8"))
        for field, value in (("text", "drift"), ("test_id", "tests.missing"), ("source_status", "SINGLE_SOURCE"), ("level", "L3")):
            altered = copy.deepcopy(ledger)
            altered["F01"][field] = value
            self.assertEqual(evaluate(Path.cwd(), altered)["status"], "FAIL")
