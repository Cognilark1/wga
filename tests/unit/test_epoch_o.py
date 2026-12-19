import json
import tempfile
import unittest
from pathlib import Path

import yaml

from harness.bounded import project
from harness.epoch_context import short_ids
from harness.epoch_o import ATTRIBUTION, METRICS, PROVENANCE, REPEATED, attribution, validate_provenance
from tests.tag import level
from wga.docs_gate import metric_lineage


class EpochOTests(unittest.TestCase):
    @level("L0")
    def test_recorded_runtime_reproduces_zero_without_inflating_denominator(self) -> None:
        root = Path.cwd()
        self.assertEqual(validate_provenance(root), [])
        provenance = json.loads(Path(PROVENANCE).read_bytes())
        repeated = json.loads(Path(REPEATED).read_bytes())
        self.assertTrue(provenance["reproduced_0_of_360"])
        self.assertEqual(provenance["command_exit"], 1)
        self.assertTrue(provenance["original_controls_pass"])
        self.assertFalse(provenance["independent_trials"])
        self.assertEqual(repeated["repeat"], 5)
        self.assertEqual(repeated["discrimination"], "FAIL/TIE")
        self.assertEqual(repeated["latency_verdict"], "latency limb unstable")
        for rep in repeated["repetitions"]:
            for score in rep["scores"].values():
                self.assertEqual((score["effective_n_semantic"], score["false_accept_semantic"]), (360, 0))
                self.assertEqual(score["original_verified"], 540)
        text = yaml.safe_load(Path("claims/claims.yaml").read_text(encoding="utf-8"))["C12"]["text"]
        self.assertIn("Epoch O", text)
        self.assertIn(provenance["runtime_commit"][:7], text)
        self.assertIn("re-derived the endpoint under a revised instrument", text)

    @level("L0")
    def test_metrics_are_projected_from_new_raw_outputs(self) -> None:
        repeated = json.loads(Path(REPEATED).read_bytes())
        derived = json.loads(Path(ATTRIBUTION).read_bytes())
        self.assertEqual(attribution(repeated), derived)
        self.assertEqual(derived["repetition_disagreements"], [])
        metrics = json.loads(Path(METRICS).read_bytes())
        metadata = {"sources", "epoch", "state", "supersedes", "superseded_by", "runtime_commit", "origin_epoch", "result_relation"}
        self.assertEqual(project(derived, repeated), short_ids({k: v for k, v in metrics.items() if k not in metadata}, reverse=True))
        for score in metrics["scores"].values():
            self.assertEqual((score["effective_n_semantic"], score["earlier_rejections"]), (360, 180))

    @level("L0")
    def test_lineage_overlay_is_reciprocal_and_hash_pinned(self) -> None:
        self.assertEqual(metric_lineage(Path.cwd()), [])
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "data").mkdir()
            a, b = "data/semantic_metrics_a.json", "data/semantic_metrics_b.json"
            for name in (a, b):
                (root / name).write_text(json.dumps({"version": 2}), encoding="utf-8")
            (root / "data/metric_lineage_epoch_o.json").write_text(json.dumps({"artifacts": {a: {"sha256": "wrong"}}}), encoding="utf-8")
            failures = metric_lineage(root)
            self.assertTrue(any("denominator" in f for f in failures))
            self.assertTrue(any("hash drift" in f for f in failures))
