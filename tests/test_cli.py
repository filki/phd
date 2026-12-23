import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from phd_tools import cli
from phd_tools.models import Paper
from phd_tools.net import NetworkError


def sample_paper():
    return Paper(
        source="arxiv",
        source_id="2405.12399",
        title="Diffusion for World Modeling: Visual Details Matter in Atari",
        authors=["Eloi Alonso", "Adam Jelley"],
        year=2024,
        abstract="Abstract text.",
        url="https://arxiv.org/abs/2405.12399",
        doi="10.1234/example",
        venue="NeurIPS 2024 (Spotlight)",
        categories=["cs.LG"],
    )


class CliTests(unittest.TestCase):
    def test_search_json_prints_serialized_papers(self):
        with patch.object(cli.arxiv_client, "search", return_value=[sample_paper()]) as mocked:
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = cli.main(["search", "world", "models", "--source", "arxiv", "--limit", "2", "--json"])
        self.assertEqual(code, 0)
        data = json.loads(out.getvalue())
        self.assertEqual(data[0]["source_id"], "2405.12399")
        self.assertEqual(mocked.call_args.args, ("world models",))
        self.assertEqual(mocked.call_args.kwargs, {"limit": 2, "sort": "relevance"})

    def test_search_both_keeps_arxiv_results_when_openalex_fails(self):
        with patch.object(cli.arxiv_client, "search", return_value=[sample_paper()]):
            with patch.object(cli.openalex_client, "search", side_effect=NetworkError("limit")):
                out = io.StringIO()
                err = io.StringIO()
                with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                    code = cli.main(["search", "world", "models", "--source", "both", "--json"])
        self.assertEqual(code, 0)
        self.assertEqual(len(json.loads(out.getvalue())), 1)
        self.assertIn("[uwaga] OpenAlex", err.getvalue())

    def test_show_json_uses_resolved_paper(self):
        with patch.object(cli, "_resolve_identifier", return_value=sample_paper()):
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = cli.main(["show", "2405.12399", "--json"])
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out.getvalue())["title"], sample_paper().title)

    def test_note_dry_run_does_not_write(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch.object(cli, "_resolve_identifier", return_value=sample_paper()):
                with patch.object(cli.notes, "repo_root", return_value=Path(tmp)):
                    out = io.StringIO()
                    with contextlib.redirect_stdout(out):
                        code = cli.main(["note", "2405.12399", "--date", "2026-01-02", "--dry-run"])
            self.assertEqual(code, 0)
            self.assertIn("dry-run", out.getvalue())
            self.assertFalse(list(Path(tmp).rglob("*.md")))

    def test_unknown_identifier_returns_1(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            code = cli.main(["show", "not-an-id"])
        self.assertEqual(code, 1)
