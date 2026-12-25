# Start here

Stan: 2026-12-25 (DS-000, DS-001, DS-002 / SPCMN v0.3)

## Gdzie jesteśmy

- Doktorat: informatyka / data science / AI.
- **Tytuł roboczy:** Self-Perpetuating Conformational Memory Networks for Continual Learning (SPCMN). Kontekst: [docs/research-context-v2.md](research-context-v2.md).
- Inspiracja: samopodtrzymujące się konformacje (funkcjonalne priony: CPEB, CPEB3, Orb2), nie dosłowna biologia. World models to potencjalne zastosowanie, nie obowiązkowy pierwszy etap.
- Główny problem: czy rozproszony system pamięci oparty na samopodtrzymujących się konfiguracjach stanów, adaptacyjnej topologii i lokalnych regułach może poprawić kompromis stabilność–plastyczność–pojemność–regeneracja–koszt.
- Ocena formalizmu i propozycja P0: [docs/formalization-review-2026-12-23.md](formalization-review-2026-12-23.md).
- **Aktualizacja v0.2:** [docs/research-update-v0.2.md](research-update-v0.2.md); wstępny przegląd literatury i P1: [docs/literature-review-v0.2-2026-12-23.md](literature-review-v0.2-2026-12-23.md).
- **A16 (odczyt B vs C):** [docs/research-update-a16.md](research-update-a16.md).
- **DS-000 (2026-12-25):** [docs/DS-000-synchronization.md](DS-000-synchronization.md) — D1–D4, P2–P6.
- **DS-001 (2026-12-25):** [docs/DS-001.md](DS-001.md) — P5: correctness vs propagation fitness. Nie wybrano mechanizmu.
- **DS-002 / SPCMN v0.3 (2026-12-25):** [docs/DS-002-v0.3-synchronization.md](DS-002-v0.3-synchronization.md) — D5–D15.
- Biblioteka: [literature/library/index.md](../literature/library/index.md) — 29 prac, 6 tematów, 17 ★ (Zotero 11 + JSON/BibTeX).
- Opiekun: masz go — uzupełnij [admin/supervisor.md](../admin/supervisor.md).
- Narzędzia: [docs/ai-research-toolkit.md](ai-research-toolkit.md) — uruchom bash scripts/phd-research --help.

> **Historyczne:** sekcje poniżej pochodzą z wcześniejszej ramy (przed research context v2, 23.12.2026). Aktualny kontekst: [research-context-v2.md](research-context-v2.md); bieżący problem P0: [formalization-review-2026-12-23.md](formalization-review-2026-12-23.md).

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
