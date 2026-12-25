# STATUS — SPCMN v0.3 (DS-002) · 2026-12-25

## W jednym zdaniu

Mamy temat, pytanie i wspólny słownik. Nie mamy jeszcze gotowej definicji modelu, implementacji ani wyniku.

## SPCMN v0.3 — DS-002 (2026-12-25)

- Przyjęto D5–D15 i zamrożono stan pojęciowy jako **SPCMN v0.3**: [DS-002-v0.3-synchronization.md](DS-002-v0.3-synchronization.md).
- Zachowano A1–A16, W1–W11, T1–T14, H1–H4, D1–D4, Model B/C i DS-001. Wszystkie wcześniejsze równania pozostają kandydatami.
- Nowe pojęcia: automaty jako jednostki, L2 emergence przez kompozycję funkcji, konsolidacja konfiguracji wiedzy, conformational selectivity, dynamic structural compatibility, unilateral interaction, idempotence, semantic stability, niezależne obserwacje.
- Nadal nierozstrzygnięte: L2 emergence, minimalna heterogeneity, uniform vs adaptive message content, mechanizm propagacji z DS-001, relacja D11 z P6/H4, formalne definicje D6–D15.

## DS-000 i DS-001 (2026-12-25)

- **DS-000 — synchronizacja:** przyjęto D1–D4 i zarejestrowano P2–P6 ([DS-000-synchronization.md](DS-000-synchronization.md)).
- **D1** wiedza = konfiguracje stanów węzłów i relacji (rozszerza A1, A12–A14); **D2** relacje odkrywane w uczeniu (potwierdza A8); **D3** lokalne interakcje zmieniają także reguły; **D4** emergent rule formation (rozróżnienie parametryczne/strukturalne nierozstrzygnięte).
- **DS-001** zakończone: porównanie autonomicznej propagacji, walidacji lokalnej i reinforcement/decay dla P5 ([DS-001.md](DS-001.md)). **Nie wybrano mechanizmu**.
- Nowe referencje: [literature/library/ds001-references.md](../literature/library/ds001-references.md) (13 zweryfikowanych metadanych + 2 unverified).
- Otwarte problemy i zadania: [open-research-problems.md](open-research-problems.md), [research-tasks.md](research-tasks.md).

## Ustalone — skrót

- **Temat:** Self-Perpetuating Conformational Memory Networks for Continual Learning (SPCMN). Inspiracja: funkcjonalne priony (CPEB, CPEB3, Orb2); bez dosłownego kopiowania biologii.
- **Pytanie główne:** czy rozproszona pamięć oparta na samopodtrzymujących się konfiguracjach, adaptacyjnej topologii i lokalnych regułach może poprawić kompromis między stabilnością, plastycznością, pojemnością, regeneracją i kosztem?
- **Pamięć jest w konfiguracji:** wiele treści może współistnieć w jednym stanie M — jako nakładające się konfiguracje lokalne — a nie tylko jako osobne globalne atraktory, między którymi się przełączamy (A12).
- **Węzły i relacje mają stany** (S i L); znaczenie wynika ze stanu elementu i relacji z sąsiadami (A13–A14). Relacja może się zmieniać pod wpływem stanów końców.
- **Aktualizacja ma być lokalna.** Topologia może się zmieniać, ale nie chcemy centralnego mechanizmu zarządzającego każdą zmianą. A15: system ma umieć utrzymywać kilka konkurencyjnych hipotez (uszkodzenie vs zmiana środowiska itp.) i nie rozstrzygać ich automatycznie.
- **Słownik:** M = (G, S, L) to pełny stan pamięci; X to treść; q to zapytanie; R to odczyt; D to uszkodzenie; F to lokalna dynamika naprawy. Prawidłowy odczyt to R(M,q)=X.
- **Regeneracja** = po uszkodzeniu D i lokalnej dynamice F odzyskujemy tę samą treść przez odczyt R, choć nie musi to być identyczna konfiguracja: R(F^τ(D(M)),q)=R(M,q).
- **A16:** porównujemy dwa odczyty przy tych samych pamięciach, zapytaniach, uszkodzeniach i budżetach. Model B = ściśle lokalny odczyt (baseline). Model C = odczyt zaczyna się lokalnie i może rozszerzać aktywny nośnik przez lokalną propagację. H0: μ_C−μ_B≤0; H1: μ_C−μ_B>0.
- **Wiemy też, czego nie wolno uznać za nowe:** XOR/gauge i cykle to znana algebra; „data incest” i liczenie tego samego dowodu wiele razy to znany problem; covariance intersection służy do fuzji przy nieznanych korelacjach; sama nazwa „relacyjna pamięć” czy „lokalna plastyczność” nie jest nowością.
- **Mamy bibliotekę 29 prac** i notatki w literature/library/.

## To są moje propozycje — NIE ustalenia

- dokładna definicja „lokalnej konfiguracji treści” i “budżetu zapytania” (nazwałem to P1/P1′);
- konkretny wzór statycznego Modelu B z nośnikiem C_B, dekoderem R_B i warunkiem Y_B;
- wybór primary endpointu (binarna dokładna rekonstrukcja vs ciągła dokładność);
- test McNemara, testy permutacyjne, klastrowanie po konfiguracji M, power analysis;
- „kontrola dostępu” — porównanie z B, który widzi ten sam zbiór co C, itd.

To wszystko może być dobre albo złe — wymaga Twojej akceptacji lub zmiany. Nie jest jeszcze wiążące.

## Czego jeszcze NIE ustaliliśmy

- Czym dokładnie jest lokalna konfiguracja treści i jak duży może być nośnik.
- Co dokładnie wolno zobaczyć odczytowi (lokalnie vs całościowo), i co wolno mu zrobić z zapytaniem q (czy q jest wskazówką, czy adresem).
- Jak mierzyć wielkość i koszt zapytania.
- Jakie są dokładne reguły aktualizacji i uczenia θ/ψ, jak powstają i znikają krawędzie.
- Jaki jest primary endpoint i ostateczny test statystyczny.
- Czy H1–H4 są prawdziwe; nie mamy jeszcze żadnego twierdzenia ani wyniku eksperymentu.

## Następny mały krok

Zanim wejdziemy w C: zdefiniować najprostszy statyczny Model B (lokalny odczyt) i sprawdzić, że jego definicja nie jest pusta. Nie implementujemy jeszcze niczego.
