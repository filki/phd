# Research update A16 — lokalny odczyt B vs propagujący C

Data: 2026-12-23. Status: decyzja projektowa doktoranta A16; P1 zaktualizowane; propozycja minimalnej formalizacji statycznego Modelu B. Nie implementujemy jeszcze C.

## Decyzja A16

Docelowy odczyt zaczyna się lokalnie i dynamicznie rozszerza dostęp do powiązanych konfiguracji przez lokalną propagację. Ściśle lokalny odczyt jest baseline’em.

- **Model B:** odczyt ograniczony do ustalonego lokalnego nośnika.
- **Model C:** odczyt zaczyna się lokalnie i może rozszerzać aktywny nośnik przez lokalne interakcje.

Porównanie na tych samych konfiguracjach pamięci, zapytaniach, uszkodzeniach i kontrolowanych budżetach. Hipoteza: H0: μ_C−μ_B≤0; H1: μ_C−μ_B>0, gdzie μ to oczekiwana skuteczność rekonstrukcji. Próby zależne. Raportować: koszt obliczeniowy, liczbę odwiedzonych elementów, liczbę interakcji, czas propagacji, budżet informacyjny zapytania, wielkość aktywnego nośnika, wielkość efektu i przedziały ufności. Sukces wynikający wyłącznie z większego dostępu do informacji nie jest przewagą architektury.

## P1′ — po A16

P1 (lokalna konfiguracja treści + budżet zapytania) zostaje zawężone do wspólnego protokołu B i C:

1. wybrać wspólny obiekt przypadku: `(G, S, L, q, D)` i odpowiednią treść `X`;
2. zdefiniować **statyczny nośnik B**: ustalony `C_B(q) ⊆ V∪E`, niezależny od `M` i niezmieniany w trakcie odczytu;
3. wybrać rodzinę dekoderów `R_B` i «metrykę primary» `Y`;
4. zdefiniować wektor budżetu `β` (w tym bogactwo informacyjne zapytania `b_Q(q)`) i sposób dopasowania go między B i C;
5. dopiero potem zdefiniować C z rosnącym `C_t(q)` i porównać przy tym samym `β`.

**P1′**: czy da się nadać tym elementom znaczenie, tak by porównanie nie było trywialne (q nie przenosi odpowiedzi, R nie widzi poza nośnikiem dla B, wsparcie nie jest całe V, a budżet jest policzalny). Wersja minimalna: stany binarne, dwa wzorce, jeden wspólny węzeł, bez dynamiki.

## Minimalna formalizacja statycznego Modelu B

Niech `𝒮, ℛ` — skończone zbiory stanów węzła i relacji (na start `{0,1}`), `G=(V,E)`, `n=|V|`, `S∈𝒮^V`, `L∈ℛ^E`, `M=(G,S,L)`.

- **Zapytanie**: `q=(A_q,c_q)`, gdzie `A_q⊆V` to kotwice startowe, a `c_q: A_q→𝒮` to częściowa wskazówka. Nie ustalamy tu, czy q jest zarazem indeksem treści — to osobna decyzja.
- **Budżet informacyjny zapytania**: `b_Q(q)` — liczony w ustalonym kodzie koszt opisu q (np. liczba bitów wskazówki + koszt wskazania pozycji kotwic); raportować oddzielnie, nie chować w budżecie nośnika.
- **Nośnik B**: `C_B(q) ⊆ V∪E` wyznaczony przez q i G **przed** obserwacją M; nie zmienia się podczas odczytu i zawiera kotwice (np. kula o promieniu r wokół `A_q`, ale forma geometryczna to wybór).
- **Odczyt B**: `R_B(q, M|_{C_B(q)}) → X`; R_B widzi wyłącznie `(q, M|C_B)`. Klasa dekoderów (ręczna lub uczona, parametr θ wspólny dla przypadków) jest do ustalenia — formalizacja wymaga tylko, by nie omijała ograniczenia nośnika.
- **Uszkodzenie**: `D∈𝒟`, `D(M)` modyfikuje/uszkadza składowe; D i jego budżet są identyczne dla B i C.
- **Wynik**: `Y_B(M,q,D) = 1{R_B(q, D(M)|C_B(q)) = X(q)}`; μ to `E[Y]` dla ustalonego rozkładu przypadków. To binarna „dokładna rekonstrukcja semantyczna”; dokładność ciągła jest osobną metryką, nie tym samym μ.
- **Wektor kosztu B**: co najmniej `(b_Q(q), |C_B(q)∩V|, |C_B(q)∩E|, operacje_B(q), czas_B(q))`; dla C dochodzą liczba odwiedzonych elementów, liczba interakcji i czas propagacji. Nie wolno zwijać ich w jeden indeks, jeśli mają służyć do porównania architektur.

## Jak porównywać B i C bez confoundera dostępu

- Główny wynik: przy **tym samym** wektorze `β` (informacyjny budżet zapytania + wielkość/struktura nośnika + koszt obliczeniowy), porównać `μ_C−μ_B` na parowanych przypadkach.
- Pomocnicza kontrola: dać B ten sam **zbiór elementów**, który C ostatecznie odwiedziła (albo losowy podzbiór tej samej wielkości), ale bez sekwencyjnego rozszerzania. Jeśli B dogania C, zysk był efektem dostępu do informacji, nie architektury.
- Raportować krzywą sukces–budżet (Pareto) i przyznawać przewagę architektoniczną tylko przy dominacji w tym samym punkcie budżetu.

## Statystyka — wkład do wyboru testu

- **Primary endpoint musi być zdefiniowany przed testem.** Dla `Y∈{0,1}` (dokładna rekonstrukcja) pary dają tablicę 2×2: `n10 = #C wygrywa B`, `n01 = #B wygrywa C`. Test **jednostronny McNemar** (exact binomial dla małych prób); statystyka opiera się na parach niezgodnych, nie na obu marginesach. Różnica `Δ=(n10−n01)/N`; CI dla różnicy proporcji parowanych (np. Newcombe) lub bootstrap blokowy.
- Dla ciągłej skuteczności `d_j=Y_Cj−Y_Bj`: test **znakowy permutacyjny** na parach (przy założeniu symetrii pod H0) lub paired t, jeśli rozkład różnic uzasadnia normalność; Wilcoxon dla skali porządkowej. Nie wybierać testu po zobaczeniu wyniku.
- Jeśli wiele zapytań/uszkodzeń pochodzi z tej samej konfiguracji M, to nie są niezależne: permutacje/bootstrap na poziomie konfiguracji (klastrach) albo model z efektem losowym.
- Wiele budżetów testowych: wybrać **jeden** primary budget; resztę traktować jako eksploracyjne i korygować na wielokrotność, jeśli mają być wnioskowane.
- Moc: liczba przypadków zależy od odsetka par niezgodnych; potrzebny pilot do sensownego power analysis. Raportować bezwzględną różnicę skuteczności + CI (i ewentualnie standaryzowaną), nie tylko p-value.

## Status

P1 zaktualizowane do P1′. Minimalny statyczny B jest formalizowany; nie implementujemy jeszcze C ani pełnego mechanizmu.
