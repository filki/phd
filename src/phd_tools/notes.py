"""Markdown note creation for papers in literature/notes."""

from __future__ import annotations

import re
import unicodedata
from datetime import date
from pathlib import Path

from .models import Paper

_REPO_ROOT = Path(__file__).resolve().parents[2]
_POLISH = str.maketrans(
    {
        "ą": "a", "ć": "c", "ę": "e", "ł": "l", "ń": "n", "ó": "o",
        "ś": "s", "ź": "z", "ż": "z",
        "Ą": "A", "Ć": "C", "Ę": "E", "Ł": "L", "Ń": "N", "Ó": "O",
        "Ś": "S", "Ź": "Z", "Ż": "Z",
    }
)

_NOTE_BODY = """# {heading}

- Link: {url}
- Autorzy: {authors}
- Rok: {year}
- Venue: {venue}
- DOI: {doi}
- ID źródła: {source}:{source_id}
- Data przeczytania:
- Status: do przeczytania
- Powiązane pytanie badawcze:

## Abstract (z API — sprawdź w PDF)

{abstract}

## 1. Problem i pytanie

## 2. Metoda

## 3. Wyniki (liczby i warunki)

## 4. Ograniczenia i wątpliwości

## 5. Co z tego wynika dla mojego doktoratu

## 6. Cytaty i lokalizacje

- „…” (sekcja / strona)

## 7. Następne akcje

- [ ] Przeczytać
- [ ] Zrobić notatkę
"""


def repo_root() -> Path:
    return _REPO_ROOT


def slugify(text: str, max_length: int = 60) -> str:
    text = text.translate(_POLISH)
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    if len(slug) > max_length:
        slug = slug[:max_length].rstrip("-")
    return slug or "paper"


def first_author_slug(paper: Paper) -> str:
    if not paper.authors:
        return "anon"
    first = paper.authors[0].strip()
    if "," in first:
        first = first.split(",", 1)[0]
    else:
        parts = first.split()
        first = parts[-1] if parts else "anon"
    return slugify(first.split()[-1] if " " in first else first, max_length=24)


def note_filename(paper: Paper, on: date | None = None) -> str:
    on = on or date.today()
    title_slug = slugify(paper.title, max_length=60)
    return f"{on.isoformat()}-{first_author_slug(paper)}-{title_slug}.md"


def render_note(paper: Paper, on: date | None = None) -> str:
    on = on or date.today()
    heading = f"{paper.authors[0].split()[-1] if paper.authors else 'anon'} et al. ({paper.year or '????'}) — {paper.title}"
    return _NOTE_BODY.format(
        heading=heading,
        url=paper.url or "",
        authors=", ".join(paper.authors) or "(brak autorów)",
        year=paper.year or "????",
        venue=paper.venue or "",
        doi=paper.doi or "",
        source=paper.source,
        source_id=paper.source_id,
        abstract=paper.abstract or "(brak abstraktu w API)",
    )


def create_note(
    paper: Paper,
    notes_dir: Path | None = None,
    on: date | None = None,
    dry_run: bool = False,
) -> Path:
    notes_dir = Path(notes_dir) if notes_dir is not None else _REPO_ROOT / "literature" / "notes"
    target = notes_dir / note_filename(paper, on)
    if target.exists():
        raise FileExistsError(str(target))
    content = render_note(paper, on)
    if not dry_run:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
    return target
