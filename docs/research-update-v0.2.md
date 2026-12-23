# Research update v0.2 — SPCMN

Otrzymano od doktoranta: 2026-12-23. Rozszerzenie [research-context-v2.md](research-context-v2.md). Nie jest to nowy, kompletny formalizm; status: ustalenia robocze.

## Nowe decyzje

- A12. Wiele informacji współistnieje w jednej konfiguracji jako nakładające się konfiguracje lokalne; nie tylko alternatywne globalne atraktory.
- A13. Semantyka relacyjna: znaczenie elementu wynika ze stanu i relacji z sąsiadami; pojedynczy element nie musi mieć samodzielnej interpretacji.
- A14. Pamięć dwupoziomowa: węzły i relacje mają własne stany. Relacje mogą przechowywać informacje i zmieniać się pod wpływem stanów połączonych elementów. Typ stanu relacji otwarty.
- A15. Utrzymywanie niepewności i konkurencyjnych hipotez (uszkodzenie, zmiana środowiska, nieaktualna relacja, błąd obserwacji, nowy kontekst); reprezentacja niepewności otwarta.

## Semantyka pamięci

X — treść; M = (G, S, L) — pełny stan pamięci; G = (V,E); S — stany węzłów; L — stany relacji; q — wskazówka/zapytanie; W(M,X) — zapis; R(M,q) — odczyt; D(M) — uszkodzenie; F(M) — dynamika reorganizacji bez nowych obserwacji.

Poprawny odczyt: R(M,q_α) = X_α. Współistnienie: różne treści odczytywalne z tego samego stanu za pomocą różnych q; dozwolone V_α ∩ V_β ≠ ∅. Definicja lokalnej konfiguracji treści oraz lokalność odczytu: nierozstrzygnięte.

## Lokalność

- s_i(t+1) = f_θ(s_i(t), {(s_j(t), r_ij(t)) : j ∈ N_i(t)}, o_i(t))
- r_ij(t+1) = g_ψ(r_ij(t), s_i(t), s_j(t))

f, g niezdefiniowane. Otwarte: tworzenie/usuwanie krawędzi, przestrzenie stanów, uczenie θ/ψ, harmonogram, zatrzymywanie propagacji, zakres lokalności zapisu i odczytu.

## Regeneracja semantyczna

R(F^τ(D(M)), q) = X. Wymagana treść, nie identyczna konfiguracja: F^τ(D(M)) ≠ M jest dozwolone. Do określenia: klasa uszkodzeń, budżet, metryka błędu, prawdopodobieństwo odzyskania.

## W7–W11

- W7. Sprzeczne wymagania dwóch konfiguracji dla tego samego elementu o jednym stanie skalarnym wykluczają ich równoczesne bezpośrednie reprezentowanie (bez dodatkowego kodowania/kontekstu).
- W8. Dla r_ij = s_i XOR s_j globalne odwrócenie stanów nie zmienia relacji; same XOR nie odróżniają konfiguracji od odwrócenia.
- W9. r_AB XOR r_BC XOR r_CA = 0, więc r_CA = r_AB XOR r_BC; przykład rekonstrukcji relacji; uogólnić na cykle.
- W10. Jeżeli P(o|H1)=P(o|H2)>0, iloraz posterior = iloraz prior. Przy równych priorach, dwóch wyczerpujących hipotezach i symetrycznym koszcie maks. 50% trafności.
- W11. Deterministyczna kopia: H(B|A)=0, H(A,B)=H(A); powielanie daje odporność, ale nie niezależny dowód. System nie powinien liczyć skopiowanych komunikatów jako niezależnych obserwacji.

## Korekty

- H(X|Y,M)=0 dla dyskretnego X daje dokładny dekoder p.n., ale nie lokalność, efektywność ani realizowalność przez SPCMN.
- Jeżeli A zależy od S, układ może być autonomicznym układem nieliniowym; zależność topologii od stanu nie oznacza sama w sobie nieautonomiczności.
- Widmo jednej macierzy nie wystarcza dla adaptacyjnego układu nieliniowego.
- Samopodtrzymywanie nie dowodzi przechowywania wiedzy; potrzebna semantyka odczytu.
- Zapis macierzowy nie dowodzi lokalności.
- Stan relacji może być funkcjonalnie równoważny adaptacyjnej wadze neuronowej; trzeba wykazać realną różnicę.

## Nowe trade-offy i hipotezy

T9 semantic invariance–identifiability; T10 node–relational capacity; T11 regeneration–adaptation; T12 decision delay–reliability; T13 redundancy–evidence independence; T14 provenance–memory efficiency. To kandydaci, nie prawa.

H1: lokalne utrzymywanie konkurencyjnych hipotez może poprawić regenerację vs adaptację. H2: relacyjna reprezentacja może chronić semantykę przy zmianie stanów. H3: regeneracja może wymagać oddzielenia redundancji od niezależności dowodów. H4: możliwe może być ograniczenie wielokrotnego liczenia dowodów bez pełnej historii propagacji.

## Obszary do diagnozy literatury

Distributed associative memory; PGM; loopy belief propagation; information/data incest; distributed Bayesian inference; covariance intersection; evidence provenance; graph-based error correction; adaptive coevolutionary networks; local plasticity; Bayesian change-point detection; relational representation learning; gauge invariance; structural identifiability.

## Cel wobec v0.2

Znaleźć minimalny model matematyczny do badania jednocześnie: współistnienia nakładających się informacji, lokalnej dynamiki węzłów i relacji, regeneracji semantycznej, rozróżniania uszkodzenia od zmiany środowiska, unikania wielokrotnego liczenia dowodów. Najpierw krytyczna ocena istniejącej teorii, potem najmniejszy problem.
