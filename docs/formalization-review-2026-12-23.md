# Formalization review — 23.12.2026

Status: ocena robocza asystenta; propozycja P0 do przedyskutowania. Nie jest to ustalenie doktoranta.

## Werdykt

Obecny zapis jest spójną notacją, ale nie jest jeszcze modelem falsyfikowalnym. Dla dowolnych f, g równania obejmują właściwie każdy dynamiczny grafowy RNN (z trywialnym S_(t+1)=S_t włącznie). Dopiero ograniczenie klasy f, g i dopisanie relacji stan→treść robi z tego problem matematyczny.

## Główne luki

1. **Brak semantyki pamięci.** W równaniach nie ma X ani odczytu R(S). W1 używa X i M, ale ich nie definiuje; H(X|Y,M)=0 jest warunkiem koniecznym w dyskretnym modelu statystycznym, nie gwarancją lokalnej realizowalności. Zaskoczenie z W5 wymaga zdefiniowanego P. Bez R pojęcia pojemności, zapomnienia i interferencji są nieokreślone; stała konfiguracja też jest „samopodtrzymująca”.
2. **Lokalność nie wynika z notacji.** f dostaje cały wektor, g całą macierz; A_t S_t to tylko jedna agregacja. Potrzebny jawny zapis per-węzeł: S_i(t+1)=f_θ(S_i(t), (S_j(t)) dla j∈N_i(t), O_i(t)) oraz lokalne g_θ. Inaczej „lokalny” jest deklaracją, nie własnością.
3. **Samopodtrzymywanie i regeneracja nie mają definicji.** Trzeba wskazać obiekt (punkt stały, orbita, zbiór niezmienny, rozkład), operator uszkodzenia D, dozwolony czas T i odczyt, po którym stwierdzamy odzyskanie wzorca. Dla A_t=A(S_t) to układ nieautonomiczny — widmo jednej macierzy z W6 nie decyduje o stabilności.
4. **A2 jest niedookreślone i częściowo standardowe.** W jednej konfiguracji węzeł ma jedną wartość. „Uczestniczy w wielu informacjach” znaczy albo wiele konfiguracji w czasie/kontekstach, albo superpozycja w jednym S. Przy operatorze nieliniowym superpozycja nie jest oczywista. Współdzielenie węzłów jest standardem w pamięci asocjacyjnej/Hopfield; nowa musiałaby być klasa dynamiki i rola topologii, nie samo hasło.
5. **Brak cyklu życia uczenia.** Które obiekty się zmieniają przy zadaniu (S, A, θ)? Co jest wejściem, co wyjściem, jak mierzyć forward/backward transfer? To da się dopisać po definicji odczytu.
6. **W1–W6 to warunki brzegowe, nie twierdzenia o SPCMN.** W1 i W3 podają konieczne warunki informacyjne/graficzne; nie mówią jeszcze, że lokalna reguła potrafi je spełnić. W4 jest otwarte.

## P0 — najmniejszy nierozwiązany problem (propozycja)

Nie pytamy od razu o pojemność, algorytm ani nowość. Najpierw trzeba formalnie odróżnić „stabilna konfiguracja” od „konfiguracja, która odzyskała tę samą treść po uszkodzeniu”.

Minimalny obiekt: zbiór V={1,…,n}, alfabet Σ (na start {0,1}), mapa lokalna T_θ: Σ^n→Σ^n o wspólnym θ i sąsiedztwie ≤ k, odczyt R: Σ^n→X, operator uszkodzenia D⊂V (np. ustawienie nieznane/zerowe) i czas T. Lokalność: (T_θ(s))_i = f_θ(s_i, (s_j)_{j∈N(i)}), bez dostępu do globalnego indeksu.

**P0.** Czy w tej klasie istnieją dwa różne wzorce x≠y, których nośniki się nakładają, oba są niezmiennicze (albo leżą w niezmienniczym zbiorze), mają rozłączne baseny, a po uszkodzeniu D (np. jednego węzła) lokalna dynamika bez nowej obserwacji odtwarza tę samą treść w ≤T krokach?

W wersji absolutnie minimalnej: Σ={0,1}, stałe A, propagacja o 1 krawędź/iterację, |D|=1, T≤2. Jeśli P0 się uda — masz definicję, konstrukcję lub kontrprzykład. Jeśli nie — masz no-go dla tej klasy.

## Czego jeszcze nie twierdzimy

- Że to nowe naukowo: autoasocjacyjne Hopfieldy (m.in. Ramsauer et al. 2020), NCA (Mordvintsev et al. 2020) i adaptive networks (Gross & Blasius 2008) pokrywają częściowo te motywy.
- Że pamięć musi być punktem stałym — P0 dopuszcza zbiory niezmiennicze.
- Że W1 daje wystarczalność albo że „zaskoczenie” jest wiarygodnością.
- Że podział na tematy z listy bibliograficznej jest już taksonomią mechanizmów.
