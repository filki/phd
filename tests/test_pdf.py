import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from phd_tools import pdf


class PdfTests(unittest.TestCase):
    def test_search_text_finds_pages_and_requires_all_terms(self):
        text = "pierwsza strona\nworld models\n\fdruga strona\nworld models world models"
        hits = pdf.search_text(text, "world models")
        self.assertEqual([hit[0] for hit in hits], [2, 1])
        self.assertEqual(pdf.search_text(text, "prion"), [])
        self.assertEqual(pdf.search_text(text, "world zzzz"), [])

    def test_search_text_snippet_contains_query_context(self):
        hits = pdf.search_text("xx\nA sentence about world models.\nyy", "world models")
        self.assertEqual(len(hits), 1)
        self.assertIn("world models", hits[0][2])

    def test_download_arxiv_pdf_checks_pdf_header(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch.object(pdf, "fetch_bytes", return_value=b"%PDF-1.4 fake") as mocked:
                dest = pdf.download_arxiv_pdf("2405.12399", Path(tmp))
            self.assertTrue(dest.exists())
            self.assertEqual(dest.name, "2405.12399.pdf")
            self.assertEqual(mocked.call_args.args[0], "https://arxiv.org/pdf/2405.12399")

    def test_download_arxiv_pdf_rejects_html_error_page(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch.object(pdf, "fetch_bytes", return_value=b"<html>error</html>"):
                with self.assertRaises(pdf.PdfError):
                    pdf.download_arxiv_pdf("2405.12399", Path(tmp))

    def test_download_arxiv_pdf_does_not_redownload_existing_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            existing = Path(tmp) / "2405.12399.pdf"
            existing.write_bytes(b"%PDF-1.4 existing")
            with patch.object(pdf, "fetch_bytes") as mocked:
                result = pdf.download_arxiv_pdf("2405.12399", Path(tmp))
            self.assertEqual(result, existing)
            mocked.assert_not_called()
