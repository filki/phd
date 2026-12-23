import tempfile
import unittest
from datetime import date
from pathlib import Path

from phd_tools import notes
from phd_tools.models import Paper


def sample_paper():
    return Paper(
        source="arxiv",
        source_id="2405.12399",
        title="Diffusion for World Modeling: Visual Details Matter in Atari",
        authors=["Eloi Alonso", "Adam Jelley"],
        year=2024,
        abstract="World models constitute a promising approach.",
        url="https://arxiv.org/abs/2405.12399",
        doi="10.1234/example",
        venue="NeurIPS 2024 (Spotlight)",
        categories=["cs.LG"],
    )


class NotesTests(unittest.TestCase):
    def test_slugify_handles_polish_and_punctuation(self):
        self.assertEqual(
            notes.slugify("Świat modeli: prion-like self-repair!"),
            "swiat-modeli-prion-like-self-repair",
        )
        self.assertEqual(notes.slugify(""), "paper")

    def test_first_author_slug_handles_both_name_orders(self):
        paper = sample_paper()
        self.assertEqual(notes.first_author_slug(paper), "alonso")
        paper.authors = ["Alonso, Eloi"]
        self.assertEqual(notes.first_author_slug(paper), "alonso")

    def test_note_filename_uses_date_author_and_title(self):
        self.assertEqual(
            notes.note_filename(sample_paper(), date(2026, 1, 2)),
            "2026-01-02-alonso-diffusion-for-world-modeling-visual-details-matter-in-atari.md",
        )

    def test_render_note_contains_metadata_and_sections(self):
        rendered = notes.render_note(sample_paper(), date(2026, 1, 2))
        self.assertIn("Diffusion for World Modeling", rendered)
        self.assertIn("https://arxiv.org/abs/2405.12399", rendered)
        self.assertIn("10.1234/example", rendered)
        self.assertIn("## 4. Ograniczenia i wątpliwości", rendered)
        self.assertIn("World models constitute", rendered)

    def test_create_note_dry_run_does_not_write_and_second_call_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            notes_dir = Path(tmp)
            target = notes.create_note(
                sample_paper(), notes_dir=notes_dir, on=date(2026, 1, 2), dry_run=True
            )
            self.assertFalse(target.exists())
            written = notes.create_note(
                sample_paper(), notes_dir=notes_dir, on=date(2026, 1, 2)
            )
            self.assertTrue(written.exists())
            self.assertEqual(written, target)
            with self.assertRaises(FileExistsError):
                notes.create_note(sample_paper(), notes_dir=notes_dir, on=date(2026, 1, 2))
