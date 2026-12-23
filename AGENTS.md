# AGENTS — PhD workspace

To workspace doktoratu (informatyka / data science / AI), nie projekt klienta.
Reguły nadrzędne: ai_factory/AGENTS.md.

## Cel

Wspierać doktoranta w porządkowaniu literatury, pytań badawczych, notatek i prototypów.
Decyzje o kierunku podejmuje doktorant z opiekunem — agent nie podejmuje ich za niego.

## Start

1. docs/00-START-HERE.md
2. admin/supervisor.md (ustalenia i braki)
3. docs/research-question.md

## Zasady

- Nie wymyślaj faktów, wyników, cytowań ani danych opiekuna. Nie uzupełniaj pól „na oko”.
- Rozdzielaj: FAKT (link + data odczytu), HIPOTEZA, POMYSŁ, DECYZJA.
- Tytuły prac i liczby sprawdzaj w źródle przed zapisaniem.
- Nie pisz w imieniu opiekuna. Zapisuj tylko to, co powiedział lub co jest udokumentowane.
- Nie wrzucaj maili, skanów, umów ani numerów albumu (dane osobowe).
- Zmiana pytania lub priorytetów → docs/decision-log.md. Każda zmiana → CHANGELOG.md.
- Nowe notatki z prac: literature/notes/RRRR-MM-DD-autor-slug.md (wzór: literature/notes/_TEMPLATE.md).
- Spotkania: meetings/RRRR-MM-DD-temat.md. Dziennik: journal/RRRR-MM-DD.md.
- Commit lokalny OK. Push tylko po wyraźnym poleceniu.
- Nie przenoś tu kodu klientów ani sekretów.

## Kod i bramka

- Kod eksperymentów: experiments/src/, testy: experiments/tests/.
- Bramka: bash scripts/gate.sh (składnia, testy; lint, gdy narzędzia są dostępne).
- Nowy kod = test. Wyniki surowe idą do katalogów ignorowanych przez git, a podsumowanie do experiments/results.md.

## Narzędzia badawcze

- CLI: scripts/phd-research; instrukcja: docs/ai-research-toolkit.md.
- Biblioteka: literature/library/references.json (29 prac; 6 tematów, 17 ★) + Zotero 11 Local API; `phd-research library list|search|show`. Pole starred to priorytet użytkownika.
- Kod: src/phd_tools/, testy: tests/. Bramka: bash scripts/gate.sh.
- Projektowy skill: .agents/skills/phd-research/SKILL.md — używaj do szukania literatury i notatek.
- Abstrakt z API to nie pełny tekst; nie cytuj bez sprawdzenia.

## Skille

- Skille z ai_factory/SKILLS.md ładuj tylko, gdy zadanie tego wymaga.
- Przed użyciem nowej biblioteki sprawdź dokumentację (Context7), jeśli dostępne.
