# Open research problems

Stan: 2026-12-25 (DS-000). Problemy nie są uporządkowane według ważności ani nie są uznane za nowe luki naukowe. Nie wolno ich „rozwiązywać” przez zmianę nazwy.

## P1 — lokalna konfiguracja treści i budżet zapytania

Wcześniejszy problem roboczy: zdefiniować, co jest lokalną konfiguracją treści, jak wygląda wsparcie, budżet i odczyt (patrz [research-update-a16.md](research-update-a16.md)). Stan: otwarte; powiązane z D1 i P5.

## P2 — Ambiguous reconstruction and competing hypotheses

Powiązane z A15. System ma dopuszczać współistnienie konkurencyjnych hipotez (uszkodzenie, zmiana środowiska, nieaktualna relacja, błąd obserwacji, nowy kontekst). Brak formalnej reprezentacji hipotez i reguły ich porównywania. Stan: otwarte.

## P3 — Emergence versus replication or adaptation

Kierunek „emergence” został wybrany. Brak kryterium, które odróżnia emergentną regułę od replikacji istniejącej reguły lub lokalnej adaptacji. Stan: otwarte.

## P4 — Parametric versus structural emergence

Czy interakcja tylko zmienia parametry istniejącej funkcji, czy tworzy nową strukturę/funkcję efektywną? D1–D4 nie rozstrzygają. Stan: unresolved.

## P5 — Conflict between predictive correctness and propagation fitness

Porównanie trzech mechanizmów (autonomous propagation; propagation conditional on local validation; autonomous propagation with selective reinforcement and decay). Stan: teoretyczna analiza w [DS-001.md](DS-001.md), żaden mechanizm nie wybrany.

## P6 — Predictive correctness versus local consensus

Lokalna zgoda nie jest niezależnym potwierdzeniem ani miarą trafności predykcyjnej. Powiązane z W11, T13–T14. Stan: otwarte; DS-001 dostarcza definicyjne rozróżnienia i kontrprzykłady.

## Cross-reference

D1–D4 i ich spójność: [DS-000-synchronization.md](DS-000-synchronization.md). Rejestr zadań: [research-tasks.md](research-tasks.md).


## Nowe pytania otwarte po SPCMN v0.3 (DS-002)

Bez nowych numerów P (nie nadano ich w DS-002; P2–P6 zachowują dotychczasowe znaczenie):

- formalne znaczenie L2 emergence przez composition funkcji (D5); nie zdefiniowano jeszcze L1/L2;
- minimalna heterogeneity startowa: preferencja, nie formalny wybór;
- uniform vs adaptive message content;
- definicje consolidation (D6, D15), conformational selectivity (D7), structural compatibility (D8/D11), idempotence (D10), restoration (D12), semantic stability (D13);
- jak independent observations (D14) są definiowane i weryfikowane;
- jak D11 (brak osobnego message-history register) ma się do P6/H4 (provenance, brak double countingu).
- mechanizm propagacji z DS-001 pozostaje nie wybrany; D5–D15 nie zmieniają DS-001.
