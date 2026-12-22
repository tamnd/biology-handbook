# 01. Research: biology texts, teaching, tools and the state of biology in December 2026

This file is the short guide to the facts under the Biology 3.0 plan. The facts themselves, with their sources, are in nine parts in the folder `research/`. Each part ends with its sources and with a list of claims that we could not confirm. A number from a part goes into a volume only after the chapter writer opens the source again.

Research date: 22 December 2026.

## The parts

| Part | What it holds | Files of the plan that use it |
| --- | --- | --- |
| [1. Open texts](research/1-open-texts.md) | The open biology books and sites, their licences, and what they lack for a person who learns alone. The Vietnamese resources | 02, 40, 48 |
| [2. Curricula](research/2-curricula.md) | NGSS, the Vietnamese programme, AP, IB, A level, the International Biology Olympiad, the core of a biology degree, a coverage checklist | roadmap/S-school.md, roadmap/coverage.md |
| [3. How people learn biology](research/3-education-research.md) | The wrong ideas by subject, the tests that measure them, figures and animation, terms and memory, home labs, belief and ethics, 25 design rules | 40, 42, roadmap/levels.md |
| [4. Biology in Lean](research/4-lean.md) | The libraries, the projects on biology, work in other provers, 119 candidate theorems, the design of the repository | 43 |
| [5. Data, numbers and images](research/5-data-and-images.md) | The databases and their terms, the numbers of biology, the sources of names, the images that we may use, the programs that draw biology | 42, 44 |
| [6. Tools, home labs and safety](research/6-tools-labs-safety.md) | Go for biology, simulation methods, what a learner can measure at home, safety guidance, ethics, a content policy, 50 labs | 41, 42 |
| [7. Molecules, cells, genomes and medicine](research/7-state-molecules-medicine.md) | The state of the field, 40 open problems, claims that were retracted or weakened | Shelves M, C, G, D, B, H, N, T |
| [8. Evolution, organisms and ecology](research/8-state-evolution-ecology.md) | The state of the field, 40 open problems, claims that were retracted or weakened | Shelves E, A, P, N, L, X |
| [9. What is all of biology](research/9-taxonomies.md) | The lists of subjects of bioRxiv, ANZSRC, ERC and others, the groups of living things with counts, scales, borders, gaps | roadmap/coverage.md, roadmap/README.md |

## What we found, in short

**1. No open text does the whole job.** We looked at the main open books and sites. None gives, in one place, solutions for every problem, home labs, real data files, simulations with their code and mathematics where biology needs it. None runs from age 5 to research. The licences of the large projects became stricter by 2026, so our own text, figures and problems are safer than adapted ones (part 1).

**2. The school programmes agree on the core.** Cells, inheritance, evolution, ecosystems and the human body are in all of them. They differ in order, in the amount of chemistry and in how much practical work they ask for. The checklist at the end of part 2 is the test for the school shelf (part 2).

**3. Three habits of thought stand behind many wrong ideas.** Learners explain by purpose, they believe in a fixed inner essence of a kind, and they take the human as the model. In one study of 137 undergraduates, 93% of the biology majors agreed with at least one of six wrong statements. Children of 5 to 8 learned natural selection from a picture book about a population, and kept it for three months. So the handbook names the habits early, marks them with icons, and starts evolution in elementary school (part 3).

**4. Lean covers the mathematics of biology, and hardly anyone has done it.** Several small projects exist, mostly on population genetics. We list 119 candidate theorems: 50 easy, 49 medium, 17 hard and 3 not possible today. These levels are our estimates. A proof says that a model leads to a result. It never says that the model describes life (part 4).

**5. There is no "CODATA of biology".** No body publishes agreed values for biology as CODATA does for physics. A number depends on the organism, the cell and the conditions. So each number in the handbook has its organism, condition, range, source and date (part 5).

**6. Many good images are open, but each one has its own terms.** Large archives of structures, cells and organisms allow reuse, some with conditions. The handbook draws its own figures with programs, and records the source and the licence of each photograph and data set (part 5).

**7. Go has little for biology.** We found no Go library that is ready for stochastic kinetics, population genetics or molecular dynamics. The handbook writes its own small packages in `sims/lib` and tests them against known results (part 6).

**8. A learner can measure a lot at home with cheap and safe things.** Part 6 lists 50 labs. The plan sorts them by kit and by hazard class, and says what the handbook never asks a reader to do ([41-experiments.md](41-experiments.md)).

**9. The subject moves fast, and some famous claims failed.** Parts 7 and 8 hold 80 open problems and long lists of claims that were retracted, weakened or are in dispute. A volume checks these lists before it uses a result. A preprint, a press release and a news report have a label.

**10. All 27 subjects of bioRxiv have a home on the map, and so do the large groups of living things.** The secondary lists show thinner places. Two are large enough for a new graduate volume: fungi and marine life. The others become named chapters ([roadmap/coverage.md](roadmap/coverage.md), question Q14 in [51-open-questions.md](51-open-questions.md)).

## Corrections made after the parts were written

| Subject | Correction |
| --- | --- |
| *Sukunaarchaeum* | It was a preprint. A peer-reviewed paper came out in Current Biology in October 2026 |
| Models that predict the response of a cell | Ahlmann-Eltze and co-workers (2025) found no gain over simple baselines. Miller and co-workers (Nature Biotechnology, October 2026) found a gain when the scores are calibrated. Read the two together |
| Simulation of a whole minimal cell (Thornburg and co-workers, 2026) | The paper has an erratum. Use the corrected numbers |
| Names of the virus realms | The 2026 list has ten realms. Monodnaviria is now Floreoviria, and most textbooks still have the older names |
| Codes of the candidate theorems | They are Th1 to Th119. An earlier draft wrote B1 to B119, which looks like the code of a volume |
| Codes of protein structures | Some codes from memory pointed to another structure (4UV3, 6VKJ, 9D6J). Open the entry before you use a code |

## How to use the unconfirmed claims

Each part has the heading "Not confirmed in this section". An item on that list does not go into a volume as a fact. The chapter writer has three choices: find the primary source, leave the item out, or print it with the words that show its state. The reviewer of a chapter checks the text against these lists ([48-quality.md](48-quality.md)).
