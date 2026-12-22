# The writing standard

This file is the standard for the text of Biology 3.0. Each writer, human or agent, reads it before a chapter. `bhb check` enforces the rules that a program can check. The second reading ([quality.md](quality.md)) checks the rest. The reasons are in the plan: [plan/40-the-chapter.md](plan/40-the-chapter.md), [plan/41-experiments.md](plan/41-experiments.md), [plan/42-figures-and-code.md](plan/42-figures-and-code.md), [plan/44-numbers-and-data.md](plan/44-numbers-and-data.md) and [plan/48-quality.md](plan/48-quality.md). Codes such as K20 name the decisions in [plan/00-README.md](plan/00-README.md). The mark **from bhb 0.2.0** stands beside a check that the toolchain does not do yet. The rule holds for the writer now.

## 1. The voice

- **Plain English in the style of ASD-STE100 (K20).** Write short sentences: at most 20 words in an instruction, at most 25 in a description. One idea for each sentence. One meaning for each word. Use the active voice where a person or a thing acts.
- **The reader is "you"; the author is "we".** "You can see the nucleus with a phone." "We count the cells in five squares." Never write "the reader" in the text.
- **No purpose.** Evolution has no aim, and a cell wants nothing. Write "Giraffes with longer necks left more young", not "Giraffes grew long necks to reach leaves". From bhb 0.2.0 a check marks words of purpose near a living thing, and a person answers each mark.
- **No ladder of life.** Nothing alive today is higher, lower or more evolved than the rest. People do not come from chimpanzees. The two share an ancestor.
- **The scope is in the sentence (K9).** Say in which organisms and conditions a statement holds. "Always" and "all living things" need a source.
- **Say what is seen and what is inferred.** "The band is at 50 kilobases" is seen. "The gene has lost a part" is inferred.
- **A link is not a cause.** Use "causes" only when an experiment or a strong design supports it. Otherwise write "goes together with".
- **Risk in plain counts.** "3 of 1,000 people, and 2 of 1,000 without it", never only "50 percent more".
- **Data support or rule out an idea; only mathematics proves.** Never write that an experiment proves a principle.
- **Honest about the open.** When biologists do not know, say so, and say what could settle it.
- **No hype and no false ease.** The wonder comes from the living thing, not from the adjectives.
- **No dashes.** No em dash (U+2014) and no en dash (U+2013). Ranges use "to": "pages 3 to 7", "20 to 25 °C". A pause uses a comma, a colon, a full stop or brackets.
- **No line break inside a paragraph.** One paragraph is one line in the source.

## 2. The banned list

`bhb check` looks for the words of `style/banned.yaml` in `content/` (case-insensitive, whole words). A word that is banned in one sense only, marked "(as ...)" below, is a warning for the second reading. Each entry of the file has a reason and a replacement. The list is that of Math 3.0 with three groups for biology.

| Group | Words and phrases |
| --- | --- |
| Hype | beautiful, elegant, powerful, remarkable, striking, stunning, profound, deep (as praise), magic, magical, amazing, crucial, vital, pivotal, key (as praise), robust (outside its technical sense), seamless |
| False ease | clearly, obviously, trivially, simply, just (as "only easy"), of course, it is easy to see, it is straightforward, the reader can easily verify, needless to say |
| AI style | delve, dive into, deep dive, unpack, unlock, leverage, harness, journey, landscape, realm, tapestry, navigate, embark, foster, underscore, showcase, intricate, nuanced, multifaceted, holistic, synergy, testament, in today's world, it is worth noting, it is important to note, let us explore, in this section we will explore |
| Filler | basically, essentially, actually, really, very, quite, in order to, due to the fact that, at this point in time, a number of |
| Vague time | currently, recently, nowadays (use a year) |
| Audience | alone, without a teacher, no teacher (the reader learns with others) |
| Biology hype | revolutionary, breakthrough, miracle, mysterious, mind-blowing, weird, perfect machine, blueprint of life |
| Biology sense | higher and lower organisms, animals or plants; missing link; living fossil; primitive (of a species or a people); proves (of an experiment or data) |
| Purpose | evolved to, evolved in order to, designed to, wants to, tries to, for the good of the species |
| Forbidden marks | em dash, en dash, the ellipsis character |

A pull request that changes the list changes `style/banned.yaml` and this table together.

## 3. The chapter

### The three questions of a section

Each section answers three questions in this order (K5): **What do we see? How does it work? How do we know?** Then it can ask where else the idea appears, and how it evolved. A section that starts with a definition is a fault. The name of a thing comes after the reader has seen it and knows what it does.

### The parts

A chapter has these parts, in this order. [plan/40-the-chapter.md](plan/40-the-chapter.md), section 40.3, gives each part in full. [plan/roadmap/levels.md](plan/roadmap/levels.md) gives what changes at each level.

1. **The opening plate.** One large picture and one question that the chapter answers.
2. **Goals.** Three to six actions: "draw the four stages of mitosis and say what moves in each".
3. **Are you ready?** Three to five questions on the prerequisites, each with the section to read again.
4. **The map of the chapter.** One picture that shows how the sections join.
5. **Predict.** The reader writes a guess. The chapter comes back to it.
6. **The sections.** One idea in each, with a worked example or a case, and two or three check questions at the end.
7. **The lab.** A home lab, a field activity or a data lab (section 6).
8. **The simulation,** when a model needs one (section 8).
9. **Across scales.** Half a page that follows one thing from the molecule to the ecosystem.
10. **Wrong ideas.** The ideas that readers bring, each with the evidence that settles it.
11. **Summary.** The main statements with their scope, and the table of new terms.
12. **Recall.** Ten short questions. Three of them are on earlier chapters.
13. **Problems.** The ladder of section 9.
14. **Talk about it.** Two or three questions with no single answer, and one thing to show a friend.
15. **Notes.** History with sources, where the idea is in use, and other books.

A research chapter adds the state of the question with its date, the open problems with the experiments that may settle them, and the main papers (K25). It names preprints and results that nobody has repeated as such. A chapter longer than its budget by 10 percent gets a warning, and by 25 percent fails (K21). A chapter that needs more pages is split.

### The name budget

Biology has too many names, and a learner can drown in them. Each level has a limit for new terms. The count comes from bhb 0.2.0: a warning at the limit, a fault at 25 percent over it.

| Level | New terms for 1,000 words | New terms in one section |
| --- | --- | --- |
| elementary | 3 | 2 |
| middle | 5 | 4 |
| high | 7 | 6 |
| undergraduate | 10 | 8 |
| graduate, research | 14 | 12 |

- **The idea comes before the name.** Show the thing, say what it does, then name it.
- **A name that the book uses once is not a term.** Put it in brackets for the reader who meets it elsewhere, or leave it out.
- **One name for one thing.** Choose the plain name when two are in use, and give the other once.
- **Explain the root of a word** when it helps: *cyto* means cell.
- **The first use of a gene or a protein says what it does:** "p53, a protein that stops a damaged cell from dividing".
- **An abbreviation needs four uses in a chapter.** With fewer, write the words.

### Worked examples

There are five kinds. A chapter has at least three of them.

| Kind | What it shows |
| --- | --- |
| Number | A result with its inputs and units, as the time that oxygen takes to cross a cell |
| Figure reading | A real plot, gel or micrograph, read step by step: axes, control, result, doubt |
| Design | How to plan an experiment for a question, with its control and its number of samples |
| Chain of cause | What follows when one part changes, link by link |
| Tree or pedigree | What a tree or a family drawing says, and what it does not say |

## 4. Principles, evidence, mechanisms and models

- **Each main claim has its evidence (K7).** A `principle` block states its scope and its exceptions. It links to an `evidence` block or to a data lab.
- **An evidence block has six parts:** the question, the method, the control, the result, what the result rules out, and what stays open. When no control was possible, say so and say why.
- **A claim that rests on one paper says so.** A result in mice or in a dish is not a result about people.
- **A mechanism is a list of steps (K13).** Each step says what moves, what changes and what drives it. The steps agree with the panels of the picture.
- **Chance is a cause too.** Molecules find each other at random, and drift changes populations. Do not explain each difference by selection.
- **A model lists its assumptions first.** Then its equations, then where it fails.
- **A derivation shows each step that a reader at the level needs.** Each step that is not a direct computation names what it uses.
- **Mathematics and physics come from the siblings (K19).** Do not teach what Math 3.0 or Physics 3.0 teaches. Recall it in one sentence and link to its home.
- **Evolution is in each volume (K10).** Say how the thing came to be, when there is evidence for it.
- **Labels.** Each numbered block has a label, unique in the book. A label never changes after a release.

## 5. Units, numbers and names

[plan/44-numbers-and-data.md](plan/44-numbers-and-data.md) gives the reasons and the sources.

- **A number has an owner (K8).** Give the organism, the tissue or cell type, the condition and the source. "A cell has 20,000 genes" is a fault. From bhb 0.2.0, write `\num{ecoli-length}`, and the record comes from `numbers.yaml`.
- **No physical constant typed by hand.** Write `\const{R}` or `\const{N_A}`.
- **Write a number with its unit as `\qty{37}{°C}`.** Never type the space or the decimal comma by hand.
- **SI units with prefixes.** The dalton, the molar (M), the base pair and the degree Celsius are in use too. Blood pressure is in millimetres of mercury. The calorie appears only for food labels. Give the conversion at first use.
- **A rate says "for each what":** for each second, cell, generation, or person in a year.
- **One or two figures are enough** for most numbers of biology. Keep full precision in a worked example and round at the end.
- **A count of living things gives its spread.** A mean with no spread in its source is marked.
- **Statistics.** Say what the bars are: standard deviation, standard error or interval. Say whether the points are different animals, cells of one animal, or repeats. Give the effect and its interval first and the test second.
- **A species** has its common name first, then its scientific name once in each chapter: the zebrafish, *Danio rerio*.
- **A gene symbol follows its species:** *TP53* in people, *Trp53* in mice. The protein is upright.

## 6. Labs, fieldwork and safety

[plan/41-experiments.md](plan/41-experiments.md) gives the kinds of lab, the kits and the examples. Each volume has at least one data lab. Each school and undergraduate volume has at least one lab for the home or outside.

- **The order of a lab:** the question, a written prediction, the safety box, what to take, the steps, the table, the analysis, what could be wrong, the cleaning, and what to do next.
- **A home lab has a control and at least five replicates,** or a reason for fewer.
- **A lab uses only the kit of its volume or of a lower one.** Kit 0 is a kitchen and a phone, Kit 1 a phone microscope, Kit 2 for growing plants, Kit 3 for measuring, Kit 4 a dye gel.
- **Each lab has a hazard class from 0 to 3.** Class 1 and above need a `safety` box. Class 2 needs an adult and a check by a science teacher or a safety officer before the release. Class 3 is only for a school or community laboratory, never for the home or the field.
- **A lab that nobody has tried** shows open data or simulated data. The label is "simulated data, no one has done this lab yet with our kit".

The book never asks the reader to do these things, and the page "Before you begin" of each volume with labs has the list:

1. Never open a plate or a bag with unknown growth.
2. Never grow samples from people, animals, toilets, soil, raw meat or sewage.
3. Never change the genes of a living thing at home.
4. Never use blood, saliva or urine.
5. Never taste an experiment. Food labs happen in a clean kitchen with food tools only.
6. Never eat a wild plant or a mushroom because of this book or an app.
7. Never touch a sick or dead animal.
8. Never release an animal, a plant or a microbe that was bought or bred.
9. Never close a vessel in which something ferments.
10. Never use mains current. Batteries only.
11. Never mix cleaning products.
12. Never use a result to find or treat an illness.

- **Fieldwork.** Go with someone, tell someone where, and stay out of water. Leave the place as it was. Watch animals with a backbone from a distance.
- **Animals.** A lab watches and does not harm: some minutes for a water flea, ten for a woodlouse. No lab kills, hurts or frightens an animal (K18).
- **People.** A lab with other people has a consent page in both languages. Anyone can stop at any time. The data have no names. No lab uses flashing pictures, loss of sleep, fasting, breath holding or medicines.
- **The content policy (K16).** Read [content-policy.md](content-policy.md) before you write on a pathogen or a toxin. Answer its five questions in the pull request.
- **No medical advice (K17).** The health chapters explain. They give no dose and no "you should take". Each has a note that sends the reader to a doctor, and a chapter on suicide or self-harm names places to get help.

## 7. Data

- **Use real published data (K15).** Each data set has a folder `data/<code>/<name>/` with `fetch.py`, `SHA256SUMS`, `LICENSE.md`, `CITATION.md` and an `extract/` under 2 MB. A lab works from the extract with no network.
- **A person reads the licence** before the data enter the repository.
- **Data about people are summaries.** No file has one row for each patient, apart from open genomes and public survey files made for this use. No lab tries to find who a person is. Groups have the names that the study gave to its samples, and a genetic cluster is never called a race.
- **A data lab says what was measured, on whom, and how.** It says what the reader computes and gives the published result.

## 8. Simulations and code

- **Simulations are Go programs (K14)** in `sims/<code>/<name>/`. Each has a test against a known result: an exact solution, a limit, a conserved total or a published number.
- **List the assumptions,** and say what the model leaves out.
- **A model with chance** has a fixed seed for its figures and a test over many seeds.
- **Name two or three things to change,** and what the reader should see.
- **A simulated result never looks like a measured one.** The caption says "simulated".
- **Listings come from tested files.** Code typed in the text is a fault. Show a listing longer than 40 lines in part, with a link.

## 9. Problems

| Mark | Meaning | In the book |
| --- | --- | --- |
| ★ | Applies the section | Answer and full solution |
| ★★ | Joins two ideas or needs a choice | Answer and full solution |
| ★★★ | Needs a new idea or a long analysis | Answer and a hint |

There are seven kinds, and each chapter has at least five of them:

- **Recall with a reason:** "Which cells have no nucleus, and what can they not do?"
- **Interpret:** read a plot, a gel, a tree or a micrograph.
- **Predict:** say what happens when one part changes, and why.
- **Design:** plan an experiment with its control.
- **Compute:** a number, an estimate or a program.
- **Data:** analyse a real data set.
- **Judge:** a claim from the news, a label or a paper. Does the evidence support it?

Each chapter has at least 15 problems. No problem asks only for a name. No answer stands in the text of a problem. A research volume sets projects: repeat a figure of a paper from open data, compare two methods, or design the experiment that could settle a question.

## 10. Figures

A learner should be able to tell the story of a chapter from its pictures and captions only. The bar below is a minimum, from [plan/42-figures-and-code.md](plan/42-figures-and-code.md), section 42.2. When in doubt, add a picture.

| Level | Pictures, at least | Real photographs or micrographs |
| --- | --- | --- |
| elementary | A large one on every page | Half |
| middle | One for each 200 words | A third |
| high | One for each 300 words | A quarter |
| undergraduate | One for each 400 words | A fifth |
| graduate | One for each 600 words | As the subject needs |
| research | One for each 700 words, most of them data | As the subject needs |

- **A picture has one of two sources (K12):** a program in `figs/<code>/`, or a real image with an open licence ([images.md](images.md)). Never an image generator, and never a copy by hand from a book or a paper.
- **Plan the pictures first.** The plan of a chapter lists them with their kinds before the text is written.
- **Each process has a strip** of three to eight numbered panels. One thing changes from panel to panel.
- **A picture of a real thing has a scale** or the words "not to scale".
- **A caption says what to see.** Alt text says what the picture teaches. The text names each figure before it appears.

[figures.md](figures.md) gives the other rules, the steps and the helpers.

## 11. The Lean box

A Lean box shows the Lean statement of a mathematical result. The writer writes only the label: `::: lean thm:random-mating` and `:::`. [lean.md](lean.md) gives the rules.

- **The words of the box say what Lean checks and what is assumed.** Never write that Lean checked biology (K11).
- **The box stands beside the data or the experiment** that tests its assumptions.
- **The box is optional for the reader.** The text never depends on it.

## 12. Cross references, history and people

- **A reference uses a label.** `bhb` prints the number. A reference to another volume prints its code, as "G1, Section 3.2".
- **A code that mixes the projects** is `biology:C1`, `math3:S21` or `physics3:F1`.
- **A name and a date only where the source is certain.** Otherwise describe the result with no name.
- **No history myths.** The finches were not the one moment of discovery for Darwin, and Fleming did not make penicillin a medicine by himself. Tell a disputed story with its sources and its doubt.

Words for people have their own rules:

1. The person comes first and the disease second: "a child with asthma". Use the words that people with the condition use, when they agree on them.
2. Tell sex, gender and differences of sex development exactly and kindly.
3. Ancestry, population and ethnic group have three meanings. Use "race" only for its history or its effects in society and medicine.
4. Write about body weight, disability, mental illness, addiction and suicide with no blame.
5. Name with respect the people whose bodies or cells were used, such as Henrietta Lacks, and say what happened to them.

## 13. Writing for translation and for the learner who shares

- **English is the source of the Vietnamese text** ([languages.md](languages.md)). No idioms, no word play, no meaning carried by English sentence shape.
- **Give a reason first.** The opening asks a question that the reader wants answered, and the chapter answers it.
- **Use living things that the reader can find.** School volumes give examples from several parts of the world.
- **Mark the hard parts.** Say what a first reading can skip and where to come back.
- **Invite sharing.** "Talk about it" gives prompts for a partner or a group, and one observation, plot or lab to show others.
