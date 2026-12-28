# Biology 3.0

Biology 3.0 is an open handbook of all of biology. It starts with the living things around us at school and goes as far as current research. You see a thing first, then learn how it works, and then get its name. Every main claim comes with its evidence: a lab that you do at home, or published data that you analyse. Every process is drawn step by step, every model is a Go program that you can run and change, and the mathematics of the models is checked by the Lean proof assistant where Lean can state it. The handbook is written in English and Vietnamese from the start.

Biology 3.0 is the sibling of Math 3.0 (https://math3.tamnd.com) and Physics 3.0 (https://physics3.tamnd.com). A biology volume names the mathematics and physics volumes that it needs, and does not teach them again.

This repository holds the content: the text of each volume in English and Vietnamese, the registries of concepts, organisms, molecules and quantities, the references, the program behind each figure, the credits of each photograph, the Go simulations, the data scripts and the plan. The tools that check and build the books live in tamnd/biology-agent.

## State

The project started in December 2026. Six volumes have all their chapters, in English and Vietnamese: C1, G1, F1, F2, F3 and F4. Each release has their PDF and EPUB files. They are drafts, because no second reader has read them yet. The milestones on GitHub show what is done and what comes next.

## Who it is for

The handbook is written for self-learners. Each volume is complete enough to learn from by yourself: whatever a volume uses is either in it or in a volume that it names as a prerequisite. You need no background in biology to start. Each section begins with something that you can see, such as a photograph, an experiment, or the story of one animal. New names come late and in small numbers, and the build counts them.

Learning goes further when it is shared. Each chapter ends with "Talk about it": questions to discuss with a friend or a study group, and one thing to show someone.

Start with the school shelf and you learn school biology as one connected story, from the living things around you to ecology and evolution. The first-year volumes give the core of a biology degree. After that, the handbook leads into graduate study and then to open questions.

## Shelves and levels

The handbook has 15 shelves. A volume has a code: the letter of its shelf and a number, as `C1`. In text that mixes the three projects, a biology code is `biology:C1`, a physics code is `physics3:M1` and a mathematics code is `math3:N1`.

| Letter | Shelf | Subject |
| --- | --- | --- |
| S | School biology | Living things, the body, cells, heredity, ecosystems, evolution, health, experiments, olympiad biology |
| F | Foundations and methods | Numbers, chemistry, statistics, mathematical models, programming, laboratory methods, imaging, machine learning, history, philosophy, ethics, teaching |
| M | Molecules of life | Proteins, enzymes, metabolism, structures, folding, lipids and glycans, molecular machines, design, natural products |
| C | Cells | Cell structure, membranes, signals, skeleton, division, organelles, death, quality control, movement |
| G | Genes and genomes | Heredity, DNA and RNA, gene regulation, chromatin, genomes, bioinformatics, complex traits, genome editing |
| D | Development, reproduction and ageing | From egg to body, stem cells, pattern and form, reproduction, regeneration, ageing |
| B | Microbes and viruses | Bacteria, archaea, protists, parasites, viruses, phages, microbiomes, resistance |
| P | Plants, algae and fungi | Plant structure, physiology and diversity, algae, fungi, crops, photosynthesis, symbiosis |
| A | Animals and physiology | Animal diversity, anatomy, physiology, hormones, movement, insects, vertebrates, zoology |
| N | Nervous systems and behaviour | Neurons, circuits, senses, computation, behaviour, memory, sleep, disease of the brain, consciousness |
| H | Health, immunity and disease | Immunity, infection, cancer, pathology, pharmacology, vaccines, epidemiology, nutrition, evidence |
| E | Evolution and the history of life | Selection, population genetics, phylogeny, the fossil record, speciation, origins, human evolution |
| L | Ecology and the living Earth | Populations, communities, ecosystems, oceans, soils, conservation, global change, field methods |
| T | Systems and synthetic biology | Networks, circuits, noise, metabolic models, synthetic genomes, engineered tissues |
| X | Frontiers | Life elsewhere, the virtual cell, one health, the living planet, biosecurity, bioelectricity, AI, open problems |

Each volume also has a level, which says who the reader is at the start: elementary, middle, high, undergraduate, graduate or research. The levels are those of Math 3.0 and Physics 3.0, so that you can read the three series side by side.

The roadmap lists all 260 planned volumes with their prerequisites: 27 school volumes, 57 undergraduate volumes, 64 graduate volumes and 112 research volumes. See `roadmap.yaml` and `docs/roadmap.md`.

## The first volumes

Chapter 2 of C1, "Why cells are small", is the sample chapter. It tests the whole pipeline. C1 is the pilot, and the core of the first year of university follows.

| Code | Title | State |
| --- | --- | --- |
| C1 | Cell Biology | draft, all 16 chapters |
| G1 | Genetics | draft, all 16 chapters |
| F2 | Chemistry for Biology | draft, all 16 chapters |
| F3 | Organic Chemistry for Biology | draft, all 16 chapters |
| F1 | Biology by the Numbers | draft, all 16 chapters |
| F4 | Experiments and Statistics | draft, all 16 chapters |
| E1 | Evolution | planned |
| A1 | Animal Diversity | planned |
| L5 | Field Biology | planned |
| F12 | Everyday Biology | planned |

## The four repositories

| Repository | What it holds |
| --- | --- |
| tamnd/biology-handbook | This repository: the content only |
| tamnd/biology-agent | All the tools: the builder `bhb`, the figure package, the LaTeX, EPUB and web templates, and the checks of names, numbers, evidence and safety |
| tamnd/biology-lean | The Lean 4 source, on Mathlib, with one declaration for each mathematical statement that the book ties to Lean |
| tamnd/biology | The website, generated from the same source as the PDF and the EPUB |

All four repositories are public, and issues are open in each of them. If you find an error, an unsafe step in a lab, or a sentence that you had to read three times, open an issue here. Questions about the tools go to biology-agent, and questions about the Lean code go to biology-lean.

The file `EDITION` pins one release of biology-agent, one commit of biology-lean, and one commit each of math3-handbook and physics3-handbook, so that each release of the books can be built again exactly. The handbook keeps a copy of the Lean export `book.json` in `lean/`, so you do not need Lean to check or build the books.

## What the handbook does not do

- It is not medical advice. The health volumes explain how the body and medicines work and how evidence is judged. They do not tell you what to take or to stop.
- It does not teach how to make, strengthen, collect or spread a pathogen or a toxin.
- It does not use pictures from image generators. Each picture is drawn by a program in `figs/`, or is a real photograph with an open licence and a credit.
- It does not say that Lean checked biology. Lean checks the mathematics of a model. Experiments test the model.

## Check and build

The builder `bhb` comes from tamnd/biology-agent. Run the release that `agent_version` of `EDITION` names, with Python 3.14 and `uv`. `uvx` keeps one environment for each release:

```sh
bhb() { uvx -q --python 3.14 --from "git+https://github.com/tamnd/biology-agent@$(sed -n 's/^agent_version: *\([^ #]*\).*/\1/p' "$(git rev-parse --show-toplevel)/EDITION")" bhb "$@"; }
```

Then, in the root of a checkout of this repository:

```sh
bhb check                  # all checks: structure, labels, concepts, style, budgets, Lean ties
bhb build C1               # the PDF and the EPUB of one volume
bhb build --all --draft    # a draft of every volume
```

The PDF needs Tectonic and the web pages need pandoc. `scripts/ci.sh` runs the same steps that the CI runs, with the checks of the roadmap.

## Repository layout

| Path | What it holds |
| --- | --- |
| `content/` | `series.yaml` and one folder for each volume, as `content/C1-cell-biology/` |
| `i18n/` | The languages, the Vietnamese text and the glossary of biology terms |
| `figs/<code>/` | One small program for each figure |
| `images/<code>/` | Photographs and micrographs, each with its credit, licence and scale |
| `sims/<code>/` | The Go simulations, each with a test |
| `data/<code>/` | The fetch script, checksums, licence, citation and extract of each data set |
| `examples/<code>/` | Code that the text prints as listings, with tests |
| `concepts/` | The concept registry: one home for each concept |
| `organisms.yaml`, `molecules.yaml`, `quantities.yaml`, `numbers.yaml` | The registries of species, molecules, quantities and measured numbers |
| `refs/` | One file for each work cited |
| `style/` | The banned list of the writing standard |
| `roadmap.yaml` | The catalogue of all volumes |
| `docs/` | The docs for writers and the plan |

## Write for Biology 3.0

Read `CONTRIBUTING.md` first. It has the writing rules in short, the steps of a pull request and the checks, and it points to the full rules in `docs/`.

## Licenses

The text of the handbook is licensed under the Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International license (CC BY-NC-SA 4.0): see `LICENSE`. The figure programs in `figs/`, the simulations in `sims/`, the code examples in `examples/` and the scripts are licensed under the MIT license: see `LICENSE-CODE`.

Copyright 2026 Duc-Tam Nguyen.
