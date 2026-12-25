# Reading list

> Posegregowana biblioteka 29 prac (6 tematów, 17 ★): [literature/library/index.md](library/index.md). JSON: library/references.json · Zotero 11: kolekcja o tytule doktoratu.

Stan: 2026-12-23. Odhaczaj [x]; notatki → literature/notes/.

## Minimum na start (w tej kolejności)

- [ ] [DIAMOND — Diffusion for World Modeling: Visual Details Matter in Atari (NeurIPS 2024)](https://arxiv.org/abs/2405.12399) — pixel-space diffusion world model; 1.46 mean HNS na Atari 100k; 3 kroki denoizowania.
- [ ] [DreamerV3 — Mastering Diverse Domains through World Models (2023)](https://arxiv.org/abs/2301.04104) — dojrzały RSSM; jedna konfiguracja, 150+ zadań; diament w Minecrafcie.
- [ ] [Training Agents Inside of Scalable World Models — Dreamer 4 (2025)](https://arxiv.org/abs/2509.24527) — tokenizer + shortcut forcing + transformer; real-time na 1 GPU.
- [ ] [PlaNet — Learning Latent Dynamics for Planning from Pixels (ICML 2019)](https://arxiv.org/abs/1811.04551) — źródło RSSM.
- [ ] [FluidWorld (2026)](https://arxiv.org/abs/2603.21315) — world model na reakcji-dyfuzji; raportuje „autopoietic self-repair” po korupcji.
- [ ] [SmallWorlds (2025)](https://arxiv.org/abs/2511.23465) — benchmark porównujący RSSM, transformer, dyfuzję i Neural ODE.
- [ ] [Improving Weak World Models Behind Strong Agents in Atari Pong (2026)](https://arxiv.org/abs/2607.15142) — krytyka: wysoki wynik agenta nie znaczy dobry model świata.

## Wątek: self-repair i priony

- [ ] [Prion-ViT (2024)](https://arxiv.org/abs/2411.05836) — prion-inspired persistent memory w ViT; bez naprawy uszkodzeń.
- [ ] [Weight Space Misfolding (2026)](https://arxiv.org/abs/2612.17230) — analogia prionowa do edycji wag; samopropagacja niepokazana.
- [ ] [Recursive World-Model Self-Repair in PDDL Domains (NeurIPS 2026)](https://neurips.cc/virtual/2026/loc/sydney/161928) — symboliczny model świata naprawiany przez verifier.
- [ ] [Astromorphic Self-Repair of Neuromorphic Hardware Systems (2022)](https://arxiv.org/abs/2209.07428) — astrocyte-modulated STDP i naprawa połączeń w SNN.
- [ ] [The World Model Remembers, the Actor Forgets (2026)](https://arxiv.org/abs/2607.19749) — world model pamięta stare zadania; „dream rehearsal” odbudowuje umiejętności.
- [ ] [WorldCache (ICML 2026)](https://arxiv.org/abs/2603.06331) — przyspieszanie dyfuzyjnych world modeli.
- [ ] [Composition of Memory Experts for Diffusion World Models (2026)](https://arxiv.org/abs/2605.18813) — pamięć długiego horyzontu.
- [ ] [Functional prion-like proteins in memory](https://cshperspectives.cshlp.org/content/8/4/a021774.full) — biologia pamięci: CPEB/Orb2.
- [ ] [Connectome-based biophysical models of pathological protein spreading](https://pubmed.ncbi.nlm.nih.gov/39836660/) — modele rozprzestrzeniania prionów w sieci mózgu.

## Kanon / kontekst (później)

- [ ] [World Models (2018)](https://arxiv.org/abs/1803.10122)
- [ ] [Dreamer — Dream to Control (ICLR 2020)](https://arxiv.org/abs/1912.01603)
- [ ] [DreamerV2 (ICLR 2021)](https://arxiv.org/abs/2010.02193)
- [ ] [IRIS (ICLR 2023)](https://arxiv.org/abs/2209.00588)
- [ ] [STORM (2023)](https://arxiv.org/abs/2310.09615)
- [ ] [TWISTER (ICLR 2025)](https://arxiv.org/abs/2503.04416)
- [ ] [Simulus (2025)](https://arxiv.org/abs/2502.11537)
- [ ] [GameNGen (ICLR 2025)](https://arxiv.org/abs/2408.14837)
- [ ] [Diffusion Forcing (2024)](https://arxiv.org/abs/2407.01392)
- [ ] [Shortcut Models (ICLR 2025 oral)](https://arxiv.org/abs/2410.12557)
- [ ] [Genie (ICML 2024)](https://arxiv.org/abs/2402.15391)
- [ ] [What Do World Models Learn in RL? (2026)](https://arxiv.org/abs/2603.21546)
- [ ] [A Comprehensive Survey on World Models for Embodied AI (2025)](https://arxiv.org/abs/2510.16732)
- [ ] [From Generation to Simulation (2026)](https://arxiv.org/abs/2608.23070)

## AI i LLM do researchu (wątek poboczny, dodano 23.12.2026)

Pełna notatka: [literature/ai-for-research-state-of-art.md](ai-for-research-state-of-art.md).

- [ ] [AI for Auto-Research: Roadmap & User Guide (2026)](https://arxiv.org/abs/2605.18661)
- [ ] [Autonomous Research Agents: A Survey of AI Scientists and the Verification Gap (2026)](https://arxiv.org/abs/2608.05179)
- [ ] [A Survey of AI Scientists (2025)](https://arxiv.org/abs/2510.23045)
- [ ] [The AI Scientist — Nature 2026](https://doi.org/10.1038/s41586-026-10265-5) / [arXiv 2606.15497](https://arxiv.org/abs/2606.15497)
- [ ] [The AI Scientist-v2 (2025)](https://arxiv.org/abs/2504.08066)
- [ ] [Co-Scientist (2025)](https://arxiv.org/abs/2502.18864)
- [ ] [Kosmos (2025)](https://arxiv.org/abs/2511.02824)
- [ ] [Robin — Nature 2026](https://www.nature.com/articles/s41586-026-10652-y)
- [ ] [PaperBench (2025)](https://arxiv.org/abs/2504.01848)
- [ ] [AstaBench (ICLR 2026)](https://arxiv.org/abs/2510.21652)
- [ ] [The More You Automate, the Less You See (2025/PNAS 2026)](https://arxiv.org/abs/2509.08713)
- [ ] [PaperQA2 (2024)](https://arxiv.org/abs/2409.13740)
- [ ] [OpenScholar (2024)](https://arxiv.org/abs/2411.14199)
- [ ] [ScienceAgentBench (ICLR 2025)](https://arxiv.org/abs/2410.05080)
- [ ] [MLE-bench (ICLR 2025)](https://arxiv.org/abs/2410.07095)
- [ ] [RE-Bench (2024)](https://arxiv.org/abs/2411.15114)
- [ ] [MLGym (2025)](https://arxiv.org/abs/2502.14499)
- [ ] [DeepResearch Bench (2025)](https://arxiv.org/abs/2506.11763)
- [ ] [AutoResearchBench (2026)](https://arxiv.org/abs/2604.25256)
- [ ] [DISCERN (2026)](https://arxiv.org/abs/2609.33357)
- [ ] [TwinLab-Bench (2026)](https://arxiv.org/abs/2611.26248)

## Uwaga o źródłach

Linki sprawdzone 21–23.12.2026 (arXiv API / abstrakty). Większość to preprinty;
przed cytowaniem sprawdź wersję i venue. Nie przepisuj liczb z pamięci.


## DS-001 — propagation fitness, consensus i selection (2026-12-25)

Analiza: [docs/DS-001.md](../docs/DS-001.md). Nowe referencje: [literature/library/ds001-references.md](library/ds001-references.md) (13 DOI-verified + 2 unverified).
