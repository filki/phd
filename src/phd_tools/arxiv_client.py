from __future__ import annotations

import re
from xml.etree import ElementTree as ET

from .models import Paper
from .net import fetch_text

ARXIV_API_URL = "https://export.arxiv.org/api/query"
_ATOM = "{http://www.w3.org/2005/Atom}"
_ARXIV = "{http://arxiv.org/schemas/atom}"
_ARXIV_ID_RE = re.compile(
    r"(?:\d{4}\.\d{4,5}|[a-z][a-z\-]*(?:\.[a-z\-]+)?/\d{7})(?:v\d+)?",
    re.IGNORECASE,
)
_STOPWORDS = {
    "a", "an", "the", "and", "or", "of", "in", "on", "for", "to", "with", "about",
}


def normalize_arxiv_id(value: str) -> str:
    """Normalise an arXiv id, URL, or arxiv: prefix to the bare id."""
    raw = value.strip()
    prefixes = (
        "https://arxiv.org/abs/",
        "http://arxiv.org/abs/",
        "https://arxiv.org/pdf/",
        "http://arxiv.org/pdf/",
        "arxiv.org/abs/",
        "arxiv.org/pdf/",
    )
    for prefix in prefixes:
        if raw.lower().startswith(prefix.lower()):
            raw = raw[len(prefix):]
            break
    if raw.lower().startswith("arxiv:"):
        raw = raw[6:]
    raw = raw.split("?", 1)[0].strip("/")
    if raw.lower().endswith(".pdf"):
        raw = raw[:-4]
    raw = re.sub(r"v\d+$", "", raw, flags=re.IGNORECASE)
    return raw.strip("/")


def looks_like_arxiv_id(value: str) -> bool:
    return bool(_ARXIV_ID_RE.fullmatch(normalize_arxiv_id(value)))


def _text(element: ET.Element | None) -> str:
    if element is None:
        return ""
    return " ".join("".join(element.itertext()).split())


def parse_feed(xml_text: str) -> list[Paper]:
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError as exc:
        raise ValueError(f"Nie udało się sparsować odpowiedzi arXiv: {exc}") from exc

    papers: list[Paper] = []
    for entry in root.findall(_ATOM + "entry"):
        arxiv_id = normalize_arxiv_id(_text(entry.find(_ATOM + "id")))
        if not arxiv_id:
            continue

        authors = [
            _text(author.find(_ATOM + "name"))
            for author in entry.findall(_ATOM + "author")
        ]
        authors = [author for author in authors if author]

        url = f"https://arxiv.org/abs/{arxiv_id}"
        for link in entry.findall(_ATOM + "link"):
            if link.attrib.get("rel") == "alternate" and link.attrib.get("href"):
                url = link.attrib["href"]
                break

        published = _text(entry.find(_ATOM + "published"))
        year = int(published[:4]) if published[:4].isdigit() else None
        journal_ref = _text(entry.find(_ARXIV + "journal_ref"))
        comment = _text(entry.find(_ARXIV + "comment"))
        venue = journal_ref or comment or None
        doi = _text(entry.find(_ARXIV + "doi")) or None

        categories: list[str] = []
        primary = entry.find(_ARXIV + "primary_category")
        if primary is not None and primary.attrib.get("term"):
            categories.append(primary.attrib["term"])
        for category in entry.findall(_ATOM + "category"):
            term = category.attrib.get("term")
            if term and term not in categories:
                categories.append(term)

        papers.append(
            Paper(
                source="arxiv",
                source_id=arxiv_id,
                title=_text(entry.find(_ATOM + "title")),
                authors=authors,
                year=year,
                abstract=_text(entry.find(_ATOM + "summary")),
                url=url,
                doi=doi,
                venue=venue,
                categories=categories,
            )
        )
    return papers


def build_search_query(query: str) -> str:
    """Turn a plain query into an arXiv all: query, or leave arXiv syntax alone."""
    query = query.strip()
    if not query:
        raise ValueError("Puste zapytanie.")
    if re.search(r"[:\"()]", query) or re.search(r"\b(?:AND|OR|ANDNOT)\b", query):
        return query
    terms = [
        term for term in query.split() if term.casefold() not in _STOPWORDS
    ]
    if not terms:
        terms = query.split()
    return " AND ".join(f"all:{term}" for term in terms)


def search(query: str, limit: int = 8, sort: str = "relevance") -> list[Paper]:
    if limit < 1:
        raise ValueError("limit musi być ≥ 1")
    if sort not in {"relevance", "newest"}:
        raise ValueError("sort musi być: relevance albo newest")
    sort_by = "submittedDate" if sort == "newest" else "relevance"
    params = {
        "search_query": build_search_query(query),
        "start": 0,
        "max_results": min(limit, 50),
        "sortBy": sort_by,
        "sortOrder": "descending",
    }
    return parse_feed(fetch_text(ARXIV_API_URL, params=params))[:limit]


def fetch_by_id(arxiv_id: str) -> Paper | None:
    aid = normalize_arxiv_id(arxiv_id)
    if not looks_like_arxiv_id(aid):
        raise ValueError(f"To nie wygląda na arXiv ID: {arxiv_id!r}")
    xml_text = fetch_text(
        ARXIV_API_URL, params={"id_list": aid, "max_results": 1}
    )
    papers = parse_feed(xml_text)
    return papers[0] if papers else None
