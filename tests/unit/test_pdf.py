import tempfile
import unittest
from pathlib import Path

from pypdf import PdfReader, PdfWriter

from tests.tag import level
from wga.writeup import stable_pdf


class PdfTests(unittest.TestCase):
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
