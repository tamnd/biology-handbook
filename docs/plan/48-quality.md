# 48. Quality

This file gives how Biology 3.0 makes sure that each volume is right and easy to learn from: the checks that a machine runs, the second reading, the list of biology faults that both look for, the words for people, and the definition of done.

## The checks that a machine runs

`bhb check` runs on each pull request. A failed check stops the merge.

| Check | What fails |
| --- | --- |
| Format | A block, label, reference or citation that is not in the content format |
| Concepts | A bold term without an entry in `concepts/`; a concept defined in two homes; a term used before its home in the reading order |
| Name budget | A section or a chapter with more new terms than its level allows (40-the-chapter.md); a warning at the limit, a failure at 25 percent over |
| Names | A species that is not in `organisms.yaml`; a gene or a protein that is not in `molecules.yaml`; a gene symbol in the wrong style for its species |
| Evidence | A `principle` without a scope or without evidence; an `evidence` block without its control or its source |
| Numbers | A measured number without its organism, condition and source; a constant typed by hand |
| Examples | A worked number that does not match the number computed from its inputs |
| Units | A displayed equation whose sides have different dimensions |
| Data | A data folder without its script, checksums, licence or citation; an extract over 2 MB |
| Pictures | The list of 42-figures-and-code.md, section 42.9 |
| Simulations | A Go test that fails; a simulation without a test |
| Lean | A Lean box without a tie; a tied statement with `sorry` or a new axiom at the school or undergraduate level; a statement with neither a tie nor a reason |
| Safety | A lab without a safety box; an item from the list of things that are not allowed; a health chapter without its note |
| Style | An em dash or an en dash; a banned word; a paragraph that is not one line; a sentence over the length limit of the level |
| Purpose words | "in order to", "so that it can", "wants to", "tries to", "designed to", "evolved to" near a living thing: a warning that a person must answer |
| Budget | A chapter or volume over its page budget by more than 25 percent |
| Languages | A translation whose structure differs from the English |
| Roadmap | The checks of roadmap/README.md |

## The second reading

Each chapter has a second reader before its volume reaches its minor release: someone who knows the biology at the level of the volume and did not write the chapter. From phase 2 on, a reviewer agent reads first, and a person reads the parts that the agent marks. The first-year volumes, the health volumes and the anatomy pictures are always read by a person before v1.0.0 of the handbook.

The second reader does seven things:

1. Reads the chapter as the reader of the level would, and marks each place where that reader would stop, each term that is not needed, and each page that has no picture and should have one.
2. Checks each picture against a reference: are the parts there, in the right place, at the right size, with the right hand of the helix?
3. Opens the source of each evidence block and checks that the result is what the text says.
4. Checks the scope of each general statement: is it true outside the example?
5. Works the examples and one problem of each kind without looking at the solution.
6. Does the lab with the listed kit, or runs the data lab from the extract.
7. Reads each Lean box against its words.

## The list of biology faults

The checks and the second reader look for these. The list grows: each fault found in a release is added with an example.

| Fault | Example |
| --- | --- |
| Purpose in evolution | "Giraffes grew long necks to reach leaves"; "bacteria become resistant to survive the drug" |
| A ladder of life | "Lower animals"; "humans evolved from chimpanzees"; "living fossils have not evolved" |
| A tree read wrongly | Closeness read from the order of the tips; a living species placed at a node |
| One gene, one trait | "The gene for intelligence"; eye colour or tongue rolling as a simple Mendelian trait |
| Dominant read as common, strong or good | "The dominant allele will spread" |
| Selection as the only cause | A difference between species explained by selection with no test against drift |
| Good of the species | "Lemmings give their lives for the group"; wolves that weed out the weak "for the herd" |
| Wrong energy story | "ATP stores energy in a high-energy bond that is released when it breaks"; "plants breathe in at day and out at night"; "respiration is breathing"; "plants get their mass from soil" |
| Wrong picture | Blue blood in veins; a left-handed DNA helix; an empty cell; one mitochondrion shaped like a bean; tongue taste map; electrons that circle like planets |
| A number without its owner | "A cell has 20,000 genes"; "there are ten times more bacteria than human cells in the body" |
| From mouse to human in one step | "Cures cancer" from a mouse study; a cell line result told as a fact about people |
| A link told as a cause | "Eating X lengthens life" from a survey |
| Relative risk alone | "Doubles the risk" without the counts |
| Old knowledge | "Junk DNA has no function at all" or "80 percent of the genome is functional", both without the debate; triune brain; left-brain and right-brain people; five kingdoms as the current tree |
| A famous result that did not hold | A study that failed replication, a retracted paper, told as a fact |
| A history myth | Darwin's finches as the moment of discovery; Mendel as unknown to all; Rosalind Franklin left out or told as a legend; Fleming alone |
| Race as biology | Human groups told as separate kinds; ancestry used as a cause without the evidence |
| A picture that is not true | An invented cell, a stolen image, a stain colour shown as real |
| An unsafe lab | Swabs of a phone grown on an open plate; blood typing among friends; foraging mushrooms to eat |
| A dual-use detail | A step, a change or a source that helps someone to make or spread a pathogen or a toxin |
| Medical advice | A dose, a "should take", a "you do not need a doctor" |

## Words for people

1. Say the person first and the disease second. Use the words that people with the condition use, when they agree on them.
2. Sex, gender, and differences of sex development are told exactly and kindly. The biology of sex in nature is wide (temperature, chromosomes, size, order of life), and the text shows it.
3. Ancestry, population and ethnic group are three words with three meanings. "Race" is used only where the text speaks about its history or its effects in society and medicine.
4. Body weight, disability, mental illness, addiction and suicide are told without blame. A chapter on suicide or self-harm names places to get help.
5. People whose bodies or cells were used are named with respect and with what happened to them: Henrietta Lacks, the men of the Tuskegee study, the women of the first operations of J. Marion Sims.

## Definition of done

**A chapter is done when:**

1. all machine checks pass;
2. the second reader has done the seven things above, and each mark is fixed or answered;
3. it has at least the pictures of its level, and a reader who sees only the pictures and captions can tell the story of the chapter;
4. the lab has been done once with the listed kit, or the data lab runs from the extract on a clean clone;
5. the Vietnamese text exists and passes its check;
6. no `doubt`, `safety` or `biosecurity` issue on the chapter is open.

**A volume is done when:**

1. all its chapters are done;
2. it has its front matter (how to use this book, prerequisites, the map of the book, the kit, the data sets, the `state` month), its index, its glossary with roots, its answers and its picture credits;
3. the PDF, the EPUB and the web pages build from one commit;
4. its page count is within budget, or the plan records the new budget and the reason;
5. the release notes list the open questions that the volume leaves.

## The yearly review

Once a year the graduate and research volumes are read for their "Recent research" parts. Each claim is checked against the literature, against the lists of retracted papers, and against new replications. The taxonomy pin moves, and names that changed are updated with a note. The coverage tables are checked against the current list of subject areas.
