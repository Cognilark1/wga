import copy
import json
import tempfile
import unittest
from pathlib import Path

from tests.tag import level
from wga.docs_gate import metric_lineage
from wga.witness.hash import digest


class LineageTests(unittest.TestCase):
    @level("L0")
    def test_one_current_artifact_has_reciprocal_edges_and_unchanged_payloads(self) -> None:
        self.assertEqual(metric_lineage(Path.cwd()), [])
        hashes = json.loads(Path("data/metric_payloads_before_lineage.json").read_bytes())
        for name, expected in hashes.items():
            artifact = json.loads(Path(name).read_bytes())
            payload = {k: v for k, v in artifact.items() if k not in ("epoch", "state", "supersedes", "superseded_by")}
            self.assertEqual(digest(payload), expected)

    @level("L0")
    def test_competing_missing_edges_and_cycles_fail(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "data").mkdir()
            a, b = "data/semantic_metrics_a.json", "data/semantic_metrics_b.json"
            for name in (a, b):
                (root / name).write_text(json.dumps({"version": 2}), encoding="utf-8")
            self.assertTrue(any("lack a lineage edge" in f for f in metric_lineage(root)))
            first = {"version": 2, "epoch": "C", "state": "SUPERSEDED", "supersedes": None, "superseded_by": b}
            second = {"version": 2, "epoch": "F", "state": "CURRENT", "supersedes": a, "superseded_by": None}
            for name, value in ((a, first), (b, second)):
                (root / name).write_text(json.dumps(value), encoding="utf-8")
            self.assertEqual(metric_lineage(root), [])
            cyclic = copy.deepcopy(first)
            cyclic["supersedes"] = b
            (root / a).write_text(json.dumps(cyclic), encoding="utf-8")
            self.assertTrue(any("cycle" in f for f in metric_lineage(root)))
