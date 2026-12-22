# The roadmap

This folder is the map of Biology 3.0: every volume that the handbook needs, from living things around us at school to the research of December 2026. Each volume is one block of data plus a short plan, so that a script can build the full list, check the graph of prerequisites, and check that the research volumes cover every subject area of biology. A new volume is one new block. The rules are those of the roadmap of Physics 3.0, with the changes that biology needs: the field `physics3` for prerequisites in physics, the field `fields` for the subject areas, the tree of life as a second coverage list, a list of planned pictures in each block, and the rule that evidence comes with each claim.

The map has 260 volumes and 97,800 pages of budget: 8 elementary, 7 middle, 12 high, 57 undergraduate, 64 graduate and 112 research volumes (volumes.md).

## The files

| File | What it holds |
| --- | --- |
| [README.md](README.md) | This file: shelves, codes, the volume block, the rules for growing the map, the checks |
| [levels.md](levels.md) | The reader and the six levels: the voice, the size, the pictures, the hands-on work and the Lean target at each level |
| [volumes.md](volumes.md) | The clean list of all volumes, by level, generated from the catalogue |
| [S-school.md](S-school.md) | Shelf S: school biology, elementary to high school, with the olympiad volumes |
| [F-foundations.md](F-foundations.md) | Shelf F: numbers, chemistry, statistics, models, programming, laboratory methods, history, philosophy, ethics, teaching |
| [M-molecules.md](M-molecules.md) | Shelf M: proteins, enzymes, metabolism, structure, design |
| [C-cells.md](C-cells.md) | Shelf C: the cell and its parts, signals, division, death |
| [G-genomes.md](G-genomes.md) | Shelf G: genetics, molecular biology, genomes, regulation, editing |
| [D-development.md](D-development.md) | Shelf D: from egg to body, stem cells, reproduction, ageing |
| [B-microbes.md](B-microbes.md) | Shelf B: bacteria, archaea, protists, viruses |
| [P-plants-fungi.md](P-plants-fungi.md) | Shelf P: plants, algae, fungi, crops |
| [A-animals.md](A-animals.md) | Shelf A: animal diversity, anatomy, physiology |
| [N-nervous-systems.md](N-nervous-systems.md) | Shelf N: neurons, circuits, senses, behaviour, mind |
| [H-health.md](H-health.md) | Shelf H: immunity, infection, disease, medicines, public health |
| [E-evolution.md](E-evolution.md) | Shelf E: evolution, phylogeny, the history of life, human origins |
| [L-ecology.md](L-ecology.md) | Shelf L: populations, ecosystems, oceans, conservation, global change |
| [T-systems-synthetic.md](T-systems-synthetic.md) | Shelf T: systems biology, synthetic biology, bioengineering |
| [X-frontiers.md](X-frontiers.md) | Shelf X: research programs that join two or more shelves |
| [paths.md](paths.md) | Reading paths: the school path, the undergraduate core, and paths to each research field |
| [coverage.md](coverage.md) | The subject areas of biology and the branches of the tree of life, with the volumes that cover each one |
| [graph.md](graph.md) | The graph of prerequisites, the homes of shared concepts, the edges to Math 3.0 and Physics 3.0 |
| [phases.md](phases.md) | The order of writing |
| [tools/catalogue.txt](tools/catalogue.txt) | The master catalogue: one line per volume |
| [tools/catalogue.py](tools/catalogue.py) | The checks and the generators of the tables, the prototype of `bhb roadmap check` |
| [tools/regen.py](tools/regen.py) | Rewrites `volumes.md` and the generated blocks of the other files; `--check` fails if one is stale |

## Shelves

| Shelf | Letter | Subject | Levels | Volumes |
| --- | --- | --- | --- | --- |
| School biology | S | Living things, the body, cells, heredity, ecosystems, evolution, health, experiments, olympiad biology | elementary, middle, high | 27 |
| Foundations and methods | F | Numbers, chemistry, statistics, mathematical models, programming, laboratory methods, imaging, machine learning, history, philosophy, ethics, teaching | undergraduate, graduate, research | 20 |
| Molecules of life | M | Proteins, enzymes, metabolism, structures, folding, lipids and glycans, molecular machines, design, natural products | undergraduate, graduate, research | 16 |
| Cells | C | Cell structure, membranes, signals, skeleton, division, organelles, death, quality control, movement | undergraduate, graduate, research | 13 |
| Genes and genomes | G | Heredity, DNA and RNA, gene regulation, chromatin, genomes, bioinformatics, complex traits, genome editing | undergraduate, graduate, research | 21 |
| Development, reproduction and ageing | D | From egg to body, stem cells, pattern and form, reproduction, regeneration, ageing | undergraduate, graduate, research | 11 |
| Microbes and viruses | B | Bacteria, archaea, protists, parasites, viruses, phages, microbiomes, resistance | undergraduate, graduate, research | 16 |
| Plants, algae and fungi | P | Plant structure, physiology and diversity, algae, fungi, crops, photosynthesis, symbiosis | undergraduate, graduate, research | 14 |
| Animals and physiology | A | Animal diversity, anatomy, physiology, hormones, movement, insects, vertebrates, zoology | undergraduate, graduate, research | 18 |
| Nervous systems and behaviour | N | Neurons, circuits, senses, computation, behaviour, memory, sleep, disease of the brain, consciousness | undergraduate, graduate, research | 20 |
| Health, immunity and disease | H | Immunity, infection, cancer, pathology, pharmacology, vaccines, epidemiology, nutrition, evidence | undergraduate, graduate, research | 22 |
| Evolution and the history of life | E | Selection, population genetics, phylogeny, the fossil record, speciation, origins, human evolution | undergraduate, graduate, research | 21 |
| Ecology and the living Earth | L | Populations, communities, ecosystems, oceans, soils, conservation, global change, field methods | undergraduate, graduate, research | 20 |
| Systems and synthetic biology | T | Networks, circuits, noise, metabolic models, synthetic genomes, engineered tissues | undergraduate, graduate, research | 10 |
| Frontiers | X | Life elsewhere, the virtual cell, one health, the living planet, biosecurity, bioelectricity, AI, open problems | research | 11 |

School biology is one shelf because a child learns science as one sequence, grade after grade. From the first year of university on, the subject shelves take over.

Four borders need a rule.

1. **Chemistry.** There is no Chemistry 3.0. F2, F3 and F8 teach the chemistry that biology needs, and no more. If a Chemistry 3.0 starts one day, these volumes keep their codes and link to it.
2. **Physics.** Physics 3.0 has B3 Biological Physics, B5 Medical Physics, B8 Molecular and Cellular Biophysics and B12 Physics of the Brain. They ask what physics says about life. The volumes here ask how the living thing works. M6, C3, A9 and N7 use physics and link to those volumes instead of teaching the physics again.
3. **Mathematics.** Math 3.0 has C23 Mathematical Biology. It proves the theorems about the models. F5, E2, L7, H9 and T1 teach what the models say about life, with data.
4. **Medicine.** The handbook teaches the biology of health and disease, and how evidence about treatment is judged. It does not teach clinical practice.

## Codes

- A code is the shelf letter and a number: `S4`, `G2`, `H17`. Numbers are never given twice.
- The codes share letters with Math 3.0 and Physics 3.0 but live in their own namespace. In text that mixes the projects, write `biology:C1`, `math3:C1` and `physics3:C1`. Inside a Biology 3.0 file, a bare code is a biology code.
- The level is an attribute of the volume, never read from the code.
- Before its first release a volume can be renumbered freely. After its first release a code never changes. A split or a merge gives new codes, and the old code becomes a redirect.

## The volume block

Each volume in a shelf file is a level-3 heading with the code and the title, then one YAML block, then the plan in prose.

````markdown
### G1 Genetics

```yaml
code: G1
title: Genetics
slug: genetics
shelf: G
level: undergraduate        # elementary | middle | high | undergraduate | graduate | research
year: 1                     # undergraduate only: 1 to 4
grades:                     # school levels only, as [7, 8]
prereqs: [C1, S18]          # direct biology prerequisites only
math3: [math3:S21]          # direct Math 3.0 prerequisites
physics3: []                # direct Physics 3.0 prerequisites
pages: 460                  # the budget
fields: ["Genetics"]        # subject areas, quoted (coverage.md)
status: planned             # planned | writing | review | released | redirect | withdrawn
state:                      # graduate and research: YYYY-MM
```

**Why read it.** One or two sentences for the reader: what this volume lets you do or understand that you could not before.

**Milestone.** What the reader can do at the end, stated so that a reader can check it.

**Chapters.** 1 Title: the question and the answer in one line. 2 Title: ... (8 to 16 chapters, in parts where the volume is long).

**Pictures.** The opening plates and the main strips of the volume: what each shows, and its source (a structure by its entry code, a micrograph archive, a data set, the parts library).

**Labs.** Home labs, field activities and data labs, each with its data source; the classic experiments of the evidence blocks. For health and microbe volumes, what is left out for safety.

**Simulations.** The Go programs: what each computes, and the check that it is right.

**Recent research.** (graduate and research volumes) The results and open problems from about 2010 to 2026 that the volume reaches, with names and years only where they are certain.

**Sources.** Two to four core works: textbooks, open texts or reviews that the volume follows or answers.

**Lean.** What Lean can check in the volume, or "little support" with the reason.

**Links.** The Math 3.0 and Physics 3.0 volumes that it uses, and the biology volumes that it opens.
````

School volumes add **Wrong ideas** (the ideas that children bring, with the activity that tests each one) and **For adults** (one line for each chapter).

## Rules for growing the map

1. **One milestone, one volume.** A new volume needs a milestone that no other volume reaches, and at least the minimum pages of its level to reach it.
2. **One concept, one home.** Each concept has one home volume where it is explained in full. Other volumes recall it in one paragraph and link to the home. If more than a third of the concepts of a proposed volume already have a home, it is a set of chapters for existing volumes, not a new volume.
3. **Levels do not go down.** Each prerequisite of a volume has a level at most the level of the volume; inside undergraduate, at most the same year. The same holds for prerequisites in Math 3.0 and Physics 3.0.
4. **Research covers every subject area and every branch.** Each subject area of coverage.md has at least one graduate and one research volume, and each branch of the tree of life has a home volume.
5. **Research stays current.** Each graduate and research volume has `state: YYYY-MM`. A volume whose state is older than three years gets an issue.
6. **The evidence comes with the claim.** Each volume names the experiments, observations or data behind its main claims.
7. **The pictures are planned with the chapters.** A volume plan without its pictures is not complete.
8. **One pull request.** A change to the map changes the catalogue, the shelf file, the generated tables, and the paths and coverage that it touches, in one pull request with the label `roadmap`.

## The checks

`bhb roadmap check` fails on:

1. a YAML block with a missing field, an unknown level or subject area, or a code that does not match its heading;
2. a code given twice;
3. a prerequisite that does not exist or that breaks the level rule; a Math 3.0 or Physics 3.0 code that does not exist in the pinned `roadmap.yaml` of its handbook;
4. a cycle, or a redundant prerequisite (one implied by another);
5. a block that differs from the catalogue in its title, level, year or grades, pages or prerequisites;
6. a subject area with no graduate volume or no research volume;
7. a branch of the tree of life with no home volume;
8. a graduate or research volume without `state` once its status is no longer `planned`;
9. a generated part of volumes.md, paths.md, coverage.md, graph.md or phases.md that differs from the output of the script.

Until `bhb` has the command, the prototype runs in this folder: `python3 tools/catalogue.py check` (checks 1 to 5), `python3 tools/catalogue.py coverage` (checks 6 and 7) and `python3 tools/regen.py --check` (check 9). The other commands print the generated parts: `volumes`, `paths`, `graph`, `phases`, `order` and `yaml` (empty blocks for new volumes).
