import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from harness.xseries import run
from tests.tag import level


class XSeriesTests(unittest.TestCase):
    @level("L0")
    def test_xseries_cli_preserves_existing_evidence(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "existing.json"
            target.write_bytes(b"frozen-evidence")
            process = subprocess.run([sys.executable, "-m", "harness.xseries", "--out", str(target)],
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=30)
            self.assertNotEqual(process.returncode, 0)
            self.assertIn(b"refusing to overwrite", process.stdout)
            self.assertEqual(target.read_bytes(), b"frozen-evidence")

    @level("L1")
    def test_bounded_xseries_and_unrun_load_stay_distinct(self) -> None:
        result = run()
        self.assertEqual(result["X1"]["sets"], 10000)
        self.assertEqual(result["X1"]["demotions"], 0)
        self.assertEqual(result["X9"]["status"], "NOT_RUN")
        self.assertEqual(len(result["X8"]["profiles"]), 6)
