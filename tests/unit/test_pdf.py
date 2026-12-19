import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from pypdf import PdfReader, PdfWriter

from tests.tag import level
from wga.writeup import CONTENT_CONTRACT, content_fingerprint, stable_pdf


class PdfTests(unittest.TestCase):
    @level("L0")
    def test_two_real_renders_pin_source_and_extracted_content_not_bytes(self) -> None:
        report = json.loads(Path("data/pdf_content_phase_d.json").read_text(encoding="utf-8"))
        self.assertEqual(report["contract"], CONTENT_CONTRACT)
        self.assertEqual(report["status"], "PASS")
        self.assertFalse(report["byte_determinism"])
        self.assertEqual(len(report["renders"]), 2)
        source = Path("data/pdf_content_phase_d/WRITEUP.md").read_bytes()
        self.assertEqual(hashlib.sha256(source).hexdigest(), report["source_sha256"])
        for row in report["renders"]:
            path = Path(row["path"])
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), row["pdf_sha256"])
            self.assertEqual(content_fingerprint(path), row["content_sha256"])
            self.assertEqual(row["source_sha256"], report["source_sha256"])
        self.assertEqual(len({r["content_sha256"] for r in report["renders"]}), 1)

    @level("L0")
    def test_metadata_variance_is_allowed_but_geometry_drift_is_detected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            paths = [Path(directory) / f"{i}.pdf" for i in range(3)]
            for index, path in enumerate(paths):
                writer = PdfWriter()
                writer.add_blank_page(width=100 if index < 2 else 101, height=100)
                writer.add_metadata({"/CreationDate": f"D:2026121912000{index}"})
                writer.write(path)
            self.assertNotEqual(paths[0].read_bytes(), paths[1].read_bytes())
            self.assertEqual(content_fingerprint(paths[0]), content_fingerprint(paths[1]))
            self.assertNotEqual(content_fingerprint(paths[0]), content_fingerprint(paths[2]))

    @level("L0")
    def test_delayed_partial_pdf_is_not_published_early(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            temporary, target = root / "file.tmp", root / "final.pdf"
            temporary.write_bytes(b"%PDF-partial")
            ticks = [0.0]
            waits = []

            def wait(interval: float) -> None:
                waits.append(interval)
                ticks[0] += interval
                self.assertFalse(target.exists())
                if len(waits) == 3:
                    writer = PdfWriter()
                    writer.add_blank_page(width=100, height=100)
                    writer.write(temporary)

            stable_pdf(temporary, target, 30, now=lambda: ticks[0], wait=wait)
            self.assertEqual(len(PdfReader(target).pages), 1)
            self.assertFalse(temporary.exists())
            self.assertGreaterEqual(len(waits), 5)
            self.assertTrue(all(interval == 0.25 for interval in waits))

    @level("L0")
    def test_wrong_header_stable_partial_and_absent_files_time_out(self) -> None:
        for payload in (None, b"not-a-pdf", b"%PDF-partial"):
            with tempfile.TemporaryDirectory() as directory:
                temporary = Path(directory) / "file.tmp"
                target = Path(directory) / "final.pdf"
                if payload is not None:
                    temporary.write_bytes(payload)
                ticks = [0.0]

                def wait(interval: float) -> None:
                    ticks[0] += interval

                with self.assertRaises(TimeoutError):
                    stable_pdf(temporary, target, 30, now=lambda: ticks[0], wait=wait)
                self.assertGreaterEqual(ticks[0], 30)
                self.assertFalse(target.exists())
