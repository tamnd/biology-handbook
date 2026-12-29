# Quality

This file gives how Biology 3.0 knows that a chapter and a volume are right. It gives the machine checks, the second reading, the list of biology faults, and the definition of done. A check that a program can do is done by `bhb check`, by the Go tests or by Lean. The second reading checks the rest. The reasons are in [plan/48-quality.md](plan/48-quality.md).

## 1. The machine checks

`bhb check` runs on each pull request. A fault stops the merge. `bhb` keeps the rules of Physics 3.0 (structure, labels, concepts, units, examples, Lean, problems, figures, style, budgets, translations) with their codes. A fault can be allowed in one place with a comment `<!-- bhb:allow CODE reason -->`. The release notes list each one. The last column names the milestone of [plan/49-milestones.md](plan/49-milestones.md) that brings the check.

| Check | What fails | Milestone |
| --- | --- | --- |
| Format | A block, label, reference or citation that is not in [content-format.md](content-format.md) | v0.1.0 |
| Concepts | A bold term without an entry in `concepts/`; a concept with two homes | v0.1.0 |
| Units | A display whose sides have different dimensions; exp or log of a quantity with a dimension | v0.1.0 |
| Math | A command or a character that the site or the PDF does not know (S012, S013) | v0.1.0 |
| Constants | A physical constant typed by hand | v0.1.0 |
| Examples | A worked example or an estimate whose printed result differs from the computed one | v0.1.0 |
| Lean | A Lean box without a tie; a tie with `sorry` or a new axiom at school or undergraduate level; a statement with neither a tie nor a reason (a warning until the volume is complete) | v0.1.0 |
| Style | An em dash or an en dash; a paragraph on more than one line; a banned word (a sentence of more than 35 words is a warning) | v0.1.0 |
| Budget | A chapter or a volume more than 25 percent over its pages (a warning at 10 percent) | v0.1.0 |
| Languages | A translation whose structure differs from its English file | v0.1.0 |
| Figures | A figure without its program or its alt text; a picture that does not come from the program as it is now (F003) | v0.1.0 |
| Simulations | A simulation without a program, a test or a README | v0.1.0 |
| Roadmap | The checks of [plan/roadmap/README.md](plan/roadmap/README.md) | v0.1.0 |
| Name budget | More new terms than the level allows: a warning at the limit, a fault at 25 percent over | v0.2.0 |
| Names | A species that is not in `organisms.yaml`; a gene or protein that is not in `molecules.yaml`; a symbol in the wrong style for its species | v0.2.0 |
| Evidence | A `principle` without scope or evidence; an `evidence` block without its control or its source | v0.2.0 |
| Numbers | A measured number without organism, condition and source | v0.2.0 |
| Safety | A home lab without a safety box (v0.1.0); a lab that names a thing of the "Never" list of [writing.md](writing.md), section 6; a class 3 lab for the home; a health chapter without its note | v0.2.0 |
| Policy | Marks a page that names a pathogen or a toxin, so that the author answers the five questions of [content-policy.md](content-policy.md) | v0.2.0 |
| Purpose words | A warning on "designed to", "wants to", "so that it can" and others near a living thing; a person answers it | v0.2.0 |
| Images | An image without licence, credit or source; a changed image whose licence does not allow it; a micrograph with no scale bar | v0.3.0 |
| Pictures | A strip whose numbers differ from its text; a real thing with no scale; fewer than two thirds of the pictures of the level | v0.3.0 |
| Data | A data folder without script, checksums, licence or citation; an extract over 2 MB | v0.3.0 |

The tables below give every rule code of `bhb check`, grouped by family. `bhb rules` writes them, so they stay the list of the tool.

<!-- bhb rules: begin. `bhb rules` writes this part; do not change it by hand. -->

### Structure (S)

| Code | Check | Level |
| --- | --- | --- |
| S001 | Each volume, chapter and section file exists as `series.yaml`, `volume.yaml` and `chapter.yaml` list it, and nothing else is in content/ | fault |
| S002 | Each chapter has the parts of its anatomy ([writing.md](writing.md), section 3); the opening has a figure, then the list of goals | fault |
| S003 | The front matter and the YAML files (volumes, chapters, concepts, notation, languages, `lean/book.json`) parse and match their schemas | fault |
| S004 | Only the Markdown forms of [content-format.md](content-format.md): no raw HTML or LaTeX, no footnote, no image, no page break, and each block is known and closed | fault |
| S005 | One paragraph is one line; no tab, no trailing space, and a final newline | fault |
| S006 | Each `$` opens or closes inline math as pandoc reads it, so that the page prints no dollar sign | fault |
| S007 | No curly quote in the braces of pandoc attributes, as `{.idx sub=“...”}`, which pandoc prints as text | fault |
| S008 | solutions.md has nothing outside its solution, hint and answer blocks but headings and comments, because the build drops it | fault |
| S009 | Math uses only the commands of the MathML table | planned |
| S010 | The tables of the rules in docs/quality.md are the list of bhb (`bhb rules`) | warning |
| S011 | No bare bar in the inline math of a row of a pipe table, which GitHub reads as the end of the cell: write `\lvert` and `\rvert`, or `\mid` | fault |
| S012 | Math has no character that KaTeX does not take in math mode with the strict settings of the site, as the µ of `\mathrm{µF}`: write `\mu`, put words in `\text{...}` and a unit in `\qty` | fault |
| S013 | Math uses only commands that both KaTeX and the LaTeX of the PDF know, the macros of bhb (`\qty`, `\unit`, `\const`) and the macros of the notation registry; the text outside math uses only the macros of bhb | fault |
| S014 | No double-encoded UTF-8: UTF-8 that was read as cp1252 or Latin-1 and written again, as the two characters U+00C3 U+00B4 for "ô" (a lone U+00C3, a Vietnamese capital letter, is no fault) | fault |
| S015 | The summary of a chapter has at least one item (a list item or a paragraph) for each section of the chapter | warning |

### Labels and references (R)

| Code | Check | Level |
| --- | --- | --- |
| R001 | Each label is unique in the book and has the prefix of its kind | fault |
| R002 | Each `@label` exists, and a solution, a hint or an answer names an exercise or a check | fault |
| R003 | A released label is not removed (the list of released labels is in `.bhb/labels-released.txt`) | fault |
| R004 | Each figure is referenced in the text before it appears | warning |
| R005 | Each citation key exists in `refs/` (fault); each record is cited (warning) | fault, warning |
| R006 | Each record of `refs/` parses and has the name of its file (fault), and has a title, a year, the authors, a way to find the work and only the fields of the schema (warning) | fault, warning |
| R010 | In a draft volume, an `@label` that names no label yet: an open reference | warning |
| R011 | No kind word right before a reference that prints it again, as "Theorem @thm:x" | warning |

### Concepts and notation (C)

| Code | Check | Level |
| --- | --- | --- |
| C001 | Each bold term is the term of a concept whose home is that section | fault |
| C002 | Each concept homed in a volume has its bold term at its home and is in the `concepts` of its chapter; a home that is not written yet is a warning | fault, warning |
| C003 | No concept used with `[[...]]` before its home in the reading order, unless marked forward | fault |
| C004 | The prerequisites of a chapter in the text match the concept graph | planned |
| C005 | The concept graph has no cycle, and each prerequisite concept exists | fault |
| C006 | A volume uses only concepts from itself and its prerequisite volumes (forward references excepted), and no reference names a Link section | fault |
| C007 | Each symbol in the symbol table of a chapter is in the notation registry, and each new symbol of the chapter is in its table (fault); a symbol of the registry has a macro (warning) | fault, warning |
| C008 | A symbol is not used with two meanings in one scope (from the registry) | fault |
| C009 | Open promises: forward references to concepts with no home | listed |

### Units, quantities and constants (U)

| Code | Check | Level |
| --- | --- | --- |
| U001 | Each entry of `quantities.yaml` has a symbol, a name, a dimension, a unit of that dimension and a home, once for each home | fault |
| U002 | Each symbol of a checked formula is in `quantities.yaml` or `constants.yaml` | fault |
| U003 | The sides of each relation and the terms of each sum have the same dimension | fault |
| U004 | The argument of exp, log, sin and the other functions, and each exponent, is a pure number | fault |
| U005 | Each `\qty{value}{unit}` has a number and a unit of SI symbols, and each `\unit{unit}` a unit of SI symbols | fault |
| U006 | Each entry of `constants.yaml` has a symbol, a name, a value, an uncertainty or `exact`, an SI unit, a source and a version | fault |
| U007 | Each `\const{key}` names a constant of `constants.yaml`, with no option or a number of digits or `full` | fault |
| U008 | A number typed by hand is not the value of a constant of `constants.yaml` | fault |

### Computed examples (N)

| Code | Check | Level |
| --- | --- | --- |
| N001 | Each printed result of an example or an estimate can be computed from the inputs of its block | fault |
| N002 | Each printed result of an example is the computed one at the printed precision | fault |
| N003 | Each printed result of an estimate is within a factor of 3 of the computed one | fault |
| N004 | A printed value with = of a symbol that the block computed, in the same unit, that is not the computed value is a new value of the symbol, marked with an allow, and not a wrong restatement | warning |
| N005 | A printed result of an example that is the computed one is also the value of the numbers of the page in the same relation, at the printed precision; in the solutions and the labs, a side with only numbers gives the printed value after it | warning |

### Lean (L)

| Code | Check | Level |
| --- | --- | --- |
| L001 | Each formal statement has a tie in `book.json` or a reason `lean="none: ..."`: a warning when there is neither, a fault for an empty reason or for a tie and a reason | fault, warning |
| L002 | Each tie names a label of a matching kind in its volume: a warning when the label does not exist, a fault for the wrong kind or volume | fault, warning |
| L003 | At the school and undergraduate levels, each tied declaration has a complete proof and only the three standard axioms | fault |
| L004 | At the graduate and research levels, a statement-only tie (`def ... : Prop`) | warning |
| L005 | `lean/book.json` is clean and comes from the commit pinned in `EDITION`, with the same Lean and Mathlib; a pin that is still pending is a warning | fault, warning |
| L006 | Each Lean box names a tied label (fault; a warning while there is no `lean/book.json`); a section with tied formal statements has a box, at each level but elementary (warning) | fault, warning |

### Exercises (E)

| Code | Check | Level |
| --- | --- | --- |
| E001 | Each chapter has at least 15 exercises, at least 3 at each of the levels 1 to 3 | planned |
| E002 | A problem has at most one answer, one solution and one hint | fault |
| E003 | No answer inside the text of an exercise | planned |
| E004 | Each Lean exercise has its statement in the library `Exercises` and its solution in `Solutions` of biology-lean | planned |
| E005 | Each problem has an answer in `solutions.md`; a problem of level 1 or 2 has a solution, and a problem of level 3 has a hint (a problem with no answer is a warning until bhb v0.2.0) | fault |
| E006 | The `sim=` of a problem names a simulation in `sims/<code>/<name>/` | fault |

### Figures (F)

| Code | Check | Level |
| --- | --- | --- |
| F001 | Each `fig=` names a figure program that exists | fault |
| F002 | Each figure program is used in the text | planned |
| F003 | The picture beside each figure program comes from the program as it is now, and its record has the labels of the figure blocks of the text; with `--lang`, the picture of the language comes from the program and from its sidecar as they are now (the `sidecar` hash of its record). A picture with no record of its program, or a picture of a language with no hash of its sidecar, is a warning | fault, warning |
| F004 | Figures for each 1000 words of the chapter, against the target of the volume plan | planned |
| F005 | Text in a figure uses only symbols of the notation registry | planned |
| F006 | Each figure has alt text: `alt=` on the block, or the alt of its program; in a translation, the sidecar of the program translates it (a warning until M1 is released in v0.5.0, then a fault) | warning |
| F007 | Each label of a figure prints at 8.9 pt or more in the PDF (9 pt as drawn), and the tick numbers of a picture with no other text at 7.9 pt or more (8 pt as drawn): a picture that is wider than the place of its block (`width=` times the text block of 5.35 in) is set at that width, and its text shrinks with it; with `--lang`, the pictures of the language. The pictures of `figs/<code>/small-labels.yaml` are allowed until their program changes; an entry that holds no more is a warning | fault |

### Style (W)

| Code | Check | Level |
| --- | --- | --- |
| W001 | No em dash, no en dash, no ellipsis character | fault |
| W002 | No word of the banned list | fault |
| W003 | No sentence longer than 35 words | warning |
| W004 | The passive voice in at most 25 percent of the sentences of a file | warning |
| W005 | No word of the list of informal words ("a lot", "kind of", "stuff") | warning |
| W006 | No word that the banned list bans in one sense only, used in that sense | warning |
| W007 | Spelling against a word list of US English plus the words of the registries | planned |
| W008 | No subscript such as `S_4` in a box title outside `$...$` and backticks, because the PDF prints the underscore | warning |

### Budgets (B)

| Code | Check | Level |
| --- | --- | --- |
| B001 | Pages of a chapter against its budget: a warning at 10 percent over; a fault at 25 percent over, from the pages of a build | fault, warning |
| B002 | Pages of a volume against its budget, by the same rule | fault, warning |

### Translations (I)

| Code | Check | Level |
| --- | --- | --- |
| I001 | A translated file has the structure, the references and the front matter of its English file; a difference is a warning when the file is behind English | fault, warning |
| I002 | The bold term at the home of a concept is the term or a form of the language in the registry, and a concept reference has a term in the language | warning |
| I003 | The strings of a language agree with the English strings | fault |
| I004 | No word of the banned list of the language | fault |
| I005 | The text of a translation is in Unicode NFC | fault |
| I006 | Each label of a figure of a translated volume is in the sidecar of its program, and each entry of a sidecar is a label of its figures | warning |
| I007 | A unit name in a translation has the written form of the language (bhb/i18n/<folder>/units.yaml): in Vietnamese culông, niutơn, héc, kilô-, micrô-, not coulomb, newton, hertz, kilo-, micro- | fault |
| I008 | A number in the prose of a translation has the decimal mark of the language: in Vietnamese 1,176, not 1.176 (bhb/i18n/<folder>/numbers.yaml) | warning |

### The web reader (P)

| Code | Check | Level |
| --- | --- | --- |
| P001 | The web reader makes the pages of each volume, in English and in each language of the site | fault |
| P002 | The blurb of a volume in the plan ("Why read it.") is one the site can show: paired `$`, closed braces, TeX only inside `$...$`, and no dash | fault |

### Code listings (X)

| Code | Check | Level |
| --- | --- | --- |
| X001 | A Go listing names `file=` and `region=` of a file in `examples/`, and is a copy of that region | fault |

### Science blocks (K)

| Code | Check | Level |
| --- | --- | --- |
| K001 | The evidence of a law names an experiment or a lab that exists (fault); a law with no evidence is a warning | fault, warning |
| K002 | An experiment cites its source | fault |
| K003 | A simulation names its program with `sim=`, and `sims/<code>/<name>/` has `main.go`, a test and a `README.md` | fault |
| K004 | A misconception refers to the section or the lab that settles it | fault |
| K005 | A state of a question is in a research volume, has a date and cites its sources | fault |
| K006 | The `interactive=` of a figure or a simulation names a moving figure of the registry `site/figures/` of bhb or of `interactive/` of the handbook (a name that is not there yet is a warning until M1 is released, and the page shows the still picture), and each folder of `interactive/` holds a `figure.yaml` and a `figure.js` that pass their checks (fault) | fault, warning |
| K007 | A model lists its assumptions, and a section tests it | planned |
| K008 | The test of each simulation passes | planned |
| K009 | An experiment names its data source when the reader uses the data | planned |
| K010 | A principle has a `scope=`, and its `evidence=` names an evidence block or a data lab that exists (fault); a principle with no `evidence=` is a warning | fault, warning |
| K011 | A mechanism has steps with the numbers 1, 2, 3 in order and a figure strip with one panel for each step (fault); a strip whose program has no `PANELS =` line is a warning | fault, warning |
| K012 | An evidence block has its six parts in order, with a control (or an observation with the reason that no control was possible), and cites its source | fault |
| K013 | An organism card names a species of `organisms.yaml`, and its `fig=` names a figure | fault |
| K014 | A case cites a source, and in a health volume it says that it is not medical advice | fault |
| K015 | A field activity says how the reader leaves the place as it was | warning |
| K016 | A tree has a Newick file in `data/<code>/<name>/extract/`, a source, and support values or the words that say that there are none | fault |
| K017 | A comparison has two or more things in its first row, and a text in each cell | fault |

### Safety (H)

| Code | Check | Level |
| --- | --- | --- |
| H001 | A home lab and a field activity have a `::: safety` block, and a safety block has text | fault |
| H002 | In an elementary or a middle volume, an activity or a home lab with heat, a sharp tool, small parts, or water and electricity has `adult=true` (With an adult) | fault |
| H003 | An activity or a home lab uses nothing from the never list of section 41.6 of `docs/plan/41-experiments.md` (mains, high voltage, strong acids, pressure vessels and others) | fault |

### Organisms (T)

| Code | Check | Level |
| --- | --- | --- |
| T001 | Each entry of `organisms.yaml` has an id, a scientific name, a number of the taxonomy (or a note that says why it has none) and only fields that bhb knows, and no two entries are one species (fault); the entries are in the order of their ids (warning) | fault, warning |
| T002 | The `taxid` of each species is in the pinned extract `data/pins/taxonomy.tsv`, with the same name there or with that name in `other_names` | fault |
| T003 | Each species in italics in the text is in `organisms.yaml`, and a short form names one species | fault |
| T004 | The scientific name of a species is in italics in the text | fault |
| T005 | A chapter names a species with the name of `organisms.yaml` before it uses an older name | warning |

### Molecules (M)

| Code | Check | Level |
| --- | --- | --- |
| M001 | Each entry of `molecules.yaml` has an id, a kind, a name, a hint and the identifiers of its kind, a gene or a protein has a species of `organisms.yaml`, and no two entries have one identifier (fault); the entries of a kind are in the order of their ids (warning) | fault, warning |
| M002 | Each gene symbol of `molecules.yaml` is in the style of its species, as TP53 in people and Trp53 in mice | fault |
| M003 | The UniProt accession, the HGNC number and the PubChem number of each molecule are in the pinned extracts of `data/pins/`, and agree with its gene, species, length, name and formula | fault |
| M004 | Each gene symbol in italics in the text is in `molecules.yaml`, with the same capital letters | fault |
| M005 | A protein and a small molecule are upright in the text | fault |

### Measured numbers (Q)

| Code | Check | Level |
| --- | --- | --- |
| Q001 | Each entry of `numbers.yaml` has a value or a range, a unit, a method, a year and a grade that bhb can read (fault), and a range and a condition (warning) | fault, warning |
| Q002 | Each number of `numbers.yaml` has a source in refs/, and a species of `organisms.yaml` or a condition that says what was measured | fault |
| Q003 | Each `\num{id}` names an entry of `numbers.yaml`, with no option, `range` or `full`, and stands in mathematics only when the entry has a value | fault |

<!-- bhb rules: end -->

`scripts/ci.sh` runs the same steps as CI: the roadmap checks, the dash check, the Go tests and `bhb check` at the version that `EDITION` pins. The figures and the books build on a server (K23).

### Lean side

biology-lean has its own checks ([lean.md](lean.md)): the build, no `sorry`, the list of axioms, the import rules between volumes, and `bookexport`. Its CI runs them on each pull request.

## 2. The second reading

Each chapter has a second reader before its volume reaches its minor release. The second reader knows the biology at the level of the volume and did not write the chapter. A reviewer agent can read first. A person then reads the parts that the agent marks. A person always reads the first-year volumes, the health volumes and the pictures of anatomy before v1.0.0.

The second reader does seven things and writes the result in the pull request:

1. Reads the chapter as the reader of the level would. Marks each place where that reader stops, each term that is not needed, and each page that needs a picture.
2. Checks each picture against a reference: the parts, their places, their sizes, and the hand of the helix.
3. Opens the source of each evidence block, and checks that the result is what the text says.
4. Checks the scope of each general statement: is it true outside the example?
5. Works the examples and one problem of each kind, without the solution.
6. Does the lab with the listed kit, or runs the data lab from the extract.
7. Reads each Lean box against its words.

Each finding is a line with the place and a proposal. A finding on the biology is fixed before the merge or becomes a `doubt` issue. A finding on safety is fixed before the merge. A finding under the content policy goes to the private channel of `SECURITY.md`, not to a public issue.

## 3. The list of biology faults

The checks and the second reader look for these faults. Each fault found in a release is added here with an example.

| Fault | Example |
| --- | --- |
| Purpose in evolution | "Giraffes grew long necks to reach leaves" |
| A ladder of life | "Lower animals"; "humans evolved from chimpanzees" |
| A tree read wrongly | Closeness read from the order of the tips; a living species placed at a node |
| One gene, one trait | "The gene for intelligence"; tongue rolling as a simple Mendelian trait |
| Dominant read as common or strong | "The dominant allele will spread" |
| Selection as the only cause | A difference between species with no test against drift |
| Good of the species | "Lemmings give their lives for the group" |
| Wrong energy story | "ATP stores energy in a bond that releases it when it breaks"; "plants get their mass from soil" |
| Wrong picture | Blue blood in veins; a left-handed DNA helix; an empty cell; a map of tastes on the tongue |
| A number without its owner | "A cell has 20,000 genes"; "ten times more bacteria than human cells in the body" |
| From mouse to human in one step | "Cures cancer" from a mouse study |
| A link told as a cause | "Eating X lengthens life" from a survey |
| Relative risk with no counts | "Doubles the risk" |
| Old knowledge | "Junk DNA has no function at all" with no debate; left-brain and right-brain people; five kingdoms as the tree of today |
| A famous result that did not hold | A retracted paper, or a study that failed replication, told as a fact |
| A history myth | The finches as the moment of discovery; Rosalind Franklin left out or told as a legend |
| Race as biology | Human groups told as separate kinds; ancestry given as a cause with no evidence |
| A picture that is not true | An invented cell; a stain colour shown as real; a stolen image |
| An unsafe lab | Swabs of a phone grown on an open plate; blood typing among friends |
| A dual-use detail | Anything that [content-policy.md](content-policy.md) lists as never printed |
| Medical advice | A dose; "you should take"; "you do not need a doctor" |

## 4. Definition of done

**A chapter is done when:**

1. all machine checks pass;
2. the second reader has done the seven things of section 2, and each mark is fixed or answered in the pull request;
3. it has at least the pictures of its level, and a reader who sees only the pictures and captions can tell the story of the chapter;
4. the lab was done once with the listed kit, or the data lab runs from the extract on a clean clone;
5. the Vietnamese text exists and passes `bhb check --lang vi`;
6. no `doubt`, `safety` or `biosecurity` issue on the chapter is open.

**A volume is done when:**

1. all its chapters are done;
2. it has its front matter (how to use the book, prerequisites, the map, the kit, the data sets, "Before you begin", and the `state` month for graduate and research volumes), its index, its glossary with roots, its answers and its picture credits;
3. the PDF, the EPUB and the web pages build from one commit on a server;
4. its page count is within budget, or its plan records the new budget and the reason;
5. the release notes list the open questions that the volume leaves.

## 5. Measures

The pull request of a chapter gives these measures in its template:

| Measure | Target |
| --- | --- |
| Pictures, and real images among them | The bar of [writing.md](writing.md), section 10 |
| New terms | Within the name budget of the level |
| Main claims with evidence | 100 percent |
| Measured numbers with organism, condition and source | 100 percent |
| Kinds of problems | At least five of the seven in each chapter |
| Home labs tried by a second person | 100 percent, or the label "simulated data" |
| Data labs that run from the extract | 100 percent |
| Simulations with a passing test | 100 percent |
| Vietnamese files | All files, with the same structure |

## 6. The yearly review and errata

- **Once a year,** the graduate and research volumes are read for their "Recent research" parts. Each claim is checked against the literature, the lists of retracted papers and new replications. The `state` month moves (K25).
- **Once a year,** the taxonomy pin moves, and the names that changed get a note. The licences of data and images are read again.
- **Before each release,** the cited papers are checked for corrections and retractions. A new retraction stops the release until a person reads it.
- **Each December,** the content policy is read again.
- **An error report** is an issue with the label `kind/fix`, with the volume, the page and the version. A safety report uses the label `safety` and comes before other work.
- **An erratum on the biology** gets a fix in the next patch release and a line in the errata list of the volume.
