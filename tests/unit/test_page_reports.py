import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from pypdf import PdfWriter

from harness.page_reports import density_flags
from tests.tag import level
from wga.docs_gate import page_claim_reports
from wga.writeup import content_fingerprint


class PageReportTests(unittest.TestCase):
    @level("L0")
    def test_reports_pin_content_and_flag_density_without_recutting(self) -> None:
        self.assertEqual(page_claim_reports(Path.cwd()), [])
        historical = json.loads(Path("data/page_claim_report_phase_m.json").read_bytes())
        self.assertEqual(historical["density_flags"][0]["source_word_count"], 392)
        self.assertEqual(historical["density_flags"][0]["page"], 4)
        self.assertEqual(density_flags([{"page": 1, "source_word_count": 350}]), [])
        self.assertEqual(len(density_flags([{"page": 1, "source_word_count": 351}])), 1)
        current = json.loads(Path("data/page_claim_report_closure.json").read_bytes())
        self.assertEqual(current["content_sha256"], content_fingerprint(Path("data/WRITEUP.pdf")))
        self.assertEqual(current["authorized_revisions"], ["C03", "C04", "C09", "C12", "C17", "C21"])
        self.assertEqual(current["density_flags"], [])
        self.assertEqual([r["source_word_count"] for r in current["historical_density_notes"]], [392, 406, 368])

    @level("L0")
    def test_missing_or_corrupted_content_pin_fails_the_gate(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "data").mkdir()
            pdf, source = root / "data/copy.pdf", root / "WRITEUP.md"
            writer = PdfWriter()
            writer.add_blank_page(width=100, height=100)
            writer.write(pdf)
            source.write_text("source", encoding="utf-8")
            report = {"state": "HISTORICAL", "pdf_path": "data/copy.pdf", "source_path": "WRITEUP.md",
                "pdf_sha256": hashlib.sha256(pdf.read_bytes()).hexdigest(), "writeup_source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
                "content_sha256": content_fingerprint(pdf)}
            path = root / "data/page_claim_report_test.json"
            path.write_text(json.dumps(report), encoding="utf-8")
            self.assertEqual(page_claim_reports(root), [])
            report.pop("content_sha256")
            path.write_text(json.dumps(report), encoding="utf-8")
            self.assertTrue(any("content_sha256 required" in f for f in page_claim_reports(root)))
            report["content_sha256"] = "0" * 64
            path.write_text(json.dumps(report), encoding="utf-8")
            self.assertTrue(any("content hash drift" in f for f in page_claim_reports(root)))
