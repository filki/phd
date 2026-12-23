# One-pager — wersja 0 (2026-12-23)

## Tytuł roboczy

Template-directed self-repair for learned world models

## Problem

Uczone modele świata (RSSM/Dreamer; dyfuzyjne DIAMOND) kodują wiedzę o dynamice środowiska w parametrach. Po uszkodzeniu warstwy model traci funkcję; typowa naprawa wymaga danych, pełnego checkpointu albo ponownego treningu. Biologia daje inny wzorzec: prionowe białko PrP^Sc wymusza konwersję PrP^C w swoją konformację — mały szablon amplifikuje się lokalnie.

## Luka

Wg kwerendy (21–23.12.2026) nie ma publikacji ani benchmarku dla template-directed self-repair w world modelach. Bliskie prace: FluidWorld (self-repair po korupcji wejść), Prion-ViT, Weight Space Misfolding, neuromorficzne self-repair, symboliczne PDDL self-repair. Brakuje: definicji operacyjnej, protokołu uszkodzeń, baseline’ów i teorii ograniczeń.

## Pytanie

Czy w world modelu da się zaimplementować mechanizm, w którym mały zachowany seed przekształca naiwne moduły w funkcjonalnie równoważne po uszkodzeniu — bez nowych danych i pełnego checkpointu — i jak to skaluje się z rozmiarem i wagą uszkodzenia?

## Plan (3 etapy)

1. Definicje i testbed (rok 1): mały RSSM/DreamerV3-lite; protokoły: usunięcie warstwy/głowicy, ablacja neuronów, szum/kwantyzacja wag; metryki odzyskania (rollout, return); baseline’y: retrain, distillation z checkpointu, ensemble, redundancy, self-distillation.
2. Mechanizm (rok 2): reprezentacja szablonu (wagi/aktywacje/komunikaty), lokalna reguła konwersji; kryteria: mały seed, damage-triggered, amplifikacja, strain fidelity.
3. Granice i skala (rok 3): dolne ograniczenia informacyjne; stabilność długiego horyzontu; sprawdzenie na modelu tokenowym/dyfuzyjnym.

## Co nowe

1. Operacjonalizacja „prion-like” jako zestawu testów, a nie metafory.
2. Benchmark i baseline’y dla uszkodzonych world modeli.
3. Mechanizm i analiza granic odzyskiwalności wiedzy.

## Ryzyka

- Analogia może być uznana za gimmick → w publikacjach używać „template-directed self-repair”, prion jako framing.
- Naprawa okaże się zwykłą redundancją → porównanie kosztu parametrów i seeda; minimalny seed.
- Duże modele (DIAMOND) są kosztowne → start od RSSM, single GPU.

## Najbliższy krok

Ustalić z opiekunem ramę A/B/C i zaakceptować protokół minimalnego pilotażu (experiments/README.md).
