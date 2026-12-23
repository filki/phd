# Literature check i krytyka — SPCMN v0.2 (2026-12-23)

Status: wstępny przegląd (web_search + biblioteka), nie systematyczny. Ocena do wspólnej dyskusji. Nie potwierdza nowości.

## Co już istnieje pod inną nazwą

| Obszar | Co wiadomo | Implikacja dla SPCMN |
|---|---|---|
| Distributed associative memory / Hopfield | nakładające się wzorce, interferencja, pojemność i baseny są badane od dekad; np. [Ramsauer et al. 2020](https://arxiv.org/abs/2008.02217), [Hopfield 1982](https://www.pnas.org/doi/10.1073/pnas.79.8.2554) | A2/A12 nie jest nowe jako hasło. Nowe musiałoby być np. ograniczenie lokalności odczytu, wspólny stan z wieloma treściami bez przełączania atraktorów. |
| Adaptive coevolutionary networks | sprzężenie stanu i topologii, lokalne reguły, sieci adaptacyjne; [Gross & Blasius 2008](https://arxiv.org/abs/0709.1858) | A4–A6 już mają nazwę i literaturę. Liczy się konkretny mechanizm i wynik, nie sam coupling. |
| PGM / loopy BP | BP jest dokładne na drzewach; na grafach z cyklami „double counting” i brak globalnych gwarancji; [przegląd podwójnego liczenia dowodów](https://www.cs.huji.ac.il/w~yweiss/cbcl.pdf) | A15 i W11 częściowo pokrywa teoria grafów czynnikowych. Trzeba zdefiniować, czego brakuje względem BP/junction tree. |
| Data incest / provenance | znany problem wielokrotnego użycia tej samej informacji w rozproszonej fuzji; np. [praca doktorska UWA](https://api.research-repository.uwa.edu.au/ws/portalfiles/portal/18537740/THESIS_DOCTOR_OF_PHILOSOPHY_WEI_BaiShen_2017.PDF); [Exact Data-Incest Removal... (IEEE 2026)](https://ieeexplore.ieee.org/document/11726597) | H3/H4 nie są same w sobie nowe. Otwarte może być „lokalne, tanie provenance bez pełnej historii”. To wymaga porównania z tą pracą. |
| Covariance intersection | [Julier & Uhlmann 1997](https://scholar.google.com.mx/citations?view_op=view_citation&hl=es&user=BHUj3DkAAAAJ&citation_for_view=BHUj3DkAAAAJ:zYLM7Y9cAGgC#1): spójna fuzja przy nieznanych korelacjach | Znany standard; dla SPCMN punkt odniesienia dla niepewności i zależności dowodów. |
| Bayesian change-point / surprise | [Adams & MacKay 2007](https://arxiv.org/abs/0710.3742): online detekcja zmiany parametrów; są też modele surprise-based | W10 to geometrycznie twierdzenie Bayesa, nie nowy efekt. Wymaga zdefiniowania P(o|H) i kosztu decyzji. |
| Gauge / XOR / cycles | W8–W9 to znana algebra: r_ij=s_i XOR s_j jest coboundary na grafie; spójne etykiety krawędzi należą do cut-space, a cykl daje relację parzystości (cycle space). Dla spójnego grafu global flip to gauż; bez punktu odniesienia nie ma identyfikacji. | W8–W9 nie są nowe. T9 to klasyczny konflikt niezmienniczość–identyfikowalność. |
| Structural identifiability | [standardowa analiza](https://arxiv.org/abs/2508.18853) parametry/ukryte stanu z danych; W10 to specjalny przypadek nieidentyfikowalności | Trzeba jawnie podać model, klasy hipotez, prior i obserwację. |
| Relational representation learning / GNN | edge features, wiadomości lokalne, dynamiczne grafy; A13–A14 to w dużej mierze znany reżim, m.in. factor graph / message passing | Trzeba wykazać separację lub wartość nowej własności, nie tylko terminologię. |
| Local plasticity / synaptic consolidation | [Benna & Fusi 2016](https://arxiv.org/abs/1507.07580) i długa literatura | „lokalna aktualizacja” i „konsolidacja” już mają bogatą teorię; to kontekst, nie automatyczna nowość. |

Uwaga: powyższe to pierwszy przegląd, nie wyczerpująca kwerenda. Część wyników (np. IEEE 2026) to świeże prace; trzeba je przeczytać przed jakimkolwiek twierdzeniem o luce.

## Co nadal jest niedookreślone w SPCMN v0.2

1. **„Lokalna konfiguracja treści” nie ma definicji.** Nie ma nośnika C_α, pojęcia wsparcia, sposobu, w jaki treść zależy od fragmentu M, ani dopuszczalnej złożoności zapytania q_α. Bez tego A12 jest hasłem, a W7 jedynie stwierdzeniem sprzeczności.
2. **Budżet zapytania i odczytu.** Jeżeli q może mieć dowolną długość lub R widzi całe M, „współistnienie” można zrobić trywialnie. Trzeba ograniczyć, co q wnosi i od czego może zależeć R.
3. **Lokalność odczytu.** Nierozstrzygnięte: R globalne czy R zależne tylko od lokalnej konfiguracji. To wpływa na W7 i na pojęcie nośnika.
4. **A14 nie odróżnia się jeszcze od znanych reprezentacji.** Stan krawędzi to w istocie edge feature/factor; potrzebna jest własność, której nie ma zwykły factor graph oraz adaptacyjna waga.
5. **A15 nie ma formalizmu.** Brak przestrzeni hipotez, priorów, likelihoodów i reguły aktualizacji. W10 nie można stosować bez modelu P(o|H).
6. **brak W, θ, ψ, harmonogramu, definicji F i D.** Semantyka podaje nazwy, nie równania; W(M,X) nie występuje w żadnym równaniu.
7. **Regeneracja** jest już ładnie odróżniona od powrotu do tej samej fizycznej konfiguracji, ale brak klasy uszkodzeń, τ, progu sukcesu i wymiaru q. D(M) może usuwać węzły, stany, krawędzie albo ich fragmenty — to różne problemy.

## Gdzie może być oryginalny wkład (kandydaci, nie ustalenia)

- **Wynik o współistnieniu lokalnych treści przy wspólnym nośniku** — np. warunki konieczne i wystarczające dla dwóch treści z nakładającymi się nośnikami, ze wspólnym M i lokalnym odczytem; w szczególności «pojemność wspólnego stanu» albo no-go.
- **Koszt provenance** — mechanizm lokalny, który nie liczy tego samego dowodu jako niezależnego, bez pełnej historii i z policzalnym budżetem. Istniejąca praca o data incest jest punktem odniesienia.
- **Połączenie regeneracji z wnioskowaniem o przyczynie** (uszkodzenie vs zmiana środowiska) w jednym lokalnym modelu. BOCPD rozwiązuje drugą część, ale trzeba pokazać, co jest nowego w modeling pamięci.
- **Relacyjny kod z niezmienniczością gauge i jednoczesną identyfikowalnością** — o ile nie zostanie to sprowadzone do znanej synchronizacji/cycle codes.
- **Twierdzenie o granicy** (Brak możliwości) może być tak samo wartościowe.

To nie są obiecane luki. Każdy z tych punktów wymaga czytania literatury i formalnego zdefiniowania; sama kombinacja nazw nie wystarcza.

> **A16 — P1 zaktualizowane (23.12.2026):** P1′ i minimalny statyczny Model B: [research-update-a16.md](research-update-a16.md). Poniższy P1 to wersja historyczna.

## P1 — wersja pierwotna (przed A16)

**Zdefiniować „lokalną konfigurację treści” i warunek współistnienia z budżetem zapytania.**

Minimalny obiekt: skończone V, zbiór treści X, mapa odczytu R(M,q), wsparcie C_α ⊆ V∪E. Chcemy warunku postaci:

- dla każdego M i t: R(M,q_α)=R(M|C_α,q_α) — odczyt zależy tylko od M na C_α (jeśli przyjmujemy lokalność odczytu),
- q_α nie zawiera odpowiedzi X_α i ma ograniczony opis (inaczej trywialnie),
- ten sam M realizuje wiele treści α z V_α ∩ V_β ≠ ∅,
- W7 jest twierdzeniem wynikającym z definicji, nie nazwą.

Dopiero potem dochodzą F, D, τ i dynamika. Wersja minimalna do analizy: dwa treści, skalarne stany binarne, jeden wspólny węzeł, brak dynamiki (statyczny problem kodowania); potem ten sam przypadek z lokalną regułą i uszkodzeniem.

## Pytanie sterujące (jedno)

Czy lokalność ma obejmować także odczyt — to znaczy R(M,q_α) ma zależeć wyłącznie od M na nośniku C_α (plus samego q_α) — czy lokalna ma być tylko aktualizacja, a odczyt może korzystać z całego M?
