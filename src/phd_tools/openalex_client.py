from __future__ import annotations

import os
import re
from typing import Any

from .models import Paper
from .net import fetch_json

OPENALEX_WORKS_URL = "https://api.openalex.org/works"
_DOI_RE = re.compile(r"^(?:https?://(?:dx\.)?doi\.org/)?10\.\d{4,9}/\S+$", re.IGNORECASE)


def _auth_params() -> dict[str, str]:
    params: dict[str, str] = {}
    api_key = os.environ.get("OPENALEX_API_KEY")
    if api_key:
        params["api_key"] = api_key
    mailto = os.environ.get("PHD_OPENALEX_MAILTO")
    if mailto:
        params["mailto"] = mailto
    return params


def looks_like_doi(value: str) -> bool:
    return bool(_DOI_RE.fullmatch(value.strip()))


def looks_like_openalex_id(value: str) -> bool:
    value = value.strip()
    if value.startswith("https://openalex.org/"):
        value = value.rsplit("/", 1)[-1]
    return bool(re.fullmatch(r"W\d+", value))


def abstract_from_inverted_index(index: dict[str, list[int]] | None) -> str:
    if not index:
        return ""
    positioned: list[tuple[int, str]] = []
    for word, positions in index.items():
        for position in positions:
            positioned.append((position, word))
    positioned.sort(key=lambda item: item[0])
    return " ".join(word for _, word in positioned)


def _work_to_paper(work: dict[str, Any]) -> Paper:
    openalex_url = str(work.get("id") or "")
    source_id = openalex_url.rsplit("/", 1)[-1] if openalex_url else ""
    title = str(work.get("display_name") or work.get("title") or "").strip()

    authors: list[str] = []
    for authorship in work.get("authorships") or []:
        author = authorship.get("author") or {}
        name = author.get("display_name") or authorship.get("raw_author_name")
        if name:
            authors.append(str(name))

    publication_year = work.get("publication_year")
    year = publication_year if isinstance(publication_year, int) else None

    doi_url = work.get("doi")
    doi = None
    if doi_url:
        doi = str(doi_url).replace("https://doi.org/", "", 1).replace(
            "http://doi.org/", "", 1
        )

    primary_location = work.get("primary_location") or {}
    source = primary_location.get("source") or {}
    venue = source.get("display_name") or None
    url = (
        primary_location.get("landing_page_url")
        or work.get("doi")
        or openalex_url
        or ""
    )

    topics = work.get("topics") or []
    categories = [
        str(topic.get("display_name"))
        for topic in topics[:5]
        if isinstance(topic, dict) and topic.get("display_name")
    ]

    cited_by = work.get("cited_by_count")
    citations = cited_by if isinstance(cited_by, int) else None

    return Paper(
        source="openalex",
        source_id=source_id,
        title=title,
        authors=authors,
        year=year,
        abstract=abstract_from_inverted_index(work.get("abstract_inverted_index")),
        url=str(url),
        doi=doi,
        venue=str(venue) if venue else None,
        citations=citations,
        categories=categories,
    )


def parse_works(payload: Any) -> list[Paper]:
    if isinstance(payload, dict):
        if "results" in payload:
            works = payload.get("results") or []
        elif "id" in payload:
            works = [payload]
        else:
            works = []
    elif isinstance(payload, list):
        works = payload
    else:
        works = []
    return [_work_to_paper(work) for work in works if isinstance(work, dict)]


def search(query: str, limit: int = 8, sort: str = "relevance") -> list[Paper]:
    if limit < 1:
        raise ValueError("limit musi być ≥ 1")
    if not query.strip():
        raise ValueError("Puste zapytanie.")
    params: dict[str, Any] = {
        "search": query.strip(),
        "per-page": min(limit, 100),
    }
    if sort == "newest":
        params["sort"] = "publication_date:desc"
    elif sort != "relevance":
        raise ValueError("sort musi być: relevance albo newest")
    params.update(_auth_params())
    payload = fetch_json(OPENALEX_WORKS_URL, params=params)
    return parse_works(payload)[:limit]


def get_work(identifier: str) -> Paper:
    """Fetch a single OpenAlex work by OpenAlex ID or DOI."""
    ident = identifier.strip()
    if not ident:
        raise ValueError("Pusty identyfikator.")
    if ident.startswith("https://openalex.org/"):
        ident = ident.rsplit("/", 1)[-1]
    if looks_like_doi(ident):
        ident = "https://doi.org/" + ident.split("doi.org/")[-1]
    else:
        ident = ident.rsplit("/", 1)[-1]
    payload = fetch_json(OPENALEX_WORKS_URL + "/" + ident, params=_auth_params())
    papers = parse_works(payload)
    if not papers:
        raise ValueError(f"OpenAlex nie zwrócił rekordu dla {identifier!r}.")
    return papers[0]
