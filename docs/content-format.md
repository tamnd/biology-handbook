# The content format

This file fixes the source format of biology-handbook. It covers the folders, the YAML files, the Markdown forms, the math and the blocks. It also covers the concepts, the numbers, the references and the links to Lean. The toolchain `bhb` of tamnd/biology-agent parses this format and nothing else. A form that is not in this file is a fault. The format is that of Math 3.0 and Physics 3.0, with the biology blocks and three more registries. The reasons are in [plan/40-the-chapter.md](plan/40-the-chapter.md), [plan/44-numbers-and-data.md](plan/44-numbers-and-data.md) and [plan/45-architecture.md](plan/45-architecture.md).

The mark **from bhb 0.2.0** stands beside each part that `bhb` 0.1.0 does not read. Do not use such a part in `content/` before `EDITION` pins a `bhb` that knows it. A part with no mark works now.

## 1. The repository

```text
biology-handbook/             content only; the tooling is in biology-agent (K1)
  content/
    series.yaml               the series: title, author, licence, the list of volumes
    <code>-<slug>/            one folder for each volume, as C1-cell-biology/
      volume.yaml             code, title, level, budget, prerequisites, chapters
      00-front/               preface, how to use the volume, the kit, "Before you begin"
      02-<slug>/              one folder for each chapter
        chapter.yaml
        index.md              opening plate, goals, "Are you ready?", the map, "Predict"
        01-<slug>.md          one file for each section
        ...
        06-lab.md             the lab of the chapter, a section file after the last section
        07-across-scales.md   one thing from the molecule to the ecosystem
        08-wrong-ideas.md     the misconceptions, the last section file
        summary.md            the summary, the table of new terms and the recall questions
        exercises.md          the problems
        solutions.md          answers, solutions and hints
        notes.md              "Talk about it", history, uses, other books, the main papers
      99-back/                appendices written by hand
  roadmap.yaml                the catalogue of volumes, generated from docs/plan/roadmap/ (docs/roadmap.md)
  concepts/<shelf>.yaml       the concept registry (K6)
  organisms.yaml              each species with its names and its taxonomy number (from bhb 0.2.0)
  molecules.yaml              each gene, protein and small molecule (from bhb 0.2.0)
  numbers.yaml                each measured number with its organism, condition and source (from bhb 0.2.0)
  quantities.yaml             each quantity with its symbol, dimension, SI unit and home
  constants.yaml              the physical constants with value, uncertainty, unit, source and version
  notation/<shelf>.yaml       the symbols and conventions of each shelf
  refs/<key>.yaml             one file for each work cited
  style/banned.yaml           the banned list (docs/writing.md, section 2)
  i18n/<lang>/                translations, with the same paths as content/ (docs/languages.md)
  figs/<code>/                one program for each figure
  images/<code>/              photographs and micrographs, each with its record (docs/images.md)
  sims/lib/                   the shared simulation packages
  sims/<code>/<name>/         Go simulations, each with a test
  examples/<code>/            Go code that the text prints, with tests
  data/<code>/<name>/         fetch script, checksums, licence, citation, extract
  EDITION                     the pins: bhb, biology-lean, Mathlib, Lean, Python, Math 3.0, Physics 3.0
  lean/book.json              the copy of book.json at the pinned commit of biology-lean
  docs/                       the docs for writers and the plan
  tools/                      small scripts for the data of this repository
  scripts/ci.sh               the checks, with the pinned bhb
```

File and folder names use lower case ASCII, digits and hyphens. The number prefix fixes the order. The slug of a chapter folder is one to five short words. A file in a chapter folder that is not in the list above is the fault S001.

## 2. The YAML files

### series.yaml

```yaml
title: Biology 3.0
author: Duc-Tam Nguyen
license: CC BY-NC-SA 4.0
volumes: [S1, S2]            # all the codes, in the order of roadmap.yaml
slugs:                       # the folder slug of each volume, as in roadmap.yaml
  S1: living-things-around-us
```

`volumes` is the list of codes that `bhb` reads. `slugs` gives the slug of each code, so that the folder of a volume is `<code>-<slug>`. The export of the roadmap writes both.

### volume.yaml

```yaml
code: C1
title: Cell Biology
description: >-       # optional: one paragraph on why to read the volume
  You are about 30 trillion living cells ...
slug: cell-biology
level: undergraduate  # one of the six levels of plan/roadmap/levels.md
year: 1               # undergraduate only
budget: 460           # pages
prerequisites: [S17]  # biology volume codes, as in roadmap.yaml
math3: []             # Math 3.0 volume codes, as [S21] for G1
physics3: []          # Physics 3.0 volume codes, as [F1] for F1
state: 2026-12        # graduate and research only: the month the survey closed (K25)
lean_lib: C1          # the folder of the volume in biology-lean
status: draft         # draft or complete
chapters:
  - 01-see-a-cell
  - 02-why-cells-are-small
```

Without `description`, the English page of the volume uses the paragraph "Why read it" of the volume in `docs/plan/roadmap/`.

### chapter.yaml

```yaml
title: Why cells are small
budget: 32            # pages
concepts: [surface-to-volume-ratio, diffusion-time]
figures: [c1-02-opening, c1-02-cube-strip]
sims: [walk]
data: [cell-sizes]
sources: [meselson1958]
```

`concepts` lists the concepts whose home is in this chapter. The check compares it with the registry and with the bold terms in the text.

## 3. Markdown files

Each `.md` file starts with a front matter block with `title`. Then CommonMark with these limits:

- **Headings.** The file title is the section heading. Inside a file, use only `##` and `###`, and no heading inside a block.
- **No raw HTML and no raw LaTeX outside math.** The one comment allowed is the allowance of section 6.
- **Emphasis.** `*italic*` for scientific names, word roots, gene symbols, stress and titles of works. `**bold**` only for a term at its home (section 8).
- **Lists, pipe tables with a header, block quotes with a source, and fenced code with a language** (`go`, `lean`, `text`).
- **One paragraph is one line.** A line break inside a paragraph is a fault.
- **No Markdown images.** A picture is a `figure` block.
- **No footnotes, no tabs, no trailing spaces, and a final newline.**

## 4. Math

- **Inline math is `$...$`.** Display math is `$$...$$` on lines of its own.
- **A numbered display has a label** after it on the same line: `$$ N = N_0 e^{rt} $$ {#eq:growth}`.
- **Allowed environments inside math:** `aligned`, `cases`, `matrix`, `pmatrix`, `bmatrix`, `vmatrix`, `array`, `gathered`, `split`.
- **Only the commands of the math table of `bhb`,** so that the PDF, the EPUB and the site agree. The macros of the notation registry are in the table, and so are `\qty`, `\unit` and `\const`. Any other command is the fault S013.
- **No `\text{}` with math inside.** No `\left` and `\right` pairs that span lines.

## 5. Block forms

Blocks use fenced divs with three colons. The first word is the kind, then an optional label, then an optional name in brackets, then optional attributes in braces. An attribute is `key=value`, or `key="value with spaces"` in straight quotes.

```markdown
::: law law:fick (Fick's first law) {evidence=lab:dye-in-gel lean="none: an empirical law; the evidence is the lab"}
Molecules that move at random give a net flow from high to low concentration: $J = -D\,\mathrm{d}c/\mathrm{d}x$.
:::
```

| Kind | Label prefix | Numbered | Lean tie expected | What `bhb` checks |
| --- | --- | --- | --- | --- |
| `definition` | `def:` | yes | where one exists | Symbol and unit match `quantities.yaml` |
| `law` | `law:` | yes | where one exists | Units of each side; `evidence` names an experiment or a lab (K001) |
| `model` | `mod:` | yes | where one exists | Units; the second reader checks the list of assumptions |
| `derivation` | `der:` | yes | where one exists | Dimensions of each step |
| `theorem`, `proposition`, `lemma`, `corollary` | `thm:`, `prop:`, `lem:`, `cor:` | yes | yes | A tie or a reason |
| `proof`, `informal` | none | no | no | |
| `example` | `ex:` | yes | no | Each result recomputed from its inputs at the printed precision |
| `estimate` | `est:` | yes | no | Arithmetic and units; within a factor of 3 of the stated value |
| `algorithm` | `alg:` | yes | no | |
| `experiment` | `xp:` | yes | no | A source is cited (K002) |
| `lab` | `lab:` | yes | no | Its `kind`; a `safety` block in each home lab (H001 to H003) |
| `safety` | none | no | no | Inside a lab, with text |
| `simulation` | `sim:` | yes | no | The program, its test and its README exist in `sims/` (K003) |
| `misconception` | `mis:` | no | no | Refers to a section or a lab (K004) |
| `state` | `state:` | no | no | Research volumes only; a date and sources (K005) |
| `remark` | `rem:` | yes | no | |
| `pitfall` | `pit:` | no | no | |
| `check` | `chk:` | no | no | Each has an `answer` |
| `note` | none | no | no | Takes `for=parents`, `for=teachers` or `for=history` |
| `exercise` | `exr:` | yes | optional | Printed as "Problem"; `level` and `kind` |
| `answer` | refers to `chk:` or `exr:` | no | no | In `solutions.md` only |
| `solution`, `hint` | refer to `exr:` | no | no | In `solutions.md` only |
| `figure` | `fig:` | yes | no | The program exists; alt text |
| `lean` | refers to a label | no | generated | The label has a tie |
| `quantities` | none | no | no | In a file of `99-back/` only, with an empty body |
| `principle` | `prin:` | yes | no | From bhb 0.2.0: `scope`; `evidence` names an evidence block or a data lab |
| `mechanism` | `mech:` | yes | no | From bhb 0.2.0: numbered steps that agree with the panels of the figure |
| `evidence` | `ev:` | yes | no | From bhb 0.2.0: a control and a source |
| `organism` | `org:` | no | no | From bhb 0.2.0: the species is in `organisms.yaml` |
| `case` | `case:` | yes | no | From bhb 0.2.0: a source; the note on medical advice in shelf H |
| `field` | `field:` | yes | no | From bhb 0.2.0: a `safety` block |
| `tree` | `tree:` | yes | no | From bhb 0.2.0: the tree file; support values, or the words that say that there are none |
| `compare` | `cmp:` | yes | no | From bhb 0.2.0: each cell is filled or says "not known" |

Definitions, laws, statements, models, derivations, examples, estimates, algorithms, experiments, labs, simulations, remarks and the numbered biology kinds share one counter for each chapter: Law 2.1, Example 2.2, Lab 2.3. Figures, equations and problems have their own counters. A label has the form `prefix:words-with-hyphens`, in lower case, and is unique in the book.

A `proof`, a `figure`, an `informal`, a `note` or a `safety` block can stand inside another block. No other kind can.

### Definitions, laws, models and derivations

A definition comes after the living thing that needs it. A model lists its assumptions, then its equations, then where it fails.

```markdown
::: definition def:surface-to-volume (Surface to volume ratio)
The **surface to volume ratio** of a cell is its surface divided by its volume. For a ball of radius $a$ it is $3/a$, so a ball that is twice as wide has half the ratio.
:::

::: model mod:exponential-growth (Growth with no limit) {lean="none: a model of a population, not a statement of mathematics"}
Each cell divides at the same mean rate $r$, no cell dies, and food does not run out. The number of cells after a time $t$ is $N = N_0 e^{rt}$. The model fails when food runs low or waste builds up.
:::

::: derivation der:doubling-time (The doubling time)
Put $N = 2 N_0$ into @mod:exponential-growth. Then $2 = e^{rt}$, so the doubling time is $t_\mathrm{d} = \ln 2 / r$.
:::
```

### Statements and proofs

A mathematical result that a volume proves uses the forms of Math 3.0, with its hypotheses first. `proposition`, `lemma` and `corollary` have the same form as `theorem`.

```markdown
::: theorem thm:random-mating (Genotypes after random mating)
Let a gene have two alleles with frequencies $p$ and $q = 1 - p$ in both sexes. If mates meet at random and nothing else changes the frequencies, then the three genotypes of the next generation have the frequencies $p^2$, $2pq$ and $q^2$.
:::

::: proof
Each parent gives one allele, and the two choices are independent. Two copies of the first allele have the chance $p^2$, two copies of the second $q^2$. One of each comes in two orders, so its chance is $2pq$.
:::

::: algorithm alg:gc-content (GC content)
Count the letters G and C in the sequence. Divide the count by the number of all letters. The result is a share between 0 and 1.
:::

::: remark rem:virus-ribosome
A virus has no working ribosomes. It uses those of the cell that it enters.
:::
```

### Examples and estimates

An `example` or `estimate` block gives its inputs and its formula, so that `bhb` can compute the result:

```markdown
::: example ex:oxygen-time (How long does oxygen take?)
Oxygen spreads through water with $D = \qty{2.0e-9}{m^2/s}$. Across a small cell, $x = \qty{10}{\micro m}$, it needs about
$$ t = \frac{x^2}{2D} = \qty{0.025}{s}. $$
Across $x = \qty{1.0}{mm}$ it needs $t = x^2/(2D) = \qty{250}{s}$, about four minutes. A thick animal needs a flow, such as blood.
:::

::: estimate est:divisions (Rounds of division to an adult)
An adult has about $N = \qty{3e13}{}$ cells. If every cell divided in each round and none died, the number of rounds from one egg would be $n = \ln N / \ln 2 \approx \qty{45}{}$.
:::
```

- **An input** is a relation whose left side is one symbol and whose right side is a `\qty{value}{unit}`, a `\const{key}` or a bare number. The value holds to the end of the block, or to the next input of the same symbol. The text can give the formula first and its inputs after it.
- **A result** is a relation with a formula and a printed value as its last side. `bhb` computes it from the inputs of the block, the results before it and `constants.yaml`. A result whose left side is one symbol keeps its value in full precision for the next results. So round only at the end.
- **A symbol with a mark** is an input of its own: $\bar{x}$ is not $x$.
- **In an example,** a value after `=`, `\approx` or `\simeq` is the computed one at the printed precision: the two differ by at most half of the last printed digit. A value after `\sim` is within a factor of 3.
- **In an estimate,** each printed value is within a factor of 3 of the computed one.
- **Significant digits.** The printed digits give the precision. An integer that ends in zeros has its zeros as places: 300 is 3 hundreds, so it agrees with 251 to 349. Write `\qty{3.00e2}{s}` for three digits.
- **Not a result.** A relation whose left side is not one symbol and that has no `\qty` is an equation for an unknown, and a relation with the value 0 is a condition. `bhb` does not check them.
- **The codes.** N001: `bhb` cannot compute a printed result, because a symbol has no value in the block or the form is not known. N002: a result of an example is not the computed one. N003: a result of an estimate is not within a factor of 3.

Four other kinds of worked example have no arithmetic: figure reading, design, chain of cause, and tree or pedigree ([writing.md](writing.md), section 3). They use the same block.

### Principles, evidence and experiments

A `principle` is a general statement of biology with its scope and its exceptions. An `evidence` block answers "How do we know?". An `experiment` tells how one classic experiment was done. Use `evidence` for a main claim. Use `experiment` where the story of the work teaches more than its result. The kinds `principle` and `evidence` come from bhb 0.2.0.

```markdown
::: principle prin:dna-copies-half (Each new DNA helix keeps one old strand) {scope="cells of bacteria, archaea and eukaryotes" evidence=ev:heavy-dna}
When a cell copies its DNA, the two old strands part. Each one is the pattern for a new strand. Exceptions: some viruses and plasmids copy one strand at a time.
:::

::: evidence ev:heavy-dna (Does the old helix stay whole?)
*Question.* After one round of copying, is the old DNA whole, split in two halves, or cut into small pieces?

*Method.* *Escherichia coli* grew for many generations with heavy nitrogen, then moved to light nitrogen. DNA was taken after each generation and spun in a dense salt solution, where heavy DNA sinks lower.

*Control.* DNA from cells that had only heavy nitrogen, and from cells that had only light nitrogen, marked the two ends of the scale.

*Result.* After one generation all DNA was in one band, halfway between the two. After two generations half was in that band and half was light [@meselson1958].

*Rules out.* The first result rules out an old helix that stays whole. The second rules out old DNA in small pieces in all strands.

*Open.* The experiment does not show how the two strands come apart.
:::

::: experiment xp:redi-flies (Redi's jars)
In 1668 Francesco Redi put meat in open jars and in jars under fine cloth. Maggots came only in the meat that flies could reach. On the cloth he saw eggs of flies [@redi1668].
:::
```

The six parts of an `evidence` block stand in this order, each in its own paragraph with its name in italics. When no control was possible, the third part starts with *Observation.* and gives the reason. A claim that rests on one paper says so in the last part.

### Mechanisms

A mechanism has numbered steps. The figure strip in it has one panel for each step, with the same number. Each step says what moves, what changes, and what drives it. The block comes from bhb 0.2.0.

```markdown
::: mechanism mech:stoma-opens (How a pore of a leaf opens)
1. Blue light reaches the two guard cells. Pumps in their membranes push hydrogen ions out. ATP drives the pumps.
2. The inside of each cell becomes more negative. Potassium ions flow in through channels. The voltage drives them.
3. Water follows by osmosis. The higher concentration of solutes inside drives it.
4. The cells swell. Their walls are thicker on the side of the pore, so the cells bend and the pore opens.

::: figure fig:stoma-strip {fig=p2-05-stoma-strip width=1 alt="Four panels: ions leave the guard cells, potassium enters, water follows, and the pore opens."}
Look at the arrows. In each panel one thing moves. Not to scale.
:::
:::
```

### Organisms and cases

An organism card names the species by its id in `organisms.yaml`. `bhb` prints the names, the place on the tree and the taxonomy number. The writer gives the rest. A case is a true story of a patient, a family, an outbreak or a place, from a published source, with no private details. Both kinds come from bhb 0.2.0.

```markdown
::: organism org:e-coli {organism=escherichia-coli fig=fig:e-coli-photo}
Size: a rod about 2 µm long. Genome: one ring of about 4.6 million base pairs in the strain K-12. Home: the gut of mammals and birds. Why biologists study it: it divides about every 20 minutes in rich food at 37 °C, and harmless strains are safe in a teaching laboratory.
:::

::: case case:royal-haemophilia (A family whose blood did not clot)
Queen Victoria had a son, grandsons and great-grandsons who bled for too long. In 2009 a study of bones from the Romanov family found a change in the gene *F9*, on the X chromosome [@rogaev2009]. A boy has one X chromosome, so one changed copy is enough. This story explains a disease. It is not medical advice.
:::
```

### Labs, fieldwork and safety

```markdown
::: lab lab:dye-in-gel (How fast does a dye spread?) {kind=home kit=kitchen adult=true hazard=1 minutes=30 days=2 replicates=5 control="a cup of gel with a drop of water in place of dye" people=none}
How far does food colour go in one hour, and in four? Write your prediction first. Then set gelatine in five clear cups, put one drop of colour on each, and measure the depth of the colour after 1, 4 and 9 hours. Four times the time gives about twice the depth.

::: safety
An adult pours the hot water. Do not eat the gel after the lab. Wash your hands and the cups.
:::
:::

::: field field:daisies (Count the flowers of a meadow) {hazard=1 minutes=60 season=spring replicates=10 people=none}
Lay a square of string, one metre on each side, at ten places that you choose by chance. Count the open flowers of one common species in each square. Write the ten counts, not only the mean. Pick up the string, and leave the plants as they were.

::: safety
Go with someone and tell someone where. Stay out of water and away from roads. Look for ticks after the walk, and wash your hands.
:::
:::
```

- **`kind`** of a lab is `activity`, `home`, `data` or `reproduction` (required). A field activity uses the kind `field` from bhb 0.2.0. Work that needs a school laboratory is told in the text with its data, and has no lab block.
- **`kit`** is `kitchen`, `phone`, `maker`, `optics` or `extras` in bhb 0.1.0. The kits of the plan are Kit 0 to Kit 4 ([plan/41-experiments.md](plan/41-experiments.md)). Write `kitchen` for Kit 0 and `extras` for Kits 1 to 4, and name the kit in the text.
- **`data`** names the data set of a data lab: `{kind=data data=finch-beaks}` (required there).
- **`adult=true`** marks an activity for children with heat, sharp tools, small parts, or water near electricity.
- **From bhb 0.2.0:** `number` (the number of the lab in the plan), `hazard` (0 to 3), `minutes`, `days`, `season`, `organisms`, `people` (`none`, `self` or `others`), `replicates`, `control` and `tried` (who did the lab with the kit, and the month).

### Trees and comparisons

Both kinds come from bhb 0.2.0.

```markdown
::: tree tree:great-apes (People and the great apes) {data=great-apes fig=fig:great-apes-tree}
Source: 54 regions of the nuclear genome of living primates [@perelman2011]. Method: maximum likelihood. The support of each branch is on the figure. Chimpanzees and bonobos are the closest living relatives of people. Gorillas branch off before them, and orangutans before gorillas.
:::

::: compare cmp:mitosis-meiosis (Two ways to divide)
| | Mitosis | Meiosis |
| --- | --- | --- |
| Divisions of the cell | One | Two |
| Nuclei from one nucleus | Two | Four |
| Sets of chromosomes | As before | Half as many |

::: figure fig:mitosis-meiosis {fig=c1-09-mitosis-meiosis width=1 alt="One cell gives two nuclei with full sets in mitosis, and four nuclei with half sets in meiosis."}
Count the chromosomes in the last row. Not to scale.
:::
:::
```

The tree file is in `data/<code>/<name>/extract/`, in the Newick form. The first cell of the header of a `compare` table is empty.

### Wrong ideas, simulations and states

```markdown
::: misconception mis:plants-eat-soil (Plants get their mass from the soil)
A tree seems to eat the ground. Jan Baptist van Helmont grew a willow in a pot for five years. The tree gained about 74 kg, and the dry soil lost about 57 g. @sec:carbon-from-air shows where the mass comes from: carbon dioxide and water.
:::

::: simulation sim:random-walk (A thousand random walkers) {sim=walk}
Each walker takes one step left or right with equal chance. The mean distance from the start grows as the square root of the time. The test compares the spread of the walkers with the exact value. The model leaves out walls and other molecules. Change the length of a step and the number of walkers.
:::

::: state state:origin-of-eukaryotes {date=2026-12}
Genomes place the ancestor of the host cell inside or beside the Asgard archaea [@zaremba2017]. What that cell looked like is still open. Cultures of more living Asgard archaea may settle it.
:::
```

### Checks, notes and problems

```markdown
::: check chk:red-cell-nucleus
A mature red blood cell of a person has no nucleus. Can it make a new kind of protein? Say why.
:::

::: note {for=parents}
Let your child look first and name later. A child who can point to the part does not need the word yet.
:::

::: pitfall pit:tips-of-a-tree
Do not read the order of the tips as closeness. Turn the tree at a node, and the order changes, but the relations do not.
:::

::: exercise exr:yeast-night {level=1 kind=computation}
Yeast cells in warm dough double every 90 minutes. How many times as many cells are there after nine hours, if the food does not run out?
:::
```

Attributes of a problem:

- `level`: 1 to 3, printed as ★ to ★★★ (required);
- `kind`: `estimation`, `derivation`, `computation`, `data` or `context` in bhb 0.1.0 (required). The seven kinds of the standard are recall, interpret, predict, design, compute, data and judge ([writing.md](writing.md), section 9). Write `computation` or `estimation` for compute and `context` for the kinds that have no word yet;
- `lean`: true for a Lean problem; `compute`: true when the reader needs a program;
- `sim`: the simulation that the problem uses;
- `source`: a reference key.

Each problem and each check has an `answer` in `solutions.md`. Levels 1 and 2 have a `solution`, level 3 has a `hint`:

```markdown
::: answer chk:red-cell-nucleus
No. It has no genes to copy into RNA.
:::

::: answer exr:yeast-night
64 times as many.
:::

::: solution exr:yeast-night
Nine hours are 540 minutes, or six doublings. Six doublings give $2^6 = 64$.
:::

::: hint exr:largest-cell
Compare the time that a protein needs to cross the cell with the time between two divisions.
:::
```

`bhb check` gives S004 for a missing or wrong `level` or `kind`, E005 for a problem with no solution (levels 1 and 2), no hint (level 3) or no answer, E002 for a second answer, solution or hint, and E006 for a `sim=` with no folder `sims/<code>/<name>/`. A missing answer is a warning until bhb 0.2.0, and then a fault.

### Figures

```markdown
::: figure fig:cube-strip {fig=c1-02-cube-strip width=0.8}
The large cube has eight times the volume of the small one, and only four times the surface.
:::
```

`fig` names the figure program in `figs/<code>/`, or the record of an image in `images/<code>/` from bhb 0.3.0. `width` is a share of the text width, from 0.1 to 1. `interactive=<name>` names a moving figure of the site. The body is the caption.

Each figure has alt text, for readers who cannot see the picture. `bhb` takes it from `alt="..."` on the block when it is there, else from `ALT` in the figure program, `@figure(..., alt=ALT)`. Put `ALT` in each new figure program. In a translation, the file of labels of the program, `i18n/<lang>/figs/<code>/<name>.yaml`, translates `ALT` as it translates the other words. A translated page may also put its own `alt="..."` on the block. A figure with no alt text is F006.

### A statement without Lean

A statement that has no Lean tie on purpose carries the reason, as the law and the model above do: `lean="none: an empirical law; the evidence is the lab"`. The box itself has one line and an empty body:

```markdown
::: lean thm:random-mating
:::
```

## 6. Numbers, units and constants

- **`\num{id}`** writes a measured number of a living thing from `numbers.yaml`, with its unit and the decimal mark of the language: `\num{ecoli-length}` (from bhb 0.2.0). The page of the site shows the full record on a tap. In print, the sentence names the organism and the condition. Until bhb 0.2.0, write the number with `\qty` and cite its source in the same sentence.

  ```yaml
  - id: ecoli-length
    value: 2
    low: 1
    high: 4
    unit: µm
    organism: escherichia-coli
    condition: growing cells; the length depends on the food
    method: light microscopy
    year: 2015
    source: milo2015
    grade: rule of thumb   # measured, estimated or rule of thumb
  ```

  An entry has a value or a range, and always its unit, organism, method, year, source and grade. `tissue`, `condition` and `bnid` (the number of the entry in BioNumbers) stand where they apply. `bhb` writes the field `use`. An entry with no organism or no source is a fault.
- **`\qty{value}{unit}`** writes a number with its unit: `\qty{37}{°C}`. It works in the prose and in the mathematics. `bhb` sets the space and the decimal mark (a comma in Vietnamese). Write the value with a point in all languages.
  - The value: `9.81`, `-1.5e-3`, `6.02e23`, `6.02\times10^{23}`, `9.807(3)` with the uncertainty in the last digits, or a bare power of ten, `10^4`. A bare power of ten has one significant digit: write `\qty{1.0e4}{}` for two.
  - The unit: SI symbols with SI prefixes, or the prefix macros, as `\micro m`. A space, `*`, `.` or `\cdot` multiplies; `/` divides by the unit or the bracket after it; an exponent is an integer or a fraction: `m^2/s`, `J/(mol K)`, `s^-1`, `mol/L`, `°C`, `%`.
  - A pure number or a count has an empty unit: `\qty{0.25}{}`.
  - Write a number with its unit in a `\qty`, not as `$t = 20$ min`. The dimension check does not read a unit word after the dollar.
- **`\qtyrange{from}{to}{unit}`** writes a range of a quantity: `\qtyrange{5.5}{10}{µm}` prints "5.5 to 10 µm", and "5,5 đến 10 µm" in Vietnamese. The two values and the unit have the same form as in `\qty`. It needs `bhb` 0.2.2.
- **`\ang{value}`** writes an angle in degrees: `\ang{137.5}` prints "137.5°".
- **`\unit{unit}`** writes a unit with no number, as `$\unit{1/s}$`. The unit has the same form as that of `\qty`.
- **`\const{key}`** writes a physical constant of `constants.yaml` by its key, with the value and the unit: `\const{R}`, `\const{N_A}`, `\const{F}`. The level of the volume gives the significant digits: 2 in an elementary volume, 3 in a middle volume, 4 in a high school volume, and all the digits with the uncertainty above. `\const[4]{R}` asks for 4 digits, and `\const[full]{R}` for all of them.
- **A number typed by hand that is the value of a known constant** is U008: write `\const{key}`. A number with a unit is compared only with the constants of the same dimension, in SI units.
- **`quantities.yaml`** gives each symbol its name, in plain words with no formula, and its dimension in the seven base dimensions of ISO 80000. The units check uses it on each display and each inline relation. The notation file of the shelf (`notation/C.yaml` for C1) comes first: it gives the meaning of a symbol, and `quantities.yaml` gives the dimension of that meaning. An entry whose home is a chapter holds only in that chapter and in the chapter folders of its optional field `chapters`. With `global: true` it holds everywhere. A symbol with a mark takes its own entry first, else the entry of its letter, and a dot is a time derivative. A clash is a clash only inside one shelf.
- **The table of the quantities.** A back matter file (`99-back/`) can hold the table of the quantities of the volume. Write the block with nothing in it, and `bhb` fills it from `quantities.yaml`, with one heading for each chapter:

  ```markdown
  ::: quantities
  :::
  ```

  A block outside `99-back/`, with a title or attributes, or with text in it is S004. The Vietnamese names come from `i18n/vi/quantities.yaml`, a map from the English name to the translated name, else from the glossary, else they stay in English in italics.
- **Fixed symbols.** $c$ for a concentration, $D$ for a diffusion coefficient, $N$ for a number of individuals or cells, $r$ for a growth rate, $K$ for a carrying capacity, $K_\mathrm{M}$ and $V_\mathrm{max}$ for an enzyme, $p$ and $q$ for allele frequencies, $s$ for a selection coefficient, $R_0$ for the basic reproduction number.
- **The codes.** U001: an entry of `quantities.yaml` is not right. U002: a symbol is in neither `quantities.yaml` nor `constants.yaml`. U003: two sides or two terms have different dimensions. U004: the argument of a function, or an exponent, is not a pure number. U005: a `\qty` or a `\unit` does not parse. U006: an entry of `constants.yaml` is not right. U007: a `\const` names no constant, or its option is wrong. U008: a number typed by hand is the value of a constant. The U codes and N001 to N003 are faults.
- **An allowance.** When a check is wrong for a line, put `<!-- bhb:allow U003 reason -->` on the line before it. The reason is required. It allows that code on the next line only; for a display on several lines, put it before the line with the `$$`. Give more codes with commas. Use it, for example, for an allometric law such as $B = 3.4\,M^{0.75}$, whose number holds only for watts and kilograms. An allowance that allows nothing is a warning. `bhb check --allowed` lists the allowances.

## 7. Data, simulations and code

- **A data set** lives in `data/<code>/<name>/` with `fetch.py`, `SHA256SUMS`, `LICENSE.md` (the licence, the page where it was read, and `licence_checked_on`), `CITATION.md` and `extract/` (under 2 MB). A figure or a lab names it by `<name>`. A lab works from the extract, with no network.
- **A simulation** lives in `sims/<code>/<name>/` with `main.go`, a `_test.go` file and a short README. The Go module is `github.com/tamnd/biology-handbook/sims`. Shared models are in `sims/lib/`.
- **A Go listing** names a file of `examples/` and a region: ```` ```go file=examples/G1/cross/cross.go region=count ````. The region stands between the lines `// region count` and `// endregion` of the file. The text of the listing is the text of the region, and `bhb` checks that the two are the same (X001).
- **Lean appears only through `::: lean` boxes** and the appendix "How to read Lean" ([lean.md](lean.md)).

## 8. Terms, names, concepts and the index

- **`**term**` in bold marks the home of a concept.** The term must match a concept in `concepts/<shelf>.yaml` whose home is this section. A concept without its bold term at the home is a fault.
- **Each bold term goes to the index and the glossary of the volume.** It counts for the name budget (from bhb 0.2.0).
- **Other index entries use a span:** `[ribosome]{.idx}` or `[membrane]{.idx sub="of a vacuole"}`.
- **A recall of a concept** uses `[[osmosis]]` or `[[ribosome|ribosomes]]`. A forward reference is `[[meiosis>]]`.
- **A species** has its scientific name in italics, in full: `*Escherichia coli*`. From bhb 0.2.0 the name must be in `organisms.yaml`, and `bhb` prints it in full at the first use in a chapter and as *E. coli* after that.
- **A gene symbol** is in italics, and its protein is upright: `*TP53*` and `p53`. From bhb 0.2.0 each symbol must be in `molecules.yaml`, in the style of its species.
- **A concept or theorem of a sibling** is named with its volume code, as `math3:N1` or `physics3:F1`, and linked to its home there (K19).

## 9. Cross references and citations

- **`@law:fick`** prints "Law 2.1". `@eq:growth` prints "(2.1)". `@fig:cube-strip` prints "Figure 2.3". `@sec:diffusion-time` prints "Section 2.4".
- **A section label comes from the file name.** A subsection gets one in braces: `## Long and flat cells {#sec:long-flat-cells}`.
- **`[@meselson1958]`** prints "[Meselson and Stahl 1958]". `[@milo2015, Chapter 1]` adds the place.
- **Each key exists in `refs/`,** with its DOI when the work has one. Each work in `refs/` is cited at least once, or the check warns.

## 10. The link to Lean

The label is the tie. In biology-lean the declaration carries `@[book "thm:random-mating"]`. In the handbook the writer writes the label and nothing else. `EDITION` pins the commit of biology-lean, and `lean/book.json` is the copy of `book.json` at that commit. [lean.md](lean.md) gives the rules.

## 11. Translations

A translated file under `i18n/<lang>/` uses this format, with the extra front matter fields `source`, `source_hash`, `translator` and `reviewed_by`. It has the same blocks, labels, attributes, display math, references and citations as its English file, in the same order ([languages.md](languages.md)).
