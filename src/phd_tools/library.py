"""Local, file-backed bibliography for the PhD workspace."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .notes import repo_root


def default_path() -> Path:
    return repo_root() / "literature" / "library" / "references.json"


def load_library(path: Path | None = None) -> dict[str, Any]:
    source = Path(path) if path is not None else default_path()
    if not source.exists():
        raise ValueError(f"Brak biblioteki: {source}. Uruchom najpierw skrypt budujący bibliotekę.")
    try:
        data = json.loads(source.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"Biblioteka nie jest poprawnym JSON-em: {source}: {exc}") from exc
    if not isinstance(data, dict) or not isinstance(data.get("items"), list):
        raise ValueError(f"Biblioteka nie ma listy items: {source}")
    return data


def _text(value: Any) -> str:
    return " ".join(str(value or "").casefold().split())


def _haystack(item: dict[str, Any]) -> str:
    fields = [
        item.get("citekey", ""),
        item.get("title", ""),
        item.get("venue", ""),
        item.get("venue_short", ""),
        item.get("notes", ""),
        item.get("abstract", ""),
        item.get("doi") or "",
        item.get("arxiv_id") or "",
    ]
    for key in ("authors", "aliases", "tags"):
        fields.extend(str(value) for value in item.get(key, []))
    return _text(" ".join(str(value) for value in fields))


def filter_items(
    items: list[dict[str, Any]],
    theme: int | None = None,
    starred_only: bool = False,
) -> list[dict[str, Any]]:
    result: list[dict[str, Any]] = []
    for item in items:
        if theme is not None and theme not in item.get("themes", []):
            continue
        if starred_only and not item.get("starred", False):
            continue
        result.append(item)
    return result


def search_items(
    items: list[dict[str, Any]],
    query: str,
    theme: int | None = None,
    starred_only: bool = False,
) -> list[dict[str, Any]]:
    tokens = _text(query).split()
    if not tokens:
        raise ValueError("Puste zapytanie.")
    hits: list[tuple[int, int, str, dict[str, Any]]] = []
    for item in filter_items(items, theme=theme, starred_only=starred_only):
        haystack = _haystack(item)
        if not all(token in haystack for token in tokens):
            continue
        title_hits = sum(1 for token in tokens if token in _text(item.get("title", "")))
        hits.append(
            (
                -title_hits,
                -int(bool(item.get("starred", False))),
                str(item.get("citekey", "")),
                item,
            )
        )
    hits.sort(key=lambda entry: (entry[0], entry[1], entry[2]))
    return [entry[3] for entry in hits]


def find_by_citekey(items: list[dict[str, Any]], citekey: str) -> dict[str, Any] | None:
    wanted = citekey.strip().casefold()
    for item in items:
        if str(item.get("citekey", "")).casefold() == wanted:
            return item
    return None
