import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from phd_tools import cli, library

SAMPLE = {
    "themes": [
        {"id": 1, "slug": "memory", "title": "Memory"},
        {"id": 2, "slug": "other", "title": "Other"},
    ],
    "items": [
        {
            "citekey": "alpha2024",
            "title": "Hopfield Networks for Memory",
            "authors": ["Alice Alpha"],
            "year": 2024,
            "venue": "Some Conference",
            "venue_short": "SC 2024",
            "themes": [1],
            "starred": True,
            "tags": ["starred", "theme:memory"],
            "aliases": ["Old Hopfield title"],
            "notes": "",
            "abstract": "Associative memory and attention.",
            "doi": "10.1234/alpha",
            "arxiv_id": "2401.00001",
        },
        {
            "citekey": "beta2020",
            "title": "Another Paper on Graphs",
            "authors": ["Bob Beta"],
            "year": 2020,
            "venue": "Other Venue",
            "venue_short": "OV 2020",
            "themes": [2],
            "starred": False,
            "tags": ["theme:other"],
            "aliases": [],
            "notes": "",
            "abstract": "Graphs.",
            "doi": "10.1234/beta",
            "arxiv_id": None,
        },
    ],
}


class LibraryTests(unittest.TestCase):
    def test_load_library_from_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "references.json"
            path.write_text(json.dumps(SAMPLE), encoding="utf-8")
            data = library.load_library(path)
        self.assertEqual(len(data["items"]), 2)

    def test_search_matches_title_author_alias_and_abstract(self):
        items = SAMPLE["items"]
        self.assertEqual(library.search_items(items, "hopfield")[0]["citekey"], "alpha2024")
        self.assertEqual(library.search_items(items, "alice")[0]["citekey"], "alpha2024")
        self.assertEqual(library.search_items(items, "Old Hopfield")[0]["citekey"], "alpha2024")
        self.assertEqual(library.search_items(items, "attention")[0]["citekey"], "alpha2024")

    def test_theme_and_starred_filters(self):
        items = SAMPLE["items"]
        self.assertEqual([x["citekey"] for x in library.filter_items(items, theme=2)], ["beta2020"])
        self.assertEqual([x["citekey"] for x in library.filter_items(items, starred_only=True)], ["alpha2024"])
        self.assertEqual(library.search_items(items, "graph", theme=1), [])

    def test_find_by_citekey_is_case_insensitive(self):
        self.assertEqual(library.find_by_citekey(SAMPLE["items"], "ALPHA2024")["title"], "Hopfield Networks for Memory")
        self.assertIsNone(library.find_by_citekey(SAMPLE["items"], "missing"))

    def test_cli_library_list_starred_json(self):
        with patch.object(cli.library, "load_library", return_value=SAMPLE):
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = cli.main(["library", "list", "--starred", "--json"])
        self.assertEqual(code, 0)
        data = json.loads(out.getvalue())
        self.assertEqual([item["citekey"] for item in data], ["alpha2024"])

    def test_cli_library_search(self):
        with patch.object(cli.library, "load_library", return_value=SAMPLE):
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = cli.main(["library", "search", "graphs"])
        self.assertEqual(code, 0)
        self.assertIn("beta2020", out.getvalue())
        self.assertIn("Wyniki: 1", out.getvalue())
