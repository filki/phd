# Start here

Stan: 2026-12-23 · nowy workspace

## Gdzie jesteśmy

- Doktorat: informatyka / data science / AI.
- Kierunek: world models. Punkt wyjścia: linia RSSM/Dreamer oraz DIAMOND.
- Pomysł roboczy: model świata inspirowany prionami, który po uszkodzeniu warstw odbudowuje wiedzę.
- Tytuł roboczy (23.12.2026): **Self-Perpetuating Conformational Memory Networks for Continual Learning**.
- Biblioteka: [literature/library/index.md](../literature/library/index.md) — 29 prac, 6 tematów, 17 ★ (Zotero 11 + JSON/BibTeX).
- Opiekun: masz go — uzupełnij [admin/supervisor.md](../admin/supervisor.md).
- Narzędzia: [docs/ai-research-toolkit.md](ai-research-toolkit.md) — uruchom bash scripts/phd-research --help.

## Po kwerendzie (21–23.12.2026)

- Nie znalazłem publikacji realizującej dokładnie „prion-like self-repair world modelu”.
- Blisko: FluidWorld (self-repair po korupcji), Prion-ViT, Weight Space Misfolding (analogia prionowa dla wag, bez samopropagacji), PDDL world-model self-repair, neuromorficzne self-repair.
- Wniosek: luka istnieje, ale trzeba ją zawęzić do testowalnego pytania. Pełna lista → [literature/reading-list.md](../literature/reading-list.md).

## Trzy możliwe ramy (do wyboru z opiekunem)

| Rama | Co to | Typ | Główne ryzyko |
|---|---|---|---|
| A | template-directed self-repair w world modelach | CS / ML | trzeba pokazać przewagę nad redundancją, replay, self-distillation |
| B | world model jako symulator choroby prionowej | computational biology | potrzebna współpraca i dane biologiczne |
| C | prion-like propagacja wag i bezpieczeństwo | AI safety | dual-use; bardzo spekulatywne |

Rekomendacja startowa: A jako główna; B i C jako poboczne kierunki rozwoju.

## Następne 5 kroków

- [ ] Uzupełnij admin/supervisor.md: kto, gdzie, w czym się specjalizuje, co ustaliliście.
- [ ] Zapisz w docs/research-question.md wersję pytania uzgodnioną z opiekunem (choćby 3 zdania).
- [ ] Przeczytaj minimum z literature/reading-list.md i zrób 1 notatkę z papieru.
- [ ] Uzupełnij proposal/one-page.md.
- [ ] Zaplanuj minimalny pilot w experiments/README.md.

## Gdy coś się stanie

- po spotkaniu → meetings/RRRR-MM-DD-temat.md
- nowa decyzja → docs/decision-log.md
- nowy papier → literature/notes/...
- postęp → journal/RRRR-MM-DD.md
