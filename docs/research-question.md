# Pytanie badawcze

> **Uwaga (23.12.2026):** ten plik to wcześniejsza rama „world models jako główny obszar”. Aktualny kontekst ogólny: [research-context-v2.md](research-context-v2.md); ocena i P0: [formalization-review-2026-12-23.md](formalization-review-2026-12-23.md).

Wersja robocza 1 · 2026-12-23 · do ustalenia z opiekunem.

## Tytuł roboczy

Self-Perpetuating Conformational Memory Networks for Continual Learning

Wcześniejsza wersja tytułu: Template-directed self-repair in learned world models: a prion-inspired mechanism for recovering lost layers.

## Pytanie główne

Czy w uczonym modelu świata można zbudować mechanizm, w którym niewielki zachowany fragment wiedzy („seed” / „template”) przekształca naiwne moduły w funkcjonalnie równoważne po uszkodzeniu warstw — bez oryginalnych danych treningowych i bez pełnego checkpointu — i czy naprawiona wiedza utrzymuje się w długich rolloutach?

## Pytania pomocnicze

1. Definicja: co znaczy „prion-like” operacyjnie — jakie kryteria i pomiary?
2. Reprezentacja: gdzie mieszka template (wagi, aktywacje, komunikaty między modułami, hypernetwork)?
3. Granice: ile informacji musi przetrwać, jak mały seed wystarcza, kiedy naprawa jest niemożliwa?
4. Dowód: czy mechanizm bije tanie baseline’y (redundancja, replay, self-distillation) odpowiednim kosztem?
5. Ciągłość: czy naprawa nie psuje innych kompetencji (catastrophic forgetting)?
6. Skala: czy działa w RSSM (DreamerV3-lite) i w modelu tokenowym/dyfuzyjnym?

## Operacjonalizacja „prion-like” — propozycja

| Kryterium | Znaczenie w modelu | Pomiar |
|---|---|---|
| Mały seed | np. 1–5% parametrów lub jeden moduł wystarcza do naprawy (roboczo) | minimalny rozmiar seeda, który przywraca wynik |
| Template-directed conversion | naiwny moduł zostaje przekształcony na podstawie szablonu, bez nowych danych i bez pełnego backpropu | porównanie z retrainingiem i losowym seedem |
| Amplifikacja | przekształcony moduł sam potrafi przekształcać kolejne | liczba skonwertowanych modułów w czasie |
| Damage-triggered | zdrowe moduły nie zmieniają się; konwersję uruchamia uszkodzenie | stabilność przed uszkodzeniem i po nim |
| Strain fidelity | dwa różne szablony nie mieszają się; zachowana jest konkretna umiejętność | kolizje kompetencji, zapomnienie po naprawie |

To propozycja, nie ustalenie. Do decyzji: czy termin „prion-like” wchodzi do nazwy, czy tylko do abstraktu. W publikacji bezpieczniej: **template-directed self-repair**.

## Zakres i non-goals

- Brak pracy wet-lab.
- Nie twierdzimy, że prion disease da się wyleczyć, ani że model „ma chorobę prionową”.
- Nie budujemy od razu pełnego benchmarku ani modelu na skalę DIAMOND.
- Nie mylimy naprawy z redundancją: jeśli seed zawiera pełną kopię tego, co zginęło, to nie jest wkład.

## Co wiemy / czego nie wiemy

- FAKT: wg kwerendy z 21–23.12.2026 nie ma publikacji dokładnie o prion-like self-repair w world modelach. Źródła: literature/reading-list.md.
- FAKT: FluidWorld raportuje samo-naprawę po korupcji wejść (poziom proof-of-concept).
- HIPOTEZA: mały, aktywny szablon może zastąpić duży checkpoint przy naprawie po lokalnym uszkodzeniu.
- OTWARTE: czy da się to zrobić bez pełnego backpropu? Jaki jest dolny limit informacji w seedzie?

## Kryteria sukcesu minimalnego pilotażu (do ustalenia)

- [ ] Zdefiniowany protokół uszkodzeń (warstwa, neurony, głowica).
- [ ] Co najmniej 2 tanie baseline’y (np. self-distillation z checkpointu, redundancy).
- [ ] Metryka: odzyskanie wyniku / błędu rolloutu przy tym samym budżecie.
- [ ] Wynik powtarzalny na ≥3 seedach.
