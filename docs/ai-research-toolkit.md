# AI research toolkit

Stan: 2026-12-23. Kod: src/phd_tools/, CLI: scripts/phd-research, testy: tests/.

## Co to jest

Lekki, bezależnościowy zestaw do codziennej pracy z literaturą:

- `search` — arXiv (domyślnie) i/lub OpenAlex,
- `show` — metadane + abstrakt,
- `note` — szkielet notatki w literature/notes/,
- `fetch` — PDF z arXiv do literature/pdfs/,
- `grep` — pełnotekstowe szukanie w pobranych PDF-ach (pdftotext),
- `library` — lokalna biblioteka 29 prac (JSON): list / search / show.

To nie jest agent LLM: nie streszcza i nie generuje hipotez — daje materiał i provenance.
Nie zastępuje PaperQA2 (opcjonalnie niżej).

## Wymagania

- Python 3.11+; wyłącznie biblioteka standardowa, zero zależności pip.
- Opcjonalnie `pdftotext` z poppler do `grep` (macOS: brew install poppler).
- Internet do arXiv/OpenAlex.
- Opcjonalnie: OPENALEX_API_KEY (bez klucza OpenAlex ma wspólny dzienny budżet) i
  PHD_OPENALEX_MAILTO (polite pool). Oba czytane z env — nigdy nie zapisuj ich w repo.

## Quickstart

```
# 1) szukanie
bash scripts/phd-research search "world model self-repair" --limit 8

# 2) dwa źródła: arXiv + OpenAlex (cytowania)
bash scripts/phd-research search "prion amyloid memory" --source both --sort newest --limit 5

# 3) surowa składnia arXiv, gdy trzeba precyzyjniej
bash scripts/phd-research search 'all:"world models" AND all:prion' --limit 5

# 4) metadane i abstrakt
bash scripts/phd-research show 2405.12399
bash scripts/phd-research show 10.1038/s41586-023-06792-0

# 5) notatka z metadanymi (nie nadpisze istniejącej)
bash scripts/phd-research note 2405.12399
bash scripts/phd-research note 2405.12399 --date 2026-12-23 --dry-run

# 6) PDF + szukanie w pobranych PDF-ach
bash scripts/phd-research fetch 2405.12399
bash scripts/phd-research grep "self-repair" --max 5

# 7) JSON do dalszego przetwarzania
bash scripts/phd-research search "world models" --json > /tmp/papers.json

# 8) lokalna biblioteka (29 prac; bez internetu)
bash scripts/phd-research library list --starred
bash scripts/phd-research library search "Hopfield memory"
bash scripts/phd-research library search "world model" --theme 3 --json
bash scripts/phd-research library show alonso2024diffusion
```

## Co dokładnie robi

- arXiv: zwykłe zapytanie jest zamieniane na `all:slow1 AND all:slow2`
  (krótkie stopwords są usuwane). Gdy podasz `all:`, `ti:`, `cat:`,
  cudzysłowy albo `AND`/`OR`, zapytanie leci surowo.
- OpenAlex: `search=`, `--sort newest` → `publication_date:desc`;
  cytowania w polu citations. Przy braku klucza może zabraknąć dziennego budżetu —
  wtedy `--source both` wypisze ostrzeżenie, ale nie traci wyników arXiv.
- Duplikaty po DOI albo tytule są usuwane.
- note: nazwa `YYYY-MM-DD-`<nazwisko>`-`<slug>`.md`,
  szablon zgodny z literature/notes/_TEMPLATE.md. Istniejący plik → błąd.
- fetch: sprawdza nagłówek %PDF i zapisuje literature/pdfs/<id>.pdf (katalog jest w .gitignore).
- grep: wyciąga tekst przez `pdftotext -layout` i zwraca numer strony oraz snippet.
  To wyszukiwanie po słowach, bez embeddingów.

## Granice

- Szukamy po tytułach/abstraktach — nie jest to kompletny przegląd systematyczny.
- Abstrakt ≠ pełny tekst. Liczby i wnioski sprawdzaj w PDF/arXiv.
- API są zewnętrzne i zmieniają się; data sprawdzenia: 23.12.2026.
- Nie wysyłaj zapytań z danymi wrażliwymi: trafiają do usług publicznych.

## Opcjonalnie: PaperQA2 (lokalny RAG)

PaperQA2 indeksuje lokalne PDF-y i odpowiada z cytowaniami; wymaga LLM i klucza providera.
Nie jest częścią pakietu i nie było tu uruchamiane (brak klucza). Dokumentacja:
https://github.com/Future-House/paper-qa

```
uv tool install paper-qa
export OPENAI_API_KEY=...
cd literature/pdfs
pqa ask "Jakie metody self-repair istnieją w world models?"
```

Pilnuj cytowań i liczb — PaperQA2 daje podgląd na fragmenty PDF, ale reviewerem nie jest.

## Workflow dla tego doktoratu

1. `search` → przeczytaj abstrakty, wybierz 2–5 prac.
2. `show` / `fetch` → sprawdź pełny tekst.
3. `note` → wypełnij literaturę w literature/notes/ (problem, metoda, wynik, limitacje).
4. `grep` po PDF-ach → upewnij się, że teza naprawdę jest w tekście.
5. Synteza i hipotezy: prompts/co-scientist-loop.md (generate → debate → evolve).
6. Każda liczba i cytowanie: źródło + data odczytu. Bez tego nie wpisujesz do notatki.

## Źródła

- [arXiv API User's Manual](https://info.arxiv.org/help/api/user-manual.html)
- [OpenAlex API docs](https://help.openalex.org/)
- [PaperQA2](https://github.com/Future-House/paper-qa)
- [PaperQA2 paper](https://arxiv.org/abs/2409.13740)

## Testy i zmiany

```
PYTHONPATH=src python3 -m unittest discover -s tests -p 'test_*.py'
bash scripts/gate.sh
```

Nowy kod = nowy test (patrz AGENTS.md).


## Lokalna biblioteka i Zotero (23.12.2026)

Pełny opis: [literature/library/README.md](../literature/library/README.md).

- 29 prac w 6 tematach, 17 ★; źródło prawdy: `literature/library/references.json`, eksport: `references.bib`, indeks: `index.md`, mapa Zotero: `zotero-map.json`.
- CLI: `phd-research library list|search|show` (offline).
- Zotero 11.0: główna kolekcja + 6 podkolekcji + ★ Starred (17); tagi `starred`, `theme:<slug>`; `citationKey` = citekey.
- Local API (Zotero musi być otwarte): `http://localhost:23119/api/users/0/…`; odczyt bez klucza. Zapis wymaga zgody w oknie Local API Authorization.
