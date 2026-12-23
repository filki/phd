# AI i LLM w researchu — przegląd SOTA

**Stan kwerendy:** 2026-12-23. Dziedzina zmienia się bardzo szybko — każdą liczbę sprawdzaj w źródle. To notatka orientacyjna, nie publikacja.

## 1. W skrócie

- Najlepiej działają dziś zadania **retrieval-grounded i narzędziowe**: przegląd literatury z cytowaniami, streszczenia, kod analityczny, wsparcie projektowania eksperymentów.
- Autonomia end-to-end to wciąż demo, nie standard. The AI Scientist przeszedł przez **warsztat** ICLR (nie main track). Robin i Kosmos to wąskie wyniki z udziałem ludzi i laboratorium.
- Główny bottleneck to **weryfikacja**: halucynowane cytowania, zły benchmark, data leakage, pomieszane metryki, post-hoc selection bias.
- Dwa dobre punkty startu: [AI for Auto-Research: Roadmap & User Guide (2026)](https://arxiv.org/abs/2605.18661) oraz [Autonomous Research Agents: A Survey of AI Scientists and the Verification Gap (2026)](https://arxiv.org/abs/2608.05179). Konkluzja: asysta — tak; autonomiczna nauka — jeszcze nie.

## 2. Poziomy wykorzystania

| Poziom | Co robi | Przykłady |
|---|---|---|
| L1 — asystent | chat, rewrite, kod, tłumaczenie | ChatGPT, Claude, Copilot |
| L2 — deep research | planuje, przeszukuje sieć/publikacje, streszcza z cytowaniami | OpenAI/Gemini Deep Research, PaperQA2, OpenScholar |
| L3 — agent naukowy | narzędzia dziedzinowe, analiza danych, pętla eksperymentów | Co-Scientist, Kosmos, Robin, Biomni |
| L4 — AI scientist | hipoteza → kod → eksperyment → rysunki → manuskrypt → review | The AI Scientist v1/v2 |

## 3. Metody, które tworzą dziś SOTA

1. **RAG z groundingiem w źródłach** — model odpowiada, cytując konkretne fragmenty; kluczowe dla literatury ([PaperQA2](https://arxiv.org/abs/2409.13740), [OpenScholar](https://arxiv.org/abs/2411.14199)).
2. **Multi-agent generate → debate → evolve + turniej hipotez** — [Co-Scientist](https://arxiv.org/abs/2502.18864): wielu agentów generuje, krytykuje, rankinguje i ewoluuje hipotezy; skalowanie test-time compute poprawia jakość.
3. **Agentic tree search + experiment manager** — [The AI Scientist-v2](https://arxiv.org/abs/2504.08066): sam zarządza drzewem pomysłów i eksperymentów, bez zależności od ludzkiego szablonu kodu.
4. **Wspólny stan/world model między agentami** — [Kosmos](https://arxiv.org/abs/2511.02824): agent od analizy danych i agent od literatury wymieniają informacje przez strukturę; 200 rolloutów, do 12 h.
5. **Code-as-action + biblioteki narzędzi dziedzinowych** — [Biomni](https://pubmed.ncbi.nlm.nih.gov/40501924/), Claude Science, GPT-Rosalind: agent pisze i uruchamia kod, korzysta z baz, Jupytera i klastra.
6. **Lab-in-the-loop / robotyka** — [Coscientist](https://doi.org/10.1038/s41586-023-06792-0), [Robin](https://www.nature.com/articles/s41586-026-10652-y): planowanie eksperymentów sprzężone z labem.
7. **Automatyczny recenzent (ensemble / prompt area-chair)** — The AI Scientist: zbalansowana dokładność 69% w porównaniu do ludzkich recenzji (Nature 2026). Traktować jako sygnał, nie wyrocznię.
8. **Skalowanie test-time compute** — dłuższe rozumowanie i więcej prób dają poprawę, ale rosną koszt i ryzyko fałszywej pewności.

## 4. Systemy — punkty odniesienia

| System | Rok | Co pokazał | Ograniczenie |
|---|---|---|---|
| [The AI Scientist / Towards end-to-end automation of AI research](https://doi.org/10.1038/s41586-026-10265-5) | 2026 (Nature 651, 914–919); arXiv 2606.15497 | end-to-end AI/ML research; v2: 1 z 3 artykułów przekroczył próg na warsztacie ICLR 2025 (warsztat o acceptance 70%); auto-reviewer 69% balanced accuracy | warsztat, nie main track; tylko ML; błędy metodyczne |
| [Co-Scientist](https://arxiv.org/abs/2502.18864) | 2025 | multi-agent; walidacja in vitro kandydatów na leki dla AML | preprint; wąska walidacja |
| [Kosmos](https://arxiv.org/abs/2511.02824) | 2025 | do 12 h; 200 rolloutów; 42 tys. linii kodu; 1500 papierów; 79,4% zdań accurate; 7 odkryć, 4 nowe | preprint; zależny od danych i ekspertów |
| [Robin — A multi-agent system for automating scientific discovery](https://www.nature.com/articles/s41586-026-10652-y) | 2026 (Nature 655, 497–505) | znalazł ripasudil dla dry AMD; analiza RNA-seq; ABCA1 | wąski use case, human-in-the-loop |
| [Biomni](https://pubmed.ncbi.nlm.nih.gov/40501924/) | 2025 (bioRxiv) | general-purpose agent biomedyczny; dynamiczne workflow; szeroka generalizacja | preprint |
| [Coscientist](https://doi.org/10.1038/s41586-023-06792-0) | 2023 (Nature 624, 570–578) | autonomiczna chemia na robocie | wąski lab |
| [PaperQA2 — Language agents achieve superhuman synthesis of scientific knowledge](https://arxiv.org/abs/2409.13740) | 2024 | synteza literatury i wykrywanie sprzeczności; według autorów „superhuman” w ich ewaluacjach | eval autorów, preprint |
| [OpenScholar](https://arxiv.org/abs/2411.14199) | 2024 | ScholarQABench: 8B > GPT-4o o 5%, > PaperQA2 o 7% w correctness; cytowania na poziomie ekspertów | benchmark autorów |

W 2026 pojawiły się też komercyjne workbenche naukowe: [GPT-Rosalind](https://openai.com/sv-SE/index/introducing-gpt-rosalind/) (life sciences) i [Claude Science](https://www.anthropic.com/news/claude-science-ai-workbench) (PubMed, Jupyter, R, klaster). Są obiecujące, ale nie znalazłem niezależnej, porównawczej ewaluacji na poziomie AstaBench — traktuj jak narzędzie, nie dowód.

## 5. Benchmarki — ile brakuje do autonomii

| Benchmark | Co mierzy | Wynik z publikacji |
|---|---|---|
| [PaperBench (2025)](https://arxiv.org/abs/2504.01848) | odtworzenie 20 prac ICML 2024 od zera; 8 316 podzadań | najlepszy agent: 21,0% (Claude 3.5 Sonnet New + scaffold); nie przewyższa PhD |
| [MLE-bench (ICLR 2025)](https://arxiv.org/abs/2410.07095) | 75 zawodów Kaggle | o1-preview + AIDE: medal w 16,9% |
| [RE-Bench (2024)](https://arxiv.org/abs/2411.15114) | 7 środowisk R&D; 71 prób 61 ekspertów po 8 h | przy 2 h AI 4× lepsze; przy 8 h ludzie minimalnie ponad; przy 32 h ludzie 2× |
| [ScienceAgentBench (ICLR 2025)](https://arxiv.org/abs/2410.05080) | 102 zadania z 44 publikacji | najlepszy agent 32,4%; z wiedzą ekspercką 34,3%; o1-preview+self-debug 42,2% przy >10× koszcie |
| [MLGym (2025)](https://arxiv.org/abs/2502.14499) | 13 otwartych zadań ML | modele poprawiają głównie hiperparametry; brak nowych hipotez/architektur |
| [AstaBench (ICLR 2026)](https://arxiv.org/abs/2510.21652) | 2400+ problemów, 57 agentów w 22 klasach | „AI remains far from solving the challenge of science research assistance” |
| [AutoResearchBench (2026)](https://arxiv.org/abs/2604.25256) | deep/wide discovery literatury | 9,39% accuracy / 9,31% IoU |
| [DISCERN (2026)](https://arxiv.org/abs/2609.33357) | 203 zadania life science, 3 poziomy | perfect: L1 60,8%, L2 34,2%, L3 0,6% |
| [TwinLab-Bench (2026)](https://arxiv.org/abs/2611.26248) | 52 zadania samodzielnie zaprojektowanych eksperymentów | wciąż trudne dla frontierowych modeli |
| [DeepResearch Bench (2025)](https://arxiv.org/abs/2506.11763) | 100 zadań PhD-level w 22 dziedzinach | benchmark jakości raportu i cytowań |

Uwaga: benchmarki starzeją się szybko. Powyższe liczby to wyniki z publikacji, nie aktualny leaderboard.

## 6. Co działa, a co nie

- **Działa**: retrieval-grounded synteza literatury, streszczenia, pisanie kodu analitycznego, uruchamianie eksperymentów, szkice/redakcja manuskryptu, porównywanie metod, emulacja recenzenta.
- **Nie działa lub jest ryzykowne**: ocena nowości, długi autonomiczny research, wybór właściwego benchmarku, kontrola wycieku danych, poprawne metryki, wnioskowanie z niepełnych wyników.
- [AI for Auto-Research (2026)](https://arxiv.org/abs/2605.18661): AI jest świetne w zadaniach strukturalnych, retrieval-grounded i narzędziowych; jest kruche w nowych pomysłach, eksperymentach na poziomie researchu i osądzie naukowym.
- [The More You Automate, the Less You See (PNAS 2026)](https://arxiv.org/abs/2509.08713): cztery tryby awarii — zły wybór benchmarku, data leakage, mylenie metryk, post-hoc selection bias. Konieczne logi i kod, nie tylko końcowy paper.
- [Verification gap survey (2026)](https://arxiv.org/abs/2608.05179): 83% z 24 działających systemów udostępnia kod, ale tylko 38% seedów/trace’ów i 38% metod weryfikacji nowości; żaden system nie pokazał zewnętrznie walidowanego oracle’a w pętli.
- [DISCERN (2026)](https://arxiv.org/abs/2609.33357): nawet dobre wyniki na niższych poziomach nie przekładają się na poziom hipotez (0,6% perfect).
- [AutoResearchBench (2026)](https://arxiv.org/abs/2604.25256): wyszukiwanie literatury przez agentów jest nadal bardzo trudne (wyniki ~9%).

## 7. Praktyczny stack dla tego doktoratu

1. **Literatura**: arXiv API + Semantic Scholar/OpenAlex do odkrywania; PaperQA2 na własnej bibliotece PDF z odpowiedziami i cytowaniami; Elicit/Consensus/Deep Research tylko do rozpoznania. Każdą tezę otwieram w źródle.
2. **Notatki**: literature/notes/_TEMPLATE.md; pytanie, metoda, wynik, ograniczenia, relevance.
3. **Hipotezy**: schemat Co-Scientist (generate → debate → evolve); zapisuj 5–10 hipotez i kryteria falsyfikacji; decyzję o nowości podejmuje człowiek.
4. **Eksperymenty**: agent kodujący (Claude Code/Codex/OpenHands) + testy + seed + git; najpierw odtworzenie baseline’u; protokół w experiments/README.md.
5. **Pisanie**: zleć strukturę/redakcję, nie wyniki; każdy cytat weryfikuj w DOI/arXiv; przestrzegaj polityki uczelni/czasopisma wobec AI.
6. **Integralność**: pełny trace/logi, kod, seed; nie wrzucaj nieopublikowanych danych do zamkniętych usług bez zgody; AI nie jest autorem.

**Zasady:** żadnego cytatu bez otwarcia pracy; żadnej liczby bez źródła; żadnego wyniku bez testu; AI-use zgodnie z polityką uczelni.

## 8. Gdzie może być naukowy wkład (opcjonalnie)

- Audyt i weryfikacja twierdzeń agentów naukowych: claim → evidence → kod → metryka; benchmark na uczciwe null-results.
- Automatyzacja reprodukcji wyników z papers (np. world models) i mierzenie, ile twierdzeń naprawdę się broni.
- Wątek metodologiczny do doktoratu: „gdzie AI przyspiesza naukę, a gdzie tworzy iluzję postępu”.

## 9. Kluczowe lektury

- [AI for Auto-Research: Roadmap & User Guide (2026)](https://arxiv.org/abs/2605.18661)
- [Autonomous Research Agents: A Survey of AI Scientists and the Verification Gap (2026)](https://arxiv.org/abs/2608.05179)
- [A Survey of AI Scientists (2025)](https://arxiv.org/abs/2510.23045)
- [From AI for Science to Agentic Science (2025)](https://arxiv.org/abs/2508.14111)
- [Deep Research: A Survey of Autonomous Research Agents (2025)](https://arxiv.org/abs/2508.12752)
- [From Automation to Autonomy: LLMs in Scientific Discovery (2025)](https://arxiv.org/abs/2505.13259)
- [The Hitchhiker’s Guide to Autonomous Research: A Survey of Scientific Agents (TPAMI 2026)](https://ieeexplore.ieee.org/abstract/document/11644098)
- [Toward autonomous science with agentic artificial intelligence (Cell 2026)](https://www.cell.com/cell/fulltext/S0092-8674(26)01063-9)
- [Toward end-to-end automation of AI research (Nature 2026)](https://doi.org/10.1038/s41586-026-10265-5)
- [Update: AstaBench (2026)](https://allenai.org/blog/astabench-update-spring-2026)
