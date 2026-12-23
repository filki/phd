# Analogia prionowa — notatka koncepcyjna

Status: szkic roboczy, 2026-12-23. Do sprawdzenia z opiekunem i biologiem.

## Biologia, którą bierzemy jako inspirację

- PrP^C → PrP^Sc: template-directed conversion; mała ilość formy „misfolded” może wymuszać konwersję kolejnych cząsteczek.
- seeding i amplifikacja przez fragmentację; specyficzność szczepu (strain); rozprzestrzenianie wzdłuż połączeń.
- Funkcjonalne prion-like proteins (CPEB3, Orb2) uczestniczą w utrzymaniu pamięci.
- Choroba prionowa (CJD, scrapie, BSE) to neurodegeneracja; **nie** jest mechanizmem naprawy.

## Mapowanie robocze

| Biologia | Analog w modelu |
|---|---|
| PrP^C — prawidłowa forma | „naiwny” moduł / nienatchnione parametry |
| PrP^Sc — samotemplatująca się forma | funkcjonalny szablon (konformacja wag) |
| seeding | mały zachowany fragment inicjuje konwersję |
| autokataliza | skonwertowane moduły robią to samo z kolejnymi |
| strain | wariant szablonu → wierność konkretnej umiejętności |
| rozprzestrzenianie | lokalna propagacja po grafie modułów |
| clearance | zapominanie / degradacja szablonu |
| choroba | patologiczna propagacja (backdoor, hallucination) |

## Czego analogia nie mówi

- Prion disease nie jest mechanizmem naprawy — konstruktywna inspiracja to template-directed conversion i pamięć funkcjonalnych prionów.
- W sieciach nie ma fizyki białek, proteostazy ani kosztu metabolicznego — analogia jest funkcjonalna, nie dosłowna.
- Samopropagujące się modyfikacje wag są ryzykowne (dual-use); patrz Weight Space Misfolding.

## Linki

- [Functional prion-like proteins in memory](https://cshperspectives.cshlp.org/content/8/4/a021774.full)
- [Connectome-based biophysical models of pathological protein spreading](https://pubmed.ncbi.nlm.nih.gov/39836660/)
- [Prion-ViT](https://arxiv.org/abs/2411.05836)
- [Weight Space Misfolding](https://arxiv.org/abs/2612.17230)
