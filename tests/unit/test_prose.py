import unittest
from pathlib import Path

from tests.tag import level
from wga.docs_gate import results_digit_adjacency


class ProseTests(unittest.TestCase):
    @level("L0")
    def test_digit_letter_errors_fail_prose_but_raw_outputs_remain_evidence(self) -> None:
        self.assertTrue(results_digit_adjacency("Wait 30seconds."))
        self.assertTrue(results_digit_adjacency("latency 2x"))
        valid = "30 seconds; 2610.00327; `tla2tools`\n```json\n30seconds\n```\n[tool](https://example.test/2x)"
        self.assertEqual(results_digit_adjacency(valid), [])
        self.assertEqual(results_digit_adjacency(Path("RESULTS.md").read_text(encoding="utf-8")), [])
