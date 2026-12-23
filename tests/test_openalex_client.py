import os
import unittest
from unittest.mock import patch

from phd_tools import openalex_client


def sample_work():
    return {
        "id": "https://openalex.org/W123456",
        "display_name": "A paper about world models",
        "publication_year": 2024,
        "authorships": [
            {"author": {"display_name": "Alice Author"}},
            {"author": {"display_name": "Bob Builder"}},
        ],
        "doi": "https://doi.org/10.1234/abcd",
        "abstract_inverted_index": {"Hello": [0], "world": [1], "models": [2]},
        "cited_by_count": 12,
        "primary_location": {
            "source": {"display_name": "NeurIPS"},
            "landing_page_url": "https://example.org/paper",
        },
        "topics": [{"display_name": "Artificial Intelligence"}],
    }


class OpenAlexClientTests(unittest.TestCase):
    def test_abstract_is_restored_in_word_order(self):
        self.assertEqual(
            openalex_client.abstract_from_inverted_index({"world": [1], "Hello": [0]}),
            "Hello world",
        )
        self.assertEqual(openalex_client.abstract_from_inverted_index(None), "")

    def test_parse_works_maps_fields(self):
        papers = openalex_client.parse_works({"results": [sample_work()]})
        self.assertEqual(len(papers), 1)
        paper = papers[0]
        self.assertEqual(paper.source, "openalex")
        self.assertEqual(paper.source_id, "W123456")
        self.assertEqual(paper.title, "A paper about world models")
        self.assertEqual(paper.authors, ["Alice Author", "Bob Builder"])
        self.assertEqual(paper.year, 2024)
        self.assertEqual(paper.doi, "10.1234/abcd")
        self.assertEqual(paper.citations, 12)
        self.assertEqual(paper.venue, "NeurIPS")
        self.assertEqual(paper.abstract, "Hello world models")

    def test_search_sends_api_key_from_environment(self):
        env = {"OPENALEX_API_KEY": "test-key", "PHD_OPENALEX_MAILTO": "me@example.com"}
        with patch.dict(os.environ, env, clear=False):
            with patch.object(openalex_client, "fetch_json", return_value={"results": [sample_work()]}) as mocked:
                papers = openalex_client.search("world models", limit=2)
        self.assertEqual(len(papers), 1)
        _, kwargs = mocked.call_args
        self.assertEqual(kwargs["params"]["api_key"], "test-key")
        self.assertEqual(kwargs["params"]["mailto"], "me@example.com")
        self.assertEqual(kwargs["params"]["per-page"], 2)
        self.assertEqual(kwargs["params"]["search"], "world models")

    def test_newest_sort_uses_publication_date(self):
        with patch.object(openalex_client, "fetch_json", return_value={"results": []}) as mocked:
            openalex_client.search("world models", sort="newest")
        self.assertEqual(mocked.call_args.kwargs["params"]["sort"], "publication_date:desc")

    def test_looks_like_identifiers(self):
        self.assertTrue(openalex_client.looks_like_doi("10.1038/s41586-023-06792-0"))
        self.assertTrue(openalex_client.looks_like_doi("https://doi.org/10.1038/s41586-023-06792-0"))
        self.assertTrue(openalex_client.looks_like_openalex_id("W123456"))
        self.assertTrue(openalex_client.looks_like_openalex_id("https://openalex.org/W123456"))
        self.assertFalse(openalex_client.looks_like_doi("2405.12399"))
