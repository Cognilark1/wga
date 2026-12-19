import copy
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml
from pypdf import PdfWriter

from harness.epoch_context import validate_context
from harness.page_budget import rounded_latencies
from tests.tag import level
from wga.docs_gate import page_claim_reports
from wga.writeup import content_fingerprint


class ClosureTests(unittest.TestCase):
    @level("L0")
    def test_source_objects_reject_wrong_paths_even_with_the_correct_digest(self) -> None:
        self.assertEqual(validate_context(Path.cwd()), [])
        provenance = json.loads(Path("data/epoch_o_provenance.json").read_bytes())
        original = Path.read_bytes
        for key in ("frozen_vector_source", "attribution_source", "frozen_manifest"):
            altered = copy.deepcopy(provenance)
            altered[key]["path"] = "wrong-path.json"

            def read(path: Path) -> bytes:
                return json.dumps(altered).encode() if path.name == "epoch_o_provenance.json" else original(path)

            with patch.object(Path, "read_bytes", read):
                self.assertTrue(any("evidence path/hash drift" in r for r in validate_context(Path.cwd())))

    @level("L0")
    def test_root_writeup_matches_current_archived_source_and_its_pin(self) -> None:
        report = json.loads(Path("data/page_claim_report_closure.json").read_bytes())
        root_hash = hashlib.sha256(Path("WRITEUP.md").read_bytes()).hexdigest()
        self.assertEqual(root_hash, hashlib.sha256(Path(report["source_path"]).read_bytes()).hexdigest())
        self.assertEqual(root_hash, report["writeup_source_sha256"])
        self.assertEqual(report["actual_page_count"], 4)
        self.assertEqual(report["per_page"][3]["source_word_count"], 350)
        self.assertEqual(report["density_flags"], [])

    @level("L0")
    def test_root_drift_fails_even_when_archived_pdf_and_source_are_valid(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "data").mkdir()
            pdf = root / "data/WRITEUP.pdf"
            writer = PdfWriter()
            writer.add_blank_page(width=100, height=100)
            writer.write(pdf)
            source = root / "data/archived.md"
            source.write_text("pinned source", encoding="utf-8")
            (root / "WRITEUP.md").write_text("pinned source", encoding="utf-8")
            report = {"state": "CURRENT", "pdf_path": "data/WRITEUP.pdf", "source_path": "data/archived.md",
                "pdf_sha256": hashlib.sha256(pdf.read_bytes()).hexdigest(),
                "writeup_source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
                "content_sha256": content_fingerprint(pdf), "per_page": [{"page": 1, "source_word_count": 100}],
                "density_threshold_source_words": 350, "density_flags": []}
            (root / "data/page_claim_report_test.json").write_text(json.dumps(report), encoding="utf-8")
            self.assertEqual(page_claim_reports(root), [])
            (root / "WRITEUP.md").write_text("drifted source", encoding="utf-8")
            failures = page_claim_reports(root)
            self.assertEqual(failures, ["page_claim_report_test.json: root WRITEUP differs from archived source"])

    @level("L0")
    def test_display_rounding_retains_pinned_measurements_and_both_crossings(self) -> None:
        claims = yaml.safe_load(Path("claims/claims.yaml").read_text(encoding="utf-8"))
        prior = json.loads(Path("data/page_claims_before_m.json").read_bytes())["claims"]
        self.assertEqual(claims["C21"]["text"], rounded_latencies(prior["C21"]))
        for epoch, name in (("C", "data/semantic_metrics_v2.json"), ("F", "data/semantic_metrics_phase_f.json")):
            values = json.loads(Path(name).read_bytes())["ratio_distributions"]["B1/B0"]
            displayed = f"{values['min']:.3f}\u2013{values['max']:.3f} ({epoch})"
            self.assertIn(displayed, claims["C17"]["text"])
            self.assertLess(values["min"], 2.0)
            self.assertGreater(values["max"], 2.0)
        repeated = json.loads(Path("data/semantic_repeat_epoch_o.json").read_bytes())
        for rep in repeated["repetitions"]:
            self.assertEqual(len(rep["raw"]), 3240)
            self.assertEqual(sum(r["kind"] == "original" for r in rep["raw"]), 1620)
            self.assertEqual(sum(r["kind"] == "injection" for r in rep["raw"]), 1620)
