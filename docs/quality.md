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
