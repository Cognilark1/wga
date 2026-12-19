import copy
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from pypdf import PdfReader

from harness.epoch_context import outcome_sha, repetition_pins, short_ids, validate_context
from tests.tag import level
from wga.docs_gate import editorial_budget, metric_lineage


class EditorialTests(unittest.TestCase):
    @level("L0")
    def test_every_repetition_pins_outcomes_without_counting_new_trials(self) -> None:
        root = Path.cwd()
        measured = repetition_pins(root)
        self.assertEqual(measured, json.loads(Path("data/repetition_pins_epoch_o.json").read_bytes()))
        self.assertTrue(measured["terminal_matches_frozen_and_f"])
        self.assertTrue(measured["semantic_attribution_outcomes_agree"])
        self.assertFalse(measured["independent_trials"])
        self.assertEqual(measured["effective_n_semantic"], 360)
        self.assertEqual(len(measured["repetitions"]), 5)
        self.assertEqual(len({r["full_repetition_sha256"] for r in measured["repetitions"]}), 5)

    @level("L0")
    def test_pins_ignore_timing_but_detect_terminal_and_attribution_mutations(self) -> None:
        repeated = json.loads(Path("data/semantic_repeat_epoch_o.json").read_bytes())
        original = repeated["repetitions"][0]["raw"]
        mutated = copy.deepcopy(original)
        mutated[0]["ms"] += 10
        mutated.reverse()
        self.assertEqual(outcome_sha(original, True), outcome_sha(mutated, True))
        mutated[0]["verdict"] = "FORGED"
        self.assertNotEqual(outcome_sha(original), outcome_sha(mutated))
        mutated = copy.deepcopy(original)
        mutated[0]["first_failing_field"] = "FORGED"
        self.assertEqual(outcome_sha(original), outcome_sha(mutated))
        self.assertNotEqual(outcome_sha(original, True), outcome_sha(mutated, True))
        with self.assertRaisesRegex(ValueError, "duplicate"):
            outcome_sha([original[0], original[0]])

    @level("L0")
    def test_expected_exit_inventory_scope_and_source_pins_are_explicit(self) -> None:
        self.assertEqual(validate_context(Path.cwd()), [])
        p = json.loads(Path("data/epoch_o_provenance.json").read_bytes())
        self.assertEqual(p["command_exit"], p["exit_expected"])
        self.assertIsNone(p["started_at"])
        self.assertIsNone(p["ended_at"])
        self.assertIsNone(p["python_engine"]["runtime_version"])
        self.assertEqual(p["opa_engine"]["runtime_version_status"], "INFERRED_FROM_HASH_ENFORCED_BINARY")
        for key, name in (("frozen_vector_source", "data/semantic_tournament.json"),
                ("attribution_source", "data/attribution_epoch_o.json"), ("frozen_manifest", "data/frozen_evidence_phase_a.json")):
            self.assertEqual(p[key], {"path": name, "sha256": hashlib.sha256(Path(name).read_bytes()).hexdigest()})
        self.assertNotIn("source_sha256", p)
        self.assertTrue(p["runtime_ancestry"]["frozen_publication_is_ancestor"])
        self.assertEqual(p["runtime_ancestry"]["commits_since_frozen_publication"], 22)

    @level("L0")
    def test_portable_metric_ids_preserve_every_numerical_payload(self) -> None:
        before = json.loads(Path("data/editorial_before/semantic_metrics_epoch_o.json").read_bytes())
        current = json.loads(Path("data/semantic_metrics_epoch_o.json").read_bytes())
        metadata = {"supersedes", "origin_epoch", "result_relation"}
        self.assertEqual({k: v for k, v in before.items() if k not in metadata},
            short_ids({k: v for k, v in current.items() if k not in metadata}, reverse=True))
        self.assertEqual(set(current["scores"]), {"B0", "B1", "B2"})
        self.assertEqual(current["discrimination"], "FAIL/TIE")
        self.assertEqual(current["latency_verdict"], "latency limb unstable")

    @level("L0")
    def test_origin_epoch_is_retained_and_missing_reciprocal_edge_fails(self) -> None:
        root = Path.cwd()
        self.assertEqual(metric_lineage(root), [])
        overlay = json.loads(Path("data/metric_lineage_epoch_o.json").read_bytes())
        self.assertEqual(overlay["artifacts"]["data/semantic_metrics_phase_f.json"]["state"], "ORIGIN")
        with tempfile.TemporaryDirectory() as directory:
            fixture = Path(directory)
            (fixture / "data").mkdir()
            for name in overlay["artifacts"]:
                (fixture / name).write_bytes((root / name).read_bytes())
            overlay["artifacts"]["data/semantic_metrics_phase_f.json"]["compared_by"] = []
            (fixture / "data/metric_lineage_epoch_o.json").write_text(json.dumps(overlay), encoding="utf-8")
            self.assertTrue(any("origin edge" in r for r in metric_lineage(fixture)))

    @level("L0")
    def test_editorial_budget_is_word_neutral_and_rejects_relaxed_caps(self) -> None:
        self.assertEqual(editorial_budget(Path.cwd()), [])
        manifest = json.loads(Path("data/editorial_revision_manifest.json").read_bytes())
        manifest["maximum_page4_words"] = 406
        original = Path.read_bytes

        def altered(path: Path) -> bytes:
            return json.dumps(manifest).encode() if path.name == "editorial_revision_manifest.json" else original(path)

        with patch.object(Path, "read_bytes", altered):
            self.assertTrue(editorial_budget(Path.cwd()))

    @level("L0")
    def test_render_retains_c12_prose_fallback_and_both_tables(self) -> None:
        pages = PdfReader("data/WRITEUP.pdf").pages
        self.assertEqual(len(pages), 4)
        fourth = " ".join((pages[3].extract_text() or "").split())
        self.assertIn("The control catalog covers binding", fourth)
        self.assertIn("re-derived the endpoint under a revised instrument", fourth)
        for category in ("S1", "S2", "S3", "S4", "S5", "S6"):
            self.assertIn(category, fourth)
        third = " ".join((pages[2].extract_text() or "").split())
        self.assertIn("Repetition", third)
        self.assertIn("1.467", third)
