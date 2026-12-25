# Biblioteka literatury — Self-Perpetuating Conformational Memory Networks for Continual Learning

Stan: 2026-12-23 · **29 pozycji** · **6 tematów** · **17 ★**

## Pliki

- [references.json](references.json) — kanoniczne dane: autorzy, rok, venue, DOI, arXiv, abstrakt, tematy, gwiazdka, tagi, cytowania, wolumen/strony.
- [references.bib](references.bib) — eksport BibTeX (LaTeX, import do Zotero).
- [index.md](index.md) — ludzki indeks tematyczny z linkami.
- [zotero-map.json](zotero-map.json) — mapowanie citekey ↔ Zotero item key i kolekcje.
- Ten README.

PDF-y trzymamy w literature/pdfs/ (poza gitem).

## Tematy

| # | Temat | Pozycji | ★ |
|---|---|---|---|
| 1 | Samoorganizacja, propagacja i regeneracja informacji | 5 | 3 |
| 2 | Pamięć asocjacyjna i reprezentacja stanów | 5 | 5 |
| 3 | World models | 6 | 2 |
| 4 | Biological computing i pamięć konformacyjna | 7 | 6 |
| 5 | Adaptacyjne sieci, niepewność i uczenie się | 4 | 1 |
| 6 | RSSM i DIAMOND — wcześniejszy kierunek badań | 2 | 0 |

## Zotero

Zainstalowane: **Zotero 11.0** (/Applications/Zotero.app), Local API włączone.
W bibliotece Zotero jest:

- główna kolekcja: **Self-Perpetuating Conformational Memory Networks for Continual Learning** (29 itemów),
- 6 podkolekcji = tematy 1–6,
- **★ Starred (17)**,
- tagi: `starred` oraz `theme:<slug>` (np. `theme:world-models`),
- pole natywne `citationKey` = citekey z references.json (np. `ramsauer2020hopfield`).

Local API (czytać można bez logowania, gdy Zotero jest otwarte):

```bash
curl -sS 'http://localhost:23119/api/users/0/collections?format=json'
curl -sS 'http://localhost:23119/api/users/0/items/top?format=json&limit=100'
curl -sS 'http://localhost:23119/api/users/0/items?q=world%20models&format=json'
```

Zapis do Zotero wymaga zgody z okna Local API Authorization (POST /api/local/authorize + nagłówek Zotero-Server-ID); nie zapisuj kluczy w repo.

## Lokalne zapytania (bez Zotero)

```bash
bash scripts/phd-research library list --starred
bash scripts/phd-research library search "Hopfield memory"
bash scripts/phd-research library search "world model" --theme 3 --json
bash scripts/phd-research library show alonso2024diffusion
```

## Uwagi o danych

- Pole `year` pochodzi z Twojej listy (pierwsza wersja / rok, którym się posługujesz).
  `published_year` to rok z OpenAlex; różnice opisz w `notes` (np. arXiv 2020 → ICLR 2021).
- Abstrakty przyszły z OpenAlex (i 3 z PubMed/Distill). Zawsze sprawdź tezę w pełnym tekście.
- `starred` to Twoja subiektywna ocena ważności, nie miara jakości.
- Stan: 2026-12-23; DOI-y/arXiv ID są z OpenAlex, więc sprawdź link przed cytowaniem.

## Jak dodawać nowe prace

1. Dopisz pełny rekord do `references.json` (najlepiej z DOI/arXiv).
2. Dodaj go do Zotero i do właściwej kolekcji + podtagów (theme:..., starred).
3. Odśwież `index.md` lub poproś o to agenta.

## DS-001 — suplement referencji (2026-12-25)

Nowe pozycje zidentyfikowane w [DS-001](../../docs/DS-001.md): [ds001-references.md](ds001-references.md), [ds001-references.json](ds001-references.json). Główna biblioteka 29 pozycji i Zotero są nietknięte; nowe pozycje są opisane oddzielnie, z flagami weryfikacji.
