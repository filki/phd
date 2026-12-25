# DS-000 — SPCMN research context synchronization

Data: 2026-12-25. Status: synchronization completed; dokumentacja zsynchronizowana z osobną sesją badawczą ChatGPT. Nie implementujemy SPCMN.

## Zakres

Dodajemy decyzje D1–D4 i rejestrujemy problemy P2–P6. Zachowujemy bez zmian istniejące założenia A1–A16, ograniczenia W1–W11, trade-offy T1–T14, hipotezy H1–H4 oraz porównanie Modelu B/C z A16.

## Accepted decisions D1–D4

- **D1 — Knowledge is represented by configurations of node states and relationships.** Rozwija i potwierdza A1 oraz A12–A14.
- **D2 — Informational relationships are discovered during learning rather than explicitly predefined.** Potwierdza A8.
- **D3 — Local interactions modify not only informational states but also the rules governing subsequent interactions.** Zmodyfikowany element może nabyć zdolność propagowania danej konfiguracji dalej.
- **D4 — Emergent rule formation.** Interakcje mogą wytwarzać efektywne reguły przetwarzania, których żaden z elementów wcześniej nie posiadał. Rozróżnienie na emergence parametryczną i strukturalną pozostaje nierozstrzygnięte.

## Candidate mathematical formalization — NIEPRZYJĘTE (candidate only)

Każdy węzeł może mieć stan informacyjny s_i(t) i lokalne parametry reguły θ_i(t). Interakcja lokalna może zmieniać oba:

    (s_i', θ_i') = Φ(s_i, θ_i, s_j, θ_j)

To kandydat do formalizacji, nie zaakceptowana definicja matematyczna. Nie ustala m.in. dziedzin stanów, kolejności aktualizacji, traktowania obu końców interakcji ani tego, jak θ_i ma się do globalnego θ z wcześniejszych zapisów.

## Open research problems — zarejestrowane

- **P2 — Ambiguous reconstruction and competing hypotheses.** Connected to A15.
- **P3 — Emergence versus replication or adaptation.** Emergence has been selected as the research direction; the operational distinction remains open.
- **P4 — Parametric versus structural emergence.** Unresolved.
- **P5 — Conflict between predictive correctness and propagation fitness.** Compare three candidate propagation mechanisms:
  1. Autonomous propagation.
  2. Propagation conditional on local validation.
  3. Autonomous propagation with selective reinforcement and decay.
  No mechanism has been selected. Analiza: [DS-001.md](DS-001.md).
- **P6 — Predictive correctness versus local consensus.** Powielanie tego samego dowodu nie jest niezależnym potwierdzeniem. Connected to W11 and T13–T14.
- P1 (wcześniejszy, roboczy problem lokalnej konfiguracji treści i budżetu zapytania) pozostaje otwarty; nie nadajemy mu nowego numeru.

## Consistency review — overlaps, contradictions, unresolved definitions

| Element | Relation to existing record | Status |
|---|---|---|
| D1 | rozwija A1; częściowo pokrywa się z A12–A14 (konfiguracja węzłów + relacji) | accepted, no conflict found |
| D2 | potwierdza A8 (zależności odkrywane przez obserwacje) | accepted, no conflict found |
| D3 | zgodne z lokalnością A6; wymaga lokalnych θ_i, czego literalnie nie ma w globalnym θ w P1′/A16 | requires explicit reconciliation — open |
| D4 | brak wcześniejszej definicji „emergencji”; A13–A14 mówią o stanach relacji, nie o powstawaniu nowych efektywnych reguł | accepted direction; definition open (P4) |
| P2 | uszczegółowienie A15 | open |
| P3 | wybrano kierunek „emergence”; brak kryterium odróżnienia od replikacji/adaptacji | open |
| P4 | parametr vs struktura — nie rozstrzygnięto | unresolved |
| P5 | konflikt celu predykcyjnego i propagacyjnego; nie wybrano mechanizmu | open; DS-001 |
| P6 | pokrywa się z W11, T13, T14 i pośrednio z H3–H4 | open; DS-001 clarifies only definitions/examples |

Nie znaleziono jawnej sprzeczności logicznej z A1–A16. Są dwa miejsca wymagające jawnej decyzji: relacja lokalnych θ_i do globalnego θ / równania f_θ,g_ψ (D3) oraz definicja „emergencji” tak, by nie była jedynie zmianą parametryczną (D4).

## What was not done

- Nie zmieniono żadnego z wcześniejszych A1–A16, W1–W11, T1–T14, H1–H4.
- Nie wybrano mechanizmu dla P5.
- Nie przyjęto kandydackiego Φ jako definicji.
- Nie dopisano D1–D4 do Zotero ani do głównego references.json (biblioteka główna ma pozostać nietknięta). Nowe referencje DS-001 są w osobnym suplemencie.
- Nie implementowano kodu.
