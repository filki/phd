from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

from . import arxiv_client, library, notes, openalex_client, pdf
from .models import Paper
from .net import NetworkError


def _byline(paper: Paper) -> str:
    if not paper.authors:
        return "(brak autorów)"
    shown = ", ".join(paper.authors[:4])
    if len(paper.authors) > 4:
        shown += ", et al."
    return shown


def _shorten(text: str, width: int = 280) -> str:
    text = " ".join(text.split())
    if len(text) <= width:
        return text
    return text[: width - 1].rstrip() + "…"


def _print_search_results(papers: list[Paper]) -> None:
    if not papers:
        print("Brak wyników.")
        return
    for index, paper in enumerate(papers, start=1):
        year = str(paper.year) if paper.year else "????"
        print(f"{index}. [{year}] {paper.title}")
        details = [f"   {_byline(paper)} | {paper.source}:{paper.source_id}"]
        if paper.citations is not None:
            details.append(f"cytowania: {paper.citations}")
        if paper.venue:
            details.append(_shorten(paper.venue, 100))
        print(" | ".join(details))
        print(f"   {paper.url}")
        if paper.abstract:
            print(f"   {_shorten(paper.abstract, 300)}")
        print()


def _print_full(paper: Paper) -> None:
    print(f"# {paper.title}")
    print(f"Autorzy: {', '.join(paper.authors) or '(brak autorów)'}")
    print(f"Rok: {paper.year or '????'}")
    print(f"Venue: {paper.venue or '—'}")
    print(f"DOI: {paper.doi or '—'}")
    print(f"URL: {paper.url}")
    print(f"ID: {paper.source}:{paper.source_id}")
    print(f"Cytowania: {paper.citations if paper.citations is not None else '—'}")
    print(f"Kategorie: {', '.join(paper.categories) or '—'}")
    print()
    print(paper.abstract or "(brak abstraktu)")


def _dedupe(papers: list[Paper]) -> list[Paper]:
    seen: set[str] = set()
    unique: list[Paper] = []
    for paper in papers:
        if paper.doi:
            key = "doi:" + paper.doi.casefold()
        else:
            key = "title:" + re.sub(r"[^a-z0-9]+", " ", paper.title.casefold()).strip()
        if key not in seen:
            seen.add(key)
            unique.append(paper)
    return unique


def _is_openalex_identifier(value: str) -> bool:
    return openalex_client.looks_like_doi(value) or openalex_client.looks_like_openalex_id(value)


def _resolve_identifier(value: str, source: str = "auto") -> Paper:
    if source == "arxiv" or (
        source == "auto" and arxiv_client.looks_like_arxiv_id(value)
    ):
        paper = arxiv_client.fetch_by_id(value)
        if paper is not None:
            return paper
        raise ValueError(f"Nie znaleziono pracy arXiv: {value!r}")
    if source == "openalex" or (
        source == "auto" and _is_openalex_identifier(value)
    ):
        return openalex_client.get_work(value)
    raise ValueError(
        "Nie rozpoznałem identyfikatora. Podaj arXiv ID, DOI, OpenAlex ID "
        "albo użyj --source."
    )


def cmd_search(args: argparse.Namespace) -> int:
    query = " ".join(args.query)
    papers: list[Paper] = []
    errors: list[str] = []

    if args.source in {"arxiv", "both"}:
        try:
            papers.extend(arxiv_client.search(query, limit=args.limit, sort=args.sort))
        except (NetworkError, ValueError) as exc:
            errors.append(f"arXiv: {exc}")
    if args.source in {"openalex", "both"}:
        try:
            papers.extend(openalex_client.search(query, limit=args.limit, sort=args.sort))
        except (NetworkError, ValueError) as exc:
            errors.append(f"OpenAlex: {exc}")

    papers = _dedupe(papers)[: args.limit]
    if errors and not papers:
        raise NetworkError("; ".join(errors))
    for error in errors:
        print(f"[uwaga] {error}", file=sys.stderr)
    if args.json:
        print(json.dumps([paper.to_dict() for paper in papers], ensure_ascii=False, indent=2))
    else:
        _print_search_results(papers)
    return 0


def cmd_show(args: argparse.Namespace) -> int:
    paper = _resolve_identifier(args.identifier, args.source)
    if args.json:
        print(json.dumps(paper.to_dict(), ensure_ascii=False, indent=2))
    else:
        _print_full(paper)
    return 0


def cmd_note(args: argparse.Namespace) -> int:
    paper = _resolve_identifier(args.identifier, args.source)
    on = date.fromisoformat(args.date) if args.date else date.today()
    try:
        target = notes.create_note(paper, on=on, dry_run=args.dry_run)
    except FileExistsError as exc:
        print(f"Notatka już istnieje: {exc}", file=sys.stderr)
        return 2
    if args.dry_run:
        print(notes.render_note(paper, on))
        print(f"[dry-run] nie zapisano: {target}")
    else:
        print(target)
    return 0


def cmd_fetch(args: argparse.Namespace) -> int:
    dest_dir = Path(args.dir).expanduser() if args.dir else notes.repo_root() / "literature" / "pdfs"
    path = pdf.download_arxiv_pdf(args.arxiv_id, dest_dir, overwrite=args.overwrite)
    print(path)
    return 0


def cmd_grep(args: argparse.Namespace) -> int:
    directory = Path(args.dir).expanduser() if args.dir else notes.repo_root() / "literature" / "pdfs"
    query = " ".join(args.query)
    hits = pdf.search_pdfs(directory, query, max_hits=args.max)
    if not hits:
        print("Brak trafień.")
        return 0
    for hit in hits:
        name = Path(hit.path).name
        print(f"{name} · strona {hit.page} · score {hit.score}")
        print(f"   {hit.snippet}")
    return 0



def _library_theme_labels(data: dict, ids: list[int]) -> str:
    by_id = {theme.get("id"): theme.get("title", "") for theme in data.get("themes", [])}
    return ", ".join(by_id.get(theme_id, str(theme_id)) for theme_id in ids)


def _print_library_compact(item: dict) -> None:
    star = "★ " if item.get("starred") else "  "
    authors = item.get("authors") or []
    first = authors[0] if authors else "(brak autora)"
    if len(authors) > 1:
        first += " et al."
    print(f"{star}[{item.get('year', '????')}] {item.get('title', '')} — {first}")
    print(
        f"   {item.get('citekey')} | {item.get('venue_short') or item.get('venue', '')}"
        f" | DOI: {item.get('doi') or '—'} | arXiv: {item.get('arxiv_id') or '—'}"
    )


def cmd_library_list(args: argparse.Namespace) -> int:
    data = library.load_library()
    items = library.filter_items(data["items"], theme=args.theme, starred_only=args.starred)
    if args.json:
        print(json.dumps(items, ensure_ascii=False, indent=2))
        return 0
    print(
        f"Biblioteka: {len(items)} pozycji"
        f" · {sum(bool(item.get('starred')) for item in items)} ★"
    )
    if args.theme is not None:
        for item in items:
            _print_library_compact(item)
        return 0
    for theme in data.get("themes", []):
        group = [item for item in items if theme.get("id") in item.get("themes", [])]
        if not group:
            continue
        print(f"\n## {theme.get('id')}. {theme.get('title')}  ({len(group)})")
        for item in group:
            _print_library_compact(item)
    return 0


def cmd_library_search(args: argparse.Namespace) -> int:
    data = library.load_library()
    query = " ".join(args.query)
    items = library.search_items(
        data["items"], query, theme=args.theme, starred_only=args.starred
    )[: args.limit]
    if args.json:
        print(json.dumps(items, ensure_ascii=False, indent=2))
        return 0
    print(f"Wyniki: {len(items)}")
    for item in items:
        _print_library_compact(item)
    return 0


def cmd_library_show(args: argparse.Namespace) -> int:
    data = library.load_library()
    item = library.find_by_citekey(data["items"], args.citekey)
    if item is None:
        raise ValueError(f"Nie ma citekey {args.citekey!r} w bibliotece.")
    if args.json:
        print(json.dumps(item, ensure_ascii=False, indent=2))
        return 0
    print(f"# {item.get('title', '')}")
    print(f"Autorzy: {', '.join(item.get('authors') or []) or '—'}")
    print(f"Rok: {item.get('year', '')} (published_year: {item.get('published_year', '')})")
    print(f"Venue: {item.get('venue', '')}")
    print(f"DOI: {item.get('doi') or '—'}")
    print(f"arXiv: {item.get('arxiv_id') or '—'}")
    print(f"URL: {item.get('url') or '—'}")
    print(f"Citekey: {item.get('citekey', '')}")
    print(f"Tematy: {_library_theme_labels(data, item.get('themes', []))}")
    print(f"Starred: {'tak' if item.get('starred') else 'nie'}")
    if item.get("notes"):
        print(f"Notes: {item['notes']}")
    print()
    print(item.get("abstract") or "(brak abstraktu)")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="phd-research",
        description="Lekki research toolkit: arXiv/OpenAlex, notatki, PDF-y, biblioteka.",
    )
    subparsers = parser.add_subparsers(dest="command")

    search = subparsers.add_parser("search", help="Szukaj prac (arXiv, OpenAlex)")
    search.add_argument("query", nargs="+")
    search.add_argument("--source", choices=["arxiv", "openalex", "both"], default="arxiv")
    search.add_argument("--limit", type=int, default=8)
    search.add_argument("--sort", choices=["relevance", "newest"], default="relevance")
    search.add_argument("--json", action="store_true")
    search.set_defaults(func=cmd_search)

    show = subparsers.add_parser("show", help="Pokaż metadane pracy i abstrakt")
    show.add_argument("identifier")
    show.add_argument("--source", choices=["auto", "arxiv", "openalex"], default="auto")
    show.add_argument("--json", action="store_true")
    show.set_defaults(func=cmd_show)

    note = subparsers.add_parser("note", help="Utwórz szkielet notatki z metadanych")
    note.add_argument("identifier")
    note.add_argument("--source", choices=["auto", "arxiv", "openalex"], default="auto")
    note.add_argument("--date", default=None, help="Data notatki, format YYYY-MM-DD")
    note.add_argument("--dry-run", action="store_true")
    note.set_defaults(func=cmd_note)

    fetch = subparsers.add_parser("fetch", help="Pobierz PDF z arXiv do literature/pdfs")
    fetch.add_argument("arxiv_id")
    fetch.add_argument("--overwrite", action="store_true")
    fetch.add_argument("--dir", default=None)
    fetch.set_defaults(func=cmd_fetch)

    grep = subparsers.add_parser("grep", help="Szukaj frazy w pobranych PDF-ach (pdftotext)")
    grep.add_argument("query", nargs="+")
    grep.add_argument("--dir", default=None)
    grep.add_argument("--max", type=int, default=10)
    grep.set_defaults(func=cmd_grep)

    library_parser = subparsers.add_parser(
        "library", help="Lokalna biblioteka: literature/library/references.json"
    )
    library_sub = library_parser.add_subparsers(dest="library_command")

    library_list = library_sub.add_parser("list", help="Listuj bibliotekę według tematów")
    library_list.add_argument("--theme", type=int, default=None)
    library_list.add_argument("--starred", action="store_true")
    library_list.add_argument("--json", action="store_true")
    library_list.set_defaults(func=cmd_library_list)

    library_search = library_sub.add_parser("search", help="Szukaj w lokalnej bibliotece")
    library_search.add_argument("query", nargs="+")
    library_search.add_argument("--theme", type=int, default=None)
    library_search.add_argument("--starred", action="store_true")
    library_search.add_argument("--limit", type=int, default=10)
    library_search.add_argument("--json", action="store_true")
    library_search.set_defaults(func=cmd_library_search)

    library_show = library_sub.add_parser("show", help="Pokaż wpis po citekey")
    library_show.add_argument("citekey")
    library_show.add_argument("--json", action="store_true")
    library_show.set_defaults(func=cmd_library_show)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if not hasattr(args, "func"):
        parser.print_help()
        return 0
    try:
        return int(args.func(args) or 0)
    except (ValueError, NetworkError, pdf.PdfError) as exc:
        print(f"phd-research: {exc}", file=sys.stderr)
        return 1
