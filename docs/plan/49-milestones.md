# 49. The first milestones

This file lists the first milestones of Biology 3.0 with their issues, ready to create on GitHub. It covers phase 0 (tools, v0.1.0 to v0.4.0) and phase 1 (the pilot, v0.5.0 and v0.6.0), and gives the outline of phase 2. Each milestone has a goal, a table of issues with the repository, the labels and a "Done when" column, and a release line. The setup step creates the issues in the order of this file.

## How a milestone runs

1. Each milestone has a tracking issue in biology-handbook with the label `kind/release`. Its body has one checklist line for each issue of the milestone, in all four repositories.
2. Each issue is closed by one or more pull requests. A pull request names its issue (`Closes #N`, or `Part of #N` for one of many), has the labels of its issue, and is in the milestone of its issue.
3. After a merge, the writer ticks the line in the tracking issue and writes a comment there: what changed, the checks that ran, the host and the commit.
4. A repository makes a patch release (`v0.x.y`) when merged pull requests give the reader or the writer something new. **While chapters are being written there is at least one release each week, with the PDF and the EPUB of every volume that has a finished chapter, in both languages (K22).** A volume that is not complete says on its cover which chapters it has.
5. When all lines of the tracking issue are ticked, each repository with issues in the milestone makes the minor release `v0.x.0`, and the milestone and the tracking issue are closed.

## Labels

The same labels are in the four repositories.

| Group | Labels |
| --- | --- |
| Kind | `kind/chapter`, `kind/lab`, `kind/field`, `kind/data`, `kind/sim`, `kind/figure`, `kind/image`, `kind/lean`, `kind/tool`, `kind/web`, `kind/translation`, `kind/fix`, `kind/docs`, `kind/plan`, `kind/ci`, `kind/release` |
| Language | `lang/vi` |
| Volume | `vol/C1`, `vol/G1`, more as volumes start |
| Shelf | `shelf/S`, `shelf/F`, `shelf/M`, `shelf/C`, `shelf/G`, `shelf/D`, `shelf/B`, `shelf/P`, `shelf/A`, `shelf/N`, `shelf/H`, `shelf/E`, `shelf/L`, `shelf/T`, `shelf/X` |
| State | `doubt` (a question about the biology), `safety` (a question about a lab), `biosecurity` (a text that needs the reading of 41-experiments.md), `blocked`, `review` (needs a second reading) |

## Milestone v0.1.0 Repositories and site shell

**Goal:** the four repositories exist as copies of those of Physics 3.0, with their CI green, and the site shell of Biology 3.0 builds in English and Vietnamese.

| Issue | Repository | Labels | Done when |
| --- | --- | --- | --- |
| Tracking: v0.1.0 Repositories and site shell | biology-handbook | `kind/release` | All lines ticked; the four releases v0.1.0 made |
| The plan in docs/plan | biology-handbook | `kind/plan` | This plan with `roadmap/` and its tools is in `docs/plan/`; `catalogue.py check`, `blocks`, `coverage` and `regen.py --check` pass in CI; `roadmap.yaml` is generated from the catalogue |
| Repository files and CI | biology-handbook | `kind/ci` | README, licences, CONTRIBUTING, SECURITY with the private channel for biosecurity reports, CHANGELOG, EDITION, templates of issues and pull requests, Dependabot; CI runs the roadmap checks, the dash check and `bhb check` |
| Writer docs for biology | biology-handbook | `kind/docs` | `docs/writing.md`, `docs/content-format.md`, `docs/quality.md`, `docs/figures.md`, `docs/images.md`, `docs/languages.md` and `docs/lean.md`, rewritten for biology |
| Registries and languages | biology-handbook | `kind/plan`, `lang/vi` | `content/series.yaml`, `concepts/<shelf>.yaml` for the 15 shelves, first entries of `organisms.yaml`, `molecules.yaml`, `numbers.yaml`, `quantities.yaml`; `refs/`; `style/banned.yaml`; the first 300 entries of the Vietnamese glossary |
| bhb: the copy of phb | biology-agent | `kind/tool` | `phb` copied as `bhb`: the package, the command, the variables and the docs carry the new name; all tests pass on a server; `bhb check` passes on biology-handbook |
| CI and releases of bhb | biology-agent | `kind/ci` | CI with ruff and pytest on each pull request; pinned actions; Dependabot |
| biology-lean skeleton | biology-lean | `kind/lean` | Mathlib pinned on the toolchain of math3-lean; `BiologyCore` with the attribute book; bookexport, checkaxioms and checkimports; `lake build` passes on server3 |
| CI of biology-lean | biology-lean | `kind/ci` | CI with the Mathlib cache; the same steps as `scripts/ci.sh` |
| The site shell | biology | `kind/web` | Home page as a bookshelf of the 15 shelves, the map, the about page and the 404 page, in English and Vietnamese, with the colours of biology; checked in a browser in light and dark, on a phone and a desktop width |
| The Worker and the first deploy | biology | `kind/web` | The shell live on biology.tamnd.com |

**Release v0.1.0:** each of the four repositories. The deploy does not hold the release.

## Milestone v0.2.0 Biology checks in bhb

**Goal:** `bhb` builds a small test volume with every biology block kind, in English and Vietnamese, and runs the name, organism, molecule, evidence, safety and roadmap checks.

| Issue | Repository | Labels | Done when |
| --- | --- | --- | --- |
| Tracking: v0.2.0 Biology checks in bhb | biology-handbook | `kind/release` | All lines ticked |
| Biology block kinds | biology-agent | `kind/tool`, `lang/vi` | principle, mechanism, evidence, organism, case, field, tree and compare parse, number and render in the PDF, the EPUB and the web; strings in English and Vietnamese |
| The name budget | biology-agent | `kind/tool` | New terms are counted for each section and chapter against the table of 40-the-chapter.md; warning and failure tested |
| organisms.yaml | biology-agent, biology-handbook | `kind/tool`, `kind/data` | Schema; names in italics, full at first use; common names in two languages; the taxonomy pin; a species that is not in the file fails |
| molecules.yaml | biology-agent, biology-handbook | `kind/tool`, `kind/data` | Schema; gene symbols with the style of each species; links to UniProt, HGNC and PubChem checked against a pinned extract |
| numbers.yaml and `\num` | biology-agent, biology-handbook | `kind/tool`, `kind/data` | A measured number has organism, condition, range and source; it expands in the text with the decimal mark of each language; a number without a source fails |
| Evidence check | biology-agent | `kind/tool` | An `evidence` block without a control or a source fails; a `principle` without a scope fails |
| Safety and biosecurity check | biology-agent | `kind/tool`, `safety` | A lab without a safety box fails; each item of the list of 41-experiments.md has a failing test; marked words ask for the biosecurity reading |
| Purpose words | biology-agent | `kind/tool` | The style check marks purpose words near living things; an answered mark is recorded in the file |
| bhb roadmap check | biology-agent | `kind/tool`, `kind/plan` | The port of `catalogue.py check`, `blocks`, `coverage` and `regen.py --check` with the same output |
| The test volume Z0 | biology-agent | `kind/tool`, `lang/vi` | Two short chapters with every block kind, in both languages, build to a PDF, an EPUB and web pages on a server |

**Release v0.2.0:** biology-agent and biology-handbook.

## Milestone v0.3.0 Pictures, simulations, data and Lean

**Goal:** the picture library is good enough to draw a full chapter, and each other kind of evidence works end to end on one small example. This is the longest milestone of phase 0, because the pictures decide the quality of every later book.

| Issue | Repository | Labels | Done when |
| --- | --- | --- | --- |
| Tracking: v0.3.0 Pictures, simulations, data and Lean | biology-handbook | `kind/release` | All lines ticked |
| The parts library: cells | biology-agent | `kind/figure` | Bacterium, animal cell, plant cell, yeast, membrane, nucleus, mitochondrion, chloroplast, ER, Golgi, ribosome, cytoskeleton, each at three levels of detail, with sizes from `numbers.yaml`; a contact sheet read by a person |
| The parts library: molecules | biology-agent | `kind/figure` | DNA and RNA as line, ladder and helix, proteins as outline from coordinates, small molecules from SMILES; the helix is right-handed and a test proves it |
| The parts library: tissues and bodies | biology-agent | `kind/figure` | Epithelium, neuron, synapse, muscle, blood vessel, blood cells; outline figures of a person, a mouse, a fly, a worm, a fish, a frog, a flower and a seed |
| Mechanism strips | biology-agent | `kind/figure`, `kind/web` | One source gives the printed strip and the animation with "back", "stop" and "next"; labels in both languages |
| Molecules from coordinates | biology-agent | `kind/figure` | Haemoglobin as ribbon and as surface from its PDB entry, with a scale bar and the entry number in the caption |
| Trees and pedigrees | biology-agent | `kind/figure` | A tree from a Newick file with silhouettes; a pedigree with the standard symbols |
| Real images | biology-agent, biology-handbook | `kind/image` | `bhb images` checks sidecar, licence, size and scale bar; six test images; the page of credits at the end of a book |
| Go simulation harness | biology-handbook | `kind/sim` | The `sims/` module with `sims/lib/{ode,walk,ssa,wf,grid}`; random walks in one, two and three dimensions against 2nDt; `go test` on a server |
| WebAssembly build | biology-agent, biology-handbook | `kind/sim`, `kind/web` | The walk runs in a page with sliders, with a still image when JavaScript is off |
| Data folders | biology-agent, biology-handbook | `kind/data`, `kind/tool` | One folder with fetch script, checksums, licence, citation and extract; a folder without a licence fails |
| First Lean box | biology-lean | `kind/lean`, `vol/C1` | Surface over volume falls as one over the length, and the mean square displacement of a random walk of n steps, tied in `book.json` |

**Release v0.3.0:** biology-agent, biology-lean and biology-handbook.

## Milestone v0.4.0 Sample chapter end to end

**Goal:** chapter 2 of C1, "Why cells are small", is written in full in English and Vietnamese and goes through every step of the pipeline. The chapter has photographs of cells at one scale, strips, the cell-size lab with a phone microscope, the diffusion simulation, a data lab, the Lean box and the problems.

| Issue | Repository | Labels | Done when |
| --- | --- | --- | --- |
| Tracking: v0.4.0 Sample chapter | biology-handbook | `kind/release` | All lines ticked |
| C1 chapter 2 text | biology-handbook | `kind/chapter`, `vol/C1`, `lang/vi` | The definition of done of 48-quality.md, chapter list, in both languages |
| C1 chapter 2 pictures | biology-handbook | `kind/figure`, `kind/image`, `vol/C1` | At least one picture on each page; a reader of only the pictures and captions can tell the story |
| C1 chapter 2 lab | biology-handbook | `kind/lab`, `vol/C1` | Onion and cheek cells measured with a phone microscope; photographs of the real result, or a plain note that the shown result is simulated or from an open source |
| C1 chapter 2 simulation | biology-handbook | `kind/sim`, `vol/C1` | How long a molecule needs to cross a cell of each size, against the formula |
| C1 chapter 2 Lean | biology-lean | `kind/lean`, `vol/C1` | The Lean boxes of the chapter, tied in `book.json` |
| Read as a learner | biology-handbook | `review` | A reader at the level of C1 works through the chapter; each place where the reader stops is fixed |

**Release v0.4.0:** the PDF, the EPUB and the web pages of the sample chapter in both languages. The author reads it before the pilot starts, because it sets the bar.

## Milestone v0.5.0 C1 Cell Biology

**Goal:** the first volume, in English and Vietnamese, as planned in roadmap/C-cells.md.

| Issue | Repository | Labels | Done when |
| --- | --- | --- | --- |
| Tracking: v0.5.0 C1 Cell Biology | biology-handbook | `kind/release`, `vol/C1` | A checklist line for each chapter, lab, data set and simulation of the plan; the definition of done of a volume |
| C1 chapter N (one issue for each chapter) | biology-handbook | `kind/chapter`, `vol/C1`, `lang/vi` | The definition of done of a chapter, in both languages |
| Pictures of C1 | biology-handbook | `kind/figure`, `kind/image`, `vol/C1` | The picture list of each chapter, one chapter ahead of the text; each cell part checked by a person |
| Lean partner: C1 | biology-lean | `kind/lean`, `vol/C1` | The Lean boxes of the plan |
| Kit list and safety review of C1 | biology-handbook | `kind/lab`, `safety`, `vol/C1` | Every lab checked with the listed kit; yeast, onion, pond water and the reader's own cheek cells only |
| C1 on the web | biology | `kind/web`, `vol/C1` | The volume in both languages on the site, with its PDF and EPUB |

**Release v0.5.0:** C1 in English and Vietnamese: PDF, EPUB and web. Weekly patch releases before it carry the finished chapters.

## Milestone v0.6.0 G1 Genetics

**Goal:** the second pilot volume, as planned in roadmap/G-genomes.md. It tests the pipeline on pedigrees, counting problems, simulations of crosses, open human data, and the Lean boxes of Mendel and Hardy and Weinberg.

| Issue | Repository | Labels | Done when |
| --- | --- | --- | --- |
| Tracking: v0.6.0 G1 Genetics | biology-handbook | `kind/release`, `vol/G1` | A checklist line for each chapter, lab, data set and simulation |
| G1 chapter N (one issue for each chapter) | biology-handbook | `kind/chapter`, `vol/G1`, `lang/vi` | The definition of done of a chapter, in both languages |
| Lean partner: G1 | biology-lean | `kind/lean`, `vol/G1` | Mendelian ratios, the map function of Haldane, Hardy and Weinberg, the genetic code as a checked table |
| Human data review | biology-handbook | `kind/data`, `safety`, `vol/G1` | Only published totals and open-consent data; the words of 48-quality.md for ancestry, sex and disability |
| Crosses and pedigrees | biology-handbook | `kind/figure`, `kind/sim`, `vol/G1` | Crosses, linkage maps and pedigrees drawn by programs from the same data as the text |

**Release v0.6.0:** G1 in English and Vietnamese.

## Phase 2 outline

| Release | Volume | Note |
| --- | --- | --- |
| v0.7.0 | F2 Chemistry for Biology | The home of the chemistry that the handbook needs |
| v0.8.0 | F3 Organic Chemistry for Biology | Molecules from SMILES on every page |
| v0.9.0 | F1 Biology by the Numbers | `numbers.yaml` at full size |
| v0.10.0 | F4 Experiments and Statistics | The data labs of every later volume use it |
| v0.11.0 | E1 Evolution | The thread of K10 gets its home |
| v0.12.0 | A1 Animal Diversity | The tree of life page |
| v0.13.0 | L5 Field Biology | Field activities by region |
| v0.14.0 | F12 Everyday Biology | The volume for a curious reader |
| v1.0.0 | Review | A second reader for each of the ten first-year volumes; the first stable release |

The school track starts in phase 2 with S17 Cells and Energy, which shares pictures and labs with C1. roadmap/phases.md gives the full order.
