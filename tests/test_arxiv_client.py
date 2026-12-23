import unittest
from unittest.mock import patch

from phd_tools import arxiv_client

SAMPLE_FEED = """<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom" xmlns:arxiv="http://arxiv.org/schemas/atom">
  <entry>
    <id>http://arxiv.org/abs/2405.12399v2</id>
    <updated>2024-10-30T14:34:49Z</updated>
    <published>2024-05-20T22:51:05Z</published>
    <title>Diffusion for World Modeling: Visual Details Matter in Atari</title>
    <summary>World models constitute a promising approach for reinforcement learning.</summary>
    <author><name>Eloi Alonso</name></author>
    <author><name>Adam Jelley</name></author>
    <link href="https://arxiv.org/abs/2405.12399v2" rel="alternate" type="text/html"/>
    <category term="cs.LG" scheme="http://arxiv.org/schemas/atom"/>
    <category term="cs.AI" scheme="http://arxiv.org/schemas/atom"/>
    <arxiv:primary_category term="cs.LG"/>
    <arxiv:comment>NeurIPS 2024 (Spotlight)</arxiv:comment>
    <arxiv:doi>10.1234/example</arxiv:doi>
  </entry>
</feed>
"""


class ArxivClientTests(unittest.TestCase):
    def test_normalize_arxiv_id_handles_urls_versions_and_prefix(self):
        cases = {
            "2405.12399": "2405.12399",
            "arXiv:2405.12399v2": "2405.12399",
            "https://arxiv.org/abs/2405.12399v2": "2405.12399",
            "http://arxiv.org/pdf/2405.12399.pdf": "2405.12399",
            "https://arxiv.org/abs/2405.12399?context=cs": "2405.12399",
        }
        for raw, expected in cases.items():
            self.assertEqual(arxiv_client.normalize_arxiv_id(raw), expected)

    def test_looks_like_arxiv_id(self):
        self.assertTrue(arxiv_client.looks_like_arxiv_id("2405.12399v2"))
        self.assertTrue(arxiv_client.looks_like_arxiv_id("https://arxiv.org/abs/2405.12399"))
        self.assertFalse(arxiv_client.looks_like_arxiv_id("transformers"))
        self.assertFalse(arxiv_client.looks_like_arxiv_id("10.1038/example"))

    def test_parse_feed_returns_paper_fields(self):
        papers = arxiv_client.parse_feed(SAMPLE_FEED)
        self.assertEqual(len(papers), 1)
        paper = papers[0]
        self.assertEqual(paper.source, "arxiv")
        self.assertEqual(paper.source_id, "2405.12399")
        self.assertEqual(paper.title, "Diffusion for World Modeling: Visual Details Matter in Atari")
        self.assertEqual(paper.authors, ["Eloi Alonso", "Adam Jelley"])
        self.assertEqual(paper.year, 2024)
        self.assertEqual(paper.doi, "10.1234/example")
        self.assertEqual(paper.venue, "NeurIPS 2024 (Spotlight)")
        self.assertEqual(paper.url, "https://arxiv.org/abs/2405.12399v2")
        self.assertEqual(paper.categories[0], "cs.LG")
        self.assertIn("World models constitute", paper.abstract)

    def test_build_search_query_plain_and_raw_syntax(self):
        self.assertEqual(
            arxiv_client.build_search_query("world models and prions"),
            "all:world AND all:models AND all:prions",
        )
        self.assertEqual(
            arxiv_client.build_search_query('all:"world models"'),
            'all:"world models"',
        )
        self.assertEqual(arxiv_client.build_search_query("cat:cs.LG"), "cat:cs.LG")

    def test_search_passes_api_parameters(self):
        with patch.object(arxiv_client, "fetch_text", return_value=SAMPLE_FEED) as mocked:
            papers = arxiv_client.search("world models", limit=3, sort="newest")
        self.assertEqual(len(papers), 1)
        args, kwargs = mocked.call_args
        self.assertEqual(args[0], arxiv_client.ARXIV_API_URL)
        params = kwargs["params"]
        self.assertEqual(params["max_results"], 3)
        self.assertEqual(params["sortBy"], "submittedDate")
        self.assertEqual(params["search_query"], "all:world AND all:models")

    def test_fetch_by_id_returns_none_for_empty_feed(self):
        with patch.object(arxiv_client, "fetch_text", return_value="<feed/>"):
            self.assertIsNone(arxiv_client.fetch_by_id("2405.12399"))
