# Biology 3.0: the plan

Biology 3.0 is a handbook of all of biology, from the first look at a living thing at school to the research of December 2026. It is written by humans' rules for human readers: plain words, small steps, many pictures, and a reason for every fact. A learner can go the whole way with it, alone and with others who learn. It is the sibling of Math 3.0 and Physics 3.0. Math 3.0 gives the mathematics, Physics 3.0 gives the physics, Biology 3.0 gives the living world, and the three link to each other.

Biology is hard to learn for one main reason: there are too many names and too few pictures of how things work. This handbook turns that around. The reader sees a thing first, then learns how it works, then gets its name. Every main claim comes with the evidence for it. Every process is drawn step by step. Every model is a Go program that the reader can run and change. Every number is checked by the build. The mathematics of the models is checked in Lean where Lean can check it.

The map has 260 volumes and about 97,800 pages of budget on 15 shelves: 27 school volumes from age 5 to 18, 57 undergraduate volumes, 64 graduate volumes and 112 research volumes. The list of all volumes is [roadmap/volumes.md](roadmap/volumes.md). The plan of each volume is in its shelf file.

## The files of this plan

| File | What it decides |
| --- | --- |
| [00-README.md](00-README.md) | This file: the project in short, the decisions that all other files follow, the first weeks |
| [01-research-2026.md](01-research-2026.md) | The facts the plan stands on: open texts and their gaps, curricula, how people learn biology, Lean and formal methods, data and images, tools, safety and ethics, the state of biology in December 2026, the taxonomies of the field. The short guide; the nine parts are in [research/](research/1-open-texts.md) |
| [02-the-goal.md](02-the-goal.md) | The goal, the meaning of "all of biology", the levels of success, the non-goals, the signals that the plan is wrong |
| [roadmap/levels.md](roadmap/levels.md) | The reader, the six levels, the design for each level, what makes a volume good for self-study |
| [roadmap/README.md](roadmap/README.md) | Shelves, codes, the volume block, the rules for growing the map, the checks |
| [roadmap/volumes.md](roadmap/volumes.md) | The list of all 260 volumes, generated from `roadmap/tools/catalogue.txt` |
| [roadmap/S-school.md](roadmap/S-school.md) to [roadmap/X-frontiers.md](roadmap/X-frontiers.md) | The 15 shelf files: the plan of each volume |
| [roadmap/paths.md](roadmap/paths.md) | Reading paths for 29 kinds of reader |
| [roadmap/coverage.md](roadmap/coverage.md) | The subject areas of biology and the volumes that cover each, and the tree of life |
| [roadmap/graph.md](roadmap/graph.md) | The graph of prerequisites, the concept homes, the edges to Math 3.0 and Physics 3.0 |
| [roadmap/phases.md](roadmap/phases.md) | The order of writing, phase by phase |
| [40-the-chapter.md](40-the-chapter.md) | The chapter standard: the parts of a chapter, the name budget, the voice, the forms of the text |
| [41-experiments.md](41-experiments.md) | Home labs, fieldwork, data labs, safety, and what the handbook does not teach |
| [42-figures-and-code.md](42-figures-and-code.md) | The image system: plots, mechanisms, molecules, cells, bodies, trees, maps, photographs; and the simulations in Go |
| [43-lean.md](43-lean.md) | Lean in a biology handbook: what it checks, what it cannot check, the first theorems |
| [44-numbers-and-data.md](44-numbers-and-data.md) | Numbers with their organism and condition, names of genes and species, data sets and licences |
| [45-architecture.md](45-architecture.md) | The repositories, the toolchain, the build, the servers |
| [46-site.md](46-site.md) | The website |
| [47-languages.md](47-languages.md) | English and Vietnamese, the glossary of biology terms, the names of living things |
| [48-quality.md](48-quality.md) | The checks, the second reading, the list of biology faults, the definition of done |
| [49-milestones.md](49-milestones.md) | The first milestones with their issues, ready to create |
| [50-risks.md](50-risks.md) | Risks and the response to each |
| [51-open-questions.md](51-open-questions.md) | The decisions that are still open, with a recommendation for each |
| [roadmap/tools/](roadmap/tools/catalogue.py) | The master catalogue (`catalogue.txt`), its checks (`catalogue.py`) and the generator of the tables (`regen.py`) |

## The decisions

Each other file follows these. A change to one of them is a change to this file first. The letter K (for key decision) is used because it is not the letter of a shelf.

**K1. Four repositories, copied from Physics 3.0.** `tamnd/biology-handbook` holds the content and nothing else: the text, the translations, the registries, the references, the program of each figure, the Go simulations and the data scripts. `tamnd/biology-lean` holds the Lean source. `tamnd/biology-agent` holds the toolchain `bhb`, a copy of `phb` with the checks that biology needs. `tamnd/biology` holds the website. Work on Biology 3.0 never changes Math 3.0 or Physics 3.0. A fix that a sibling needs is ported by hand in its own pull request.

**K2. The reader.** The reader is a self-learner who learns in company (roadmap/levels.md). The school shelf takes a child with a parent, or an adult who starts again, from living things around us to ecology and evolution. The university volumes start at the end of school.

**K3. Shelves, levels and codes.** Fifteen shelves: S, F, M, C, G, D, B, P, A, N, H, E, L, T, X (roadmap/README.md). A code is the shelf letter and a number. The level is an attribute: elementary, middle, high, undergraduate (with `year` 1 to 4), graduate, research. In text that mixes the projects, a biology code is `biology:G2`, a physics code `physics3:B3` and a mathematics code `math3:N4`.

**K4. Titles and files.** A title is the plain name of the subject ("Cell Biology", "Vaccines", "The Origin of Life"). The folder of a volume is `content/<code>-<slug>/`. The files of a release are `<code>-<slug>-<version>.pdf` and `.epub`. The series title is "Biology 3.0".

**K5. See it, then how it works, then its name.** A section starts with a thing that the reader can see: a photograph, an experiment, a story of one animal or one patient. Then it explains the mechanism with pictures. The technical name comes last, when the reader needs it. Each level has a name budget: the largest number of new terms for each 1,000 words. `bhb check` counts them (40-the-chapter.md).

**K6. One concept, one home.** Each concept has one home section. `concepts/<shelf>.yaml` lists them. Three more registries hold the things of biology: `organisms.yaml` (each species with its scientific name, its common names and its taxonomy number), `molecules.yaml` (each gene, protein and small molecule with its approved symbol and its database entries), and `quantities.yaml` (each quantity with its symbol and unit).

**K7. Every main claim with its evidence.** Each main claim answers "How do we know?" with an `evidence` block: the question, the experiment or the observation, the control, the result, and what the result rules out. The reader repeats it at home, or analyses the published data, or reads the original figure redrawn from its data.

**K8. Every number has an organism and a condition.** A number in biology is true of something: a species, a cell type, a temperature. Each number is a value computed by the build, or a measured value with its source, its organism, its condition and its range. The build recomputes each computed number and fails if the text differs (44-numbers-and-data.md).

**K9. The scope of each statement is on the page.** Biology has few laws without exceptions. "In most bacteria", "in mammals", "in the fruit fly" are part of the statement. A sentence that says "all" or "never" needs a source that says so.

**K10. Evolution runs through every volume.** Each volume has at least one section that asks how the system evolved and how we know. The text never says that a structure exists "in order to" do something or that a species "wanted" to change (48-quality.md).

**K11. Lean checks mathematics, not life.** `biology-lean` builds on Mathlib. It checks the mathematics of the models: population genetics, enzyme kinetics, epidemics, population dynamics, trees, alignment algorithms, probability. The book never says that Lean checked biology. It says which mathematical step Lean checked, and which assumption the experiment must test (43-lean.md).

**K12. Many pictures, each one honest.** The target is one picture for each 300 to 500 words at university level and a picture on every page at school level. A picture is one of two things: a program that draws it, or a real photograph or micrograph with an open licence and a credit. No picture is made by an image generator, because such pictures show anatomy and molecules that do not exist. Each picture of a real thing has a scale (42-figures-and-code.md).

**K13. Processes are drawn in steps.** A process (cell division, an action potential, translation, a food web after a loss) is drawn as a strip of numbered panels, with the same colours and shapes for the same things in every volume. A shared library of parts draws them, so that a ribosome looks the same in S19, G2 and M12.

**K14. Simulations are Go.** Each simulation is a Go program in `sims/<code>/` with a test against a known result: an exact solution, a conserved quantity, a published number. It is compiled to WebAssembly for the site, where the reader moves the sliders.

**K15. Real data, kept and cited.** Each data set has a fetch script, a checksum, a licence and a citation in `data/<code>/`. Small extracts under 2 MB are in the repository. Data about people is used only as published totals or as open data sets that people agreed to share, and never in a way that could name a person.

**K16. Safety first, and no harm.** Each lab has a safety box. The home labs grow only yeast, plants, food microbes and, where the law allows it, slime mould from a supplier. They never grow microbes from the body, from soil or from surfaces. The handbook teaches how diseases work, and does not teach how to make, strengthen, collect or spread a pathogen or a toxin. The list of what is left out, and why, is in 41-experiments.md.

**K17. Not medical advice.** The health volumes explain how the body and medicines work and how evidence is judged. They do not tell a reader what to take or to stop. Each health chapter says when to see a doctor.

**K18. Life with respect.** The handbook uses animals in home labs only by watching them, for a short time and without harm. It names the people whose bodies, cells and data made the science, and says where science did harm: eugenics, trials without consent, cells taken without permission. It treats human variation with the facts of population genetics and with care in its words.

**K19. Math 3.0 and Physics 3.0 are the neighbours.** A biology volume names its direct prerequisites in Math 3.0 (`math3:`) and Physics 3.0 (`physics3:`), and links to the home of each result that it uses. F2, F3 and F8 teach the chemistry that biology needs. A plan for Chemistry 3.0 exists since December 2026; when its volumes are out, ours link to them (question Q15).

**K20. Plain English.** ASD-STE100 style: short sentences, one meaning for each word, the active voice. No em dash and no en dash. One paragraph is one line. No words of the banned list. The rules hold for the book, the docs, the issues and the pull requests.

**K21. Budgets are checked.** Each volume has a page budget in the catalogue and each chapter a budget in its plan. `bhb check` warns at 10 percent over and fails at 25 percent over. The budget of a volume is set again after its first chapter is built, because many pictures make more pages than a plan can guess.

**K22. Releases are regular.** A patch release goes out each time that a set of merged chapters gives the reader something new, at least once a week while chapters are being written. Each release has the PDF and the EPUB of every book that changed, in both languages. v1.0.0 comes when the ten first-year volumes are read by a second reader.

**K23. Builds on the servers.** No build on the Mac: Go tests, Lean, books and figures run on server1 to server4, Lean on server3 or server4. No rented hosts.

**K24. English and Vietnamese from the start.** English is the source text. Each chapter is written in English and in Vietnamese in the same pull request. A glossary fixes one Vietnamese word for each term and one common name for each living thing (47-languages.md).

**K25. Research is dated.** Each graduate and research volume has `state: YYYY-MM`, the month its survey of the literature was closed. The yearly review renews it. A claim that fails later is corrected in the next release, with a note.

## The phases

| Phase | Releases | Content |
| --- | --- | --- |
| 0. Tools | v0.1.0 to v0.4.0 | The four repositories; the biology checks of `bhb`; the picture library, Lean, the simulation harness and the data folders; one sample chapter end to end in English and Vietnamese |
| 1. Pilot | v0.5.0, v0.6.0 | C1 Cell Biology, then G1 Genetics |
| 2. First year | v0.7.0 to v0.14.0 | F2, F3, F1, F4, E1, A1, L5, F12, with the high school volumes beside them |
| 3. Review | v1.0.0 | A second reader for each of the ten first-year volumes; the first stable release |
| 4. Year two | v1.x, then v2.0.0 | The 13 year 2 volumes |
| 5. Year three | v2.x, then v3.0.0 | The 27 year 3 volumes |
| 6. Year four | v3.x, then v4.0.0 | The 7 year 4 volumes |
| 7. Graduate | v4.x, then v5.0.0 | The 64 graduate volumes |
| 8. Research | v5.x, then v6.0.0 | The 112 research volumes, with shelf X |
| S. School track | beside phases 2 to 8 | High school first (S16 to S25), then middle, then elementary, then the olympiad volumes S26 and S27 |

roadmap/phases.md gives the order inside each phase, and 49-milestones.md the first milestones.

## The first weeks

1. Create the four repositories from those of Physics 3.0, with the labels and milestones of 49-milestones.md, and copy this plan into `biology-handbook/docs/plan/`.
2. Add the biology checks to `bhb`: the name budget, the registries of organisms and molecules, the evidence blocks, the picture licences and scales, the safety list (v0.2.0).
3. Build the picture library: cells, organelles, membranes, DNA, proteins from their coordinates, bodies, trees and maps (v0.3.0). This is the largest new tool of the project and decides how the books look.
4. Write chapter 2 of C1, "Why cells are small", end to end: photographs, step pictures, a phone microscope lab, a diffusion simulation in Go, a Lean box, Vietnamese (v0.4.0). Read it as a learner would, fix what is wrong, then start the pilot.
