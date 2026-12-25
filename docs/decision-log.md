# Decision log

Zasada: data · decyzja · powód · status. Nie usuwamy starych wpisów.

## 2026-12-23 — nowy workspace

- Decyzja: osobny katalog ai_factory/phd i osobne repo git.
- Powód: praca doktorska to osobny wątek, nie mieszamy go z projektami klientów.
- Status: obowiązuje.

## 2026-12-23 — kierunek (PROPOZYCJA)

- Decyzja: na start testujemy ramę A — template-directed self-repair w world modelach.
- Powód: najbliżej kompetencji ML; B i C są poboczne.
- Status: do potwierdzenia z opiekunem.
- Do ustalenia: czy w publikacjach używać terminu „prion-like”, czy tylko „template-directed”.


## 2026-12-23 — bibliografia: Zotero + biblioteka JSON

- Decyzja: Zotero 11.0 jako menedżer bibliografii, z włączonym Local API; kanoniczny snapshot w `literature/library/references.json` (+ `.bib`, `index.md`).
- Powód: lokalny, darmowy, import BibTeX, czytelne API dla agentów; JSON daje offline dostęp i wersjonowanie.
- Status: obowiązuje. Zapis do Zotero wymaga zgody w oknie Local API Authorization.


## 2026-12-23 — SPCMN jako temat główny

- Decyzja: główny temat to Self-Perpetuating Conformational Memory Networks for Continual Learning (SPCMN), a world models to potencjalne zastosowanie.
- Powód: kontekst badawczy v2 przekazany przez doktoranta (docs/research-context-v2.md).
- Status: obowiązuje dla ramy tematu; P0 i ocena formalizmu to propozycja asystenta do dyskusji.


## 2026-12-23 — SPCMN v0.2: A12–A15 i semantyka pamięci

- Decyzja: przyjęto kierunek v0.2 — współistniejące konfiguracje, relacyjna semantyka, stany relacji i utrzymanie niepewności.
- Status: ustalenia robocze doktoranta; ocena literatury i P1 to propozycja asystenta do dyskusji.


## 2026-12-23 — SPCMN A16: odczyt B vs C

- Decyzja: odczyt startuje lokalnie i może rozszerzać nośnik przez lokalną propagację (C); ściśle lokalny odczyt (B) jest baseline’em.
- Porównanie na parowanych przypadkach i kontrolowanych budżetach; H1: μ_C−μ_B>0.
- Status: obowiązuje jako kierunek porównania; P1′ i formalizacja B: docs/research-update-a16.md.


## 2026-12-25 — DS-000: D1–D4 accepted; P2–P6 registered

- Decyzje: D1 (wiedza = konfiguracje stanów węzłów i relacji; A1/A12–A14), D2 (relacje odkrywane w uczeniu; A8), D3 (lokalne interakcje zmieniają także reguły), D4 (emergent rule formation).
- P3: emergence wybrane jako kierunek; rozróżnienie od replikacji/adaptacji otwarte.
- P4: parametryczna vs strukturalna emergencja — unresolved. D3: relacja lokalnych θ_i do globalnego θ z P1′/A16 wymaga jawnej decyzji.
- Kandydackie Φ nie jest zaakceptowaną definicją. Nie wybrano mechanizmu dla P5.
- Status: przyjęte D1–D4; P2–P6 zarejestrowane w docs/open-research-problems.md.


## 2026-12-25 — DS-002: SPCMN v0.3 frozen

- Decyzje: przyjęto D5–D15 (individual automata; L2 emergence przez composition; consolidation; conformational selectivity; structural compatibility; unilateral interaction; idempotence; dynamic compatibility; semantic stability; independent observations; consolidation of knowledge configurations).
- Status: SPCMN v0.3 zamrożone jako stan pojęciowy. Wszystkie wcześniejsze równania pozostają kandydatami; mechanizm propagacji DS-001 nadal nie wybrany.
- Otwarte: L2 emergence, minimalna heterogeneity, uniform vs adaptive message content, D11 vs P6/H4, formal definitions.
