# Research context v2 — SPCMN

> **Stan kontekstu: SPCMN v0.3 (DS-002, 2026-12-25).** D5–D15 i przegląd spójności: [DS-002-v0.3-synchronization.md](DS-002-v0.3-synchronization.md). A1–A16, W1–W11, T1–T14, H1–H4 pozostają bez zmian; wszystkie wcześniejsze równania pozostają kandydatami.

Przekazany przez doktoranta: 2026-12-23. Dokument nadrzędny wobec wcześniejszej ramy „world models jako główny obszar” w [research-question.md](research-question.md); tamten tekst zostaje jako wcześniejsza wersja robocza.

## Temat

**Self-Perpetuating Conformational Memory Networks for Continual Learning (SPCMN).**

Inspiracja: funkcjonalne priony i samopodtrzymujące się konformacje białek (CPEB, CPEB3, Orb2). To inspiracja, nie dosłowne odwzorowanie biologii. Zastosowania: continual learning, associative memory, world models, temporal reasoning, knowledge reconstruction, online learning, alternatywne mechanizmy pamięci dla LLM. World models to potencjalne zastosowanie, nie obowiązkowy pierwszy etap.

## Główny problem

Czy rozproszony system pamięci oparty na samopodtrzymujących się konfiguracjach stanów, adaptacyjnej topologii oraz lokalnych regułach aktualizacji może osiągnąć korzystniejszy kompromis między stabilnością, plastycznością, pojemnością informacyjną, regeneracją wiedzy oraz kosztem obliczeniowym niż istniejące mechanizmy ciągłego uczenia?

Wartościowy może być też rezultat negatywny: matematyczne granice lub warunki, w których taki mechanizm nie działa.

## Założenia projektowe A1–A11

- A1. Wiedza jest emergentną właściwością konfiguracji stanów powiązanych elementów, a nie pojedynczych elementów.
- A2. Jeden element może uczestniczyć w reprezentowaniu wielu różnych informacji.
- A3. Wiedza nie powinna być przechowywana wyłącznie w klasycznych wagach; główny przedmiot badań to stany i ich zależności.
- A4. Topologia sieci może dynamicznie się zmieniać.
- A5. Sąsiedztwo ma wynikać z wyuczonych zależności informacyjnych, nie wyłącznie z geometrii.
- A6. Aktualizacja wiedzy lokalnie i w sposób zdecentralizowany, bez nadrzędnego mechanizmu zarządzającego każdą aktualizacją.
- A7. Obliczenia powinny potencjalnie umożliwiać równoległą realizację macierzową.
- A8. Nowe zależności powinny być odkrywane przede wszystkim przez obserwacje i doświadczenia.
- A9. Informacja sprzeczna nie musi być prawdziwa; zaskoczenie, wiarygodność i intensywność uczenia to odrębne kwestie.
- A10. Konfiguracje powinny potencjalnie umożliwiać samopodtrzymywanie i regenerację z niepełnej informacji (hipoteza projektowa).
- A11. Temporalnie: nowa obserwacja może reinterpretować przeszłość, aktualizować teraźniejszość i zmieniać rozkład przyszłych stanów.

Założenia mogą zostać zmienione, jeśli analiza lub eksperymenty wykażą ich niezasadność.

## Formalizm roboczy

Dynamiczny graf: G_t = (V, E_t, S_t), macierz A_t, obserwacja O_t.

- S_(t+1) = f(S_t, A_t S_t, O_t)
- A_(t+1) = g(A_t, S_t, O_t)

f i g nie są zdefiniowane. Wymóg lokalności: aktualizacja elementu bazuje na jego stanie, stanach sąsiadów i lokalnie dostępnych obserwacjach. Sam zapis macierzowy nie gwarantuje lokalności ani efektywności.

## Znane ograniczenia — W1–W6 (skrót)

- W1. Informacji nie można odtworzyć z niczego. Dla dokładnej rekonstrukcji dyskretnej wymagane H(X | Y, M) = 0; trzeba oddzielić rekonstrukcję dokładną od probabilistycznego przybliżenia.
- W2. Złożoność: pełna komunikacja O(n²), k sąsiadów O(nk). To tylko pojedyncza agregacja; do budżetu wliczyć odkrywanie i zmianę krawędzi, przechowywanie topologii, iteracje, kodowanie i dekodowanie.
- W3. Przy stałej topologii i propagacji o ≤1 krawędź/iterację: T_min(i,j) ≥ d_G(i,j). Dynamiczna topologia może to zmienić, ale nie za darmo.
- W4. Współdzielenie elementów może powodować interferencję i selektywną aktualizację, ale nie udowodniono, że zawsze. To przedmiot analizy.
- W5. Zaskoczenie I(x) = −log₂ P(x) nie jest wiarygodnością. Trzeba odróżniać anomalię, błąd, zmianę środowiska, nowy kontekst i nową wiedzę. Inspiracje: Bayes, change-point, metaplasticity, neuromodulacja, konsolidacja.
- W6. Dla S_(t+1)=A S_t: |λ|<1 zanik, |λ|>1 wzrost, |λ|=1 zachowanie amplitudy; wielowymiarowo też bloki Jordana. Docelowo prawdopodobnie potrzebna analiza nieliniowych układów, atraktorów, metastabilności. Nie zakładać, że pamięć = pojedynczy punkt stały.

## Trade-offy do analizy — T1–T8

T1 stability–plasticity · T2 memory sharing–interference · T3 locality–global consistency · T4 redundancy–memory efficiency · T5 learning speed–reliability · T6 sparsity–communication · T7 adaptive topology–reorganization cost · T8 regeneration–error propagation.

Nie zakładać, że wszystkie są fundamentalne lub nieuniknione. Cel: potencjalnie korzystniejsza granica Pareto przy równym budżecie zasobów.

## Otwarte pytania

Czym jest matematycznie pojedynczy stan? Jak reprezentować wiedzę stanami? Jak mierzyć zależności informacyjne? Jak lokalnie odkrywać nowe zależności? Jak definiować i zatrzymywać propagację? Jak zapewnić selektywność? Jak odróżniać anomalie od zmian wiedzy? Jak tworzyć/usuwać połączenia bez centrum? Jak nie rozprzestrzeniać błędów? Jak stabilizować konfiguracje? Jakie są granice pojemności, roli redundancji i struktury? Czy regeneracja jest możliwa? Czy mechanizm generalizuje poza obserwowane wzorce? Czy pokonuje baseline przy równoważnym budżecie?

## Metryki i budżet

Memory capacity, bits per stored pattern, reconstruction accuracy, forgetting rate, forward/backward transfer, learning efficiency, update/retrieval cost, propagation selectivity, convergence time, robustness to noise/node deletion/erroneous observations, topology reorganization cost, total memory footprint. Budżet musi objąć stany, połączenia, parametry reguł, metadane i zewnętrzne mechanizmy pamięci. Porównania przy porównywalnych zasobach.

## Powiązane kierunki

Hopfield i modern Hopfield, associative memory, adaptive coevolutionary networks, neural cellular automata, self-organizing systems, dynamical systems, attractor networks, energy-based models, continual learning, local plasticity, synaptic consolidation, functional prions, distributed memory, PGM, belief propagation, temporal inference, Bayesian filtering/smoothing, world models, graph-based memory, information theory, error-correcting codes, statistical mechanics, distributed computing.

## Plan pierwszego eksperymentu

Najpierw mały abstrakcyjny system pamięci na kontrolowanych wzorcach (nie duży LLM): przechowywać nakładające się wzorce, przyswajać kolejne, zachowywać poprzednie, regenerować częściowo uszkodzone konfiguracje, selektywnie reagować na nowe obserwacje, ograniczać propagację błędów, zachować koszt. Porównania z baseline’ami. Nie projektować złożonej architektury przed minimalnym problemem i warunkami falsyfikacji.

## Program nauki matematyki (skrót)

Logika i dowody → zbiory → algebra liniowa → analiza → prawdopodobieństwo → matematyka dyskretna → grafy → informacja → kodowanie → układy dynamiczne → optymalizacja → mechanika statystyczna → neuronauka obliczeniowa → metodologia. Budżet 20–25 h/tyg.

## Stan obecny

Mamy temat, pytanie, założenia, ograniczenia i trade-offy. Nie ma: udowodnionego twierdzenia, potwierdzonej nowości, formalnej definicji SPCMN, architektury ani prototypu. Biblioteka startowa: [literature/library/index.md](../literature/library/index.md). Ocena formalizmu i propozycja P0: [formalization-review-2026-12-23.md](formalization-review-2026-12-23.md).


## Aktualizacja DS-000 (2026-12-25)

Nowe decyzje D1–D4 i otwarte problemy P2–P6: [DS-000-synchronization.md](DS-000-synchronization.md). A1–A16, W1–W11, T1–T14, H1–H4 pozostają bez zmian. Analiza P5: [DS-001.md](DS-001.md).
