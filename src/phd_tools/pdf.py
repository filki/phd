"""Download arXiv PDFs and do a tiny full-text keyword search using pdftotext."""

from __future__ import annotations

import re
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path

from .arxiv_client import looks_like_arxiv_id, normalize_arxiv_id
from .net import fetch_bytes

_MAX_PDF_BYTES = 100 * 1024 * 1024
_STOPWORDS = {
    "a", "an", "the", "and", "or", "of", "in", "on", "for", "to", "with", "about",
    "i", "w", "z", "na", "do", "dla", "lub", "czy",
}


class PdfError(RuntimeError):
    pass


@dataclass(frozen=True, slots=True)
class PdfHit:
    path: str
    page: int
    score: int
    snippet: str


def download_arxiv_pdf(arxiv_id: str, dest_dir: Path, overwrite: bool = False) -> Path:
    aid = normalize_arxiv_id(arxiv_id)
    if not looks_like_arxiv_id(aid):
        raise ValueError(f"To nie wygląda na arXiv ID: {arxiv_id!r}")
    dest_dir = Path(dest_dir)
    dest_dir.mkdir(parents=True, exist_ok=True)
    safe_name = aid.replace("/", "_") + ".pdf"
    dest = dest_dir / safe_name
    if dest.exists() and not overwrite:
        return dest
    data = fetch_bytes(
        f"https://arxiv.org/pdf/{aid}",
        headers={"Accept": "application/pdf"},
        timeout=60,
        max_bytes=_MAX_PDF_BYTES,
    )
    if not data.startswith(b"%PDF"):
        raise PdfError(f"Odpowiedź dla {aid} nie jest PDF-em (brak nagłówka %PDF).")
    tmp = dest.with_suffix(".pdf.part")
    tmp.write_bytes(data)
    tmp.replace(dest)
    return dest


def _require_pdftotext() -> str:
    executable = shutil.which("pdftotext")
    if not executable:
        raise PdfError(
            "Brak pdftotext. Zainstaluj poppler-utils (macOS: brew install poppler)."
        )
    return executable


def extract_text(pdf_path: Path) -> str:
    executable = _require_pdftotext()
    result = subprocess.run(
        [executable, "-layout", str(pdf_path), "-"],
        capture_output=True,
        timeout=180,
        check=False,
    )
    if result.returncode != 0:
        message = result.stderr.decode("utf-8", "replace").strip()[:300]
        raise PdfError(f"pdftotext nie umiał odczytać {pdf_path}: {message}")
    return result.stdout.decode("utf-8", "replace")


def _query_terms(query: str) -> list[str]:
    terms = [term.casefold() for term in re.findall(r"\w+", query)]
    filtered = [term for term in terms if len(term) > 1 and term not in _STOPWORDS]
    return filtered or terms


def _snippet(page_text: str, terms: list[str], snippet_chars: int) -> str:
    folded = page_text.casefold()
    positions = [folded.find(term) for term in terms if folded.find(term) >= 0]
    if not positions:
        return ""
    start = max(0, min(positions) - snippet_chars // 3)
    chunk = page_text[start:start + snippet_chars]
    return " ".join(chunk.split())


def search_text(
    text: str, query: str, snippet_chars: int = 240
) -> list[tuple[int, int, str]]:
    """Return (page number, score, snippet) for pages containing all query terms."""
    terms = _query_terms(query)
    if not terms:
        return []
    hits: list[tuple[int, int, str]] = []
    for page_number, page_text in enumerate(text.split("\f"), start=1):
        folded = page_text.casefold()
        counts = [folded.count(term) for term in terms]
        if all(count > 0 for count in counts):
            hits.append(
                (page_number, sum(counts), _snippet(page_text, terms, snippet_chars))
            )
    hits.sort(key=lambda hit: (-hit[1], hit[0]))
    return hits


def search_pdfs(
    pdf_dir: Path,
    query: str,
    max_hits: int = 10,
    snippet_chars: int = 240,
) -> list[PdfHit]:
    pdf_dir = Path(pdf_dir)
    found: list[PdfHit] = []
    for pdf_path in sorted(pdf_dir.glob("*.pdf")):
        text = extract_text(pdf_path)
        for page, score, snippet in search_text(text, query, snippet_chars):
            found.append(
                PdfHit(
                    path=str(pdf_path),
                    page=page,
                    score=score,
                    snippet=snippet,
                )
            )
            if len(found) >= max_hits:
                break
        if len(found) >= max_hits:
            break
    found.sort(key=lambda hit: -hit.score)
    return found[:max_hits]
