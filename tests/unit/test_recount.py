import unittest
from pathlib import Path

from tests.tag import level


class RecountTests(unittest.TestCase):
    @level("L0")
    def test_seven_candidates_keep_the_requested_status_partition(self) -> None:
        text = Path("CONTRIBUTIONS.md").read_text(encoding="utf-8")
        rows = [line for line in text.splitlines() if line.startswith("| ") and any("| " + status + " |" in line for status in ("STRONG", "CONTESTED", "COVERED"))]
        self.assertEqual(len(rows), 7)
        self.assertEqual(sum("| STRONG |" in row for row in rows), 2)
        self.assertEqual(sum("| CONTESTED |" in row for row in rows), 3)
        self.assertEqual(sum("| COVERED |" in row for row in rows), 2)
        self.assertTrue(all(len(row.split("|")) == 7 for row in rows))
