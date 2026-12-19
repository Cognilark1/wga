import hashlib
import json
import unittest
from pathlib import Path

from tests.tag import level


class ArchiveTests(unittest.TestCase):
    @level("L0")
    def test_historical_failure_is_archived_without_rewriting_its_scope(self) -> None:
        index = json.loads(Path("data/archive/index.json").read_text(encoding="utf-8"))
        archived = Path(index["archived_path"])
        self.assertEqual(hashlib.sha256(archived.read_bytes()).hexdigest(), index["sha256"])
        self.assertFalse(Path(index["previous_path"]).exists())
        old = json.loads(archived.read_text(encoding="utf-8"))
        current = json.loads(Path(index["superseded_by"]).read_text(encoding="utf-8"))
        self.assertEqual(old["prebuild_gate"], "FAIL")
        self.assertEqual(old["unknown_operational_rows"], 67)
        self.assertEqual(current["targets"], 19)
        self.assertEqual(current["unknown_bits"], 0)
        self.assertEqual(index["status"], "SUPERSEDED")
