# PhD — workspace badawczy

> **Krótki status:** [docs/STATUS.md](docs/STATUS.md) — co ustalone, co jest propozycją, co otwarte.

**Utworzono:** 2026-12-23 · **Status:** start · **Opiekun:** uzupełnij → [admin/supervisor.md](admin/supervisor.md)

Doktorat z informatyki / data science / AI. **Tytuł roboczy (23.12.2026):** **Self-Perpetuating Conformational Memory Networks for Continual Learning (SPCMN)**.

Główny problem: czy rozproszony system pamięci oparty na samopodtrzymujących się konfiguracjach stanów, adaptacyjnej topologii i lokalnych regułach może poprawić kompromis stabilność–plastyczność–pojemność–regeneracja–koszt? World models to potencjalne zastosowanie, nie obowiązkowy pierwszy etap. Pełny kontekst: [docs/research-context-v2.md](docs/research-context-v2.md).

> To jest workspace, nie publikacja. Wszystkie tezy oznaczaj: **FAKT** (ze źródłem),
> **HIPOTEZA**, **POMYSŁ**, **DECYZJA**. Nie wymyślaj wyników ani cytatów.

## Zacznij tutaj

1. [docs/00-START-HERE.md](docs/00-START-HERE.md) — stan, pierwsze kroki, otwarte pytania.
2. [docs/research-question.md](docs/research-question.md) — pytanie badawcze i definicja „prion-like”.
3. [literature/reading-list.md](literature/reading-list.md) — 5 pozycji na start.
4. [admin/supervisor.md](admin/supervisor.md) — **uzupełnij** dane opiekuna i ustalenia.
5. [literature/library/index.md](literature/library/index.md) — posegregowana biblioteka: 29 prac, 6 tematów, 17 ★.
6. [docs/research-context-v2.md](docs/research-context-v2.md) — pełny kontekst badań (A1–A11, W1–W6, T1–T8).
7. [docs/formalization-review-2026-12-23.md](docs/formalization-review-2026-12-23.md) — ocena formalizmu i propozycja P0.
8. [docs/research-update-v0.2.md](docs/research-update-v0.2.md) — ustalenia v0.2 (A12–A15, W7–W11, T9–T14, H1–H4).
9. [docs/literature-review-v0.2-2026-12-23.md](docs/literature-review-v0.2-2026-12-23.md) — wstępny przegląd literatury i propozycja P1.
10. [docs/research-update-a16.md](docs/research-update-a16.md) — A16: Model B vs C, P1′ i minimalna formalizacja B.
11. [docs/DS-000-synchronization.md](docs/DS-000-synchronization.md) — D1–D4, P2–P6 (2026-12-25).
12. [docs/DS-001.md](docs/DS-001.md) — DS-001: predictive correctness vs propagation fitness.
13. [docs/research-tasks.md](docs/research-tasks.md) — rejestr zadań DS-000, DS-001.
14. [docs/open-research-problems.md](docs/open-research-problems.md) — otwarte problemy P2–P6.
15. [docs/DS-002-v0.3-synchronization.md](docs/DS-002-v0.3-synchronization.md) — SPCMN v0.3: D5–D15 (2026-12-25).


## Narzędzia

- [docs/ai-research-toolkit.md](docs/ai-research-toolkit.md) — `phd-research`: arXiv/OpenAlex, notatki, PDF-y, biblioteka.
- Szybki start: `bash scripts/phd-research --help`.
- Skill projektowy: `.agents/skills/phd-research/SKILL.md`.

## Struktura

| Katalog | Do czego |
|---|---|
| docs/ | pytanie badawcze, analogia prionowa, decyzje, start |
| literature/ | lista lektur, notatki z prac (notes/_TEMPLATE.md), biblioteka (library/) |
| meetings/ | notatki ze spotkań (TEMPLATE.md) |
| journal/ | dziennik postępu |
| proposal/ | one-pager, później kolejne wersje |
| experiments/ | plan i kod pilotaży |
| admin/ | opiekun, wymagania programu, terminy |

## Konwencje

- Data w nazwie pliku: RRRR-MM-DD-temat.md.
- Każda notatka o literaturze: link/DOI + data przeczytania + co z tego wynika dla tematu.
- Decyzje (także „nie robimy X”) → [docs/decision-log.md](docs/decision-log.md) z datą i powodem.
- Zmiany w repo → wpis w [CHANGELOG.md](CHANGELOG.md).
- Nie wrzucamy PDF-ów, maili ani danych osobowych — linki i notatki.
- Commit lokalny OK. Push tylko po wyraźnym poleceniu.

## Bramka

Uruchom: bash scripts/gate.sh

Sprawdza składnię Pythona i testy, jeśli pojawi się kod w experiments/src/.
