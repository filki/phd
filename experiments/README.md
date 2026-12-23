# Experiments

Kod jeszcze nie istnieje. Najpierw protokół, potem pilot.

## Minimalny pilot — propozycja v0

- Model: mały latent world model (RSSM / DreamerV3-lite); proste środowisko z obrazem lub stanem.
- Uszkodzenia: (a) usunięcie warstwy, (b) usunięcie głowicy, (c) ablacja neuronów 10–50%.
- „Szablon”: do zaprojektowania. Kandydaci: podzbiór wag, aktywacje/komunikaty, hypernetwork.
- Baseline’y: retraining from scratch; fine-tune na danych; distillation z checkpointu/teacher; ensemble; redundantne kopie; dropout/layer dropout.
- Metryki: odzyskany zwrot/error rolloutu, liczba kroków konwersji, rozmiar seeda, koszt GPU, zapomnienie innych zadań.
- Kontrola: porównuj przy tym samym budżecie parametrów i danych; ≥3 seedy.
- Wynik ujemny jest wynikiem — zapisz go.

## Zasady

- Każdy run: config, seed, commit, komenda.
- Surowce: experiments/runs/ (gitignore). Podsumowanie: experiments/results.md.
- Nie porównuj wyników przy różnych budżetach bez adnotacji.
- Najpierw odtwórz prosty baseline, potem dodawaj mechanizm.
- Nie zaczynaj od DIAMOND — najpierw mały model.

## Struktura (do utworzenia)

- experiments/src/ — kod
- experiments/tests/ — testy (nowy kod = test)
- experiments/configs/ — konfiguracje
- experiments/results.md — tabela podsumowania
