# 40. The chapter

This file is the writing standard of Biology 3.0. It takes the standard of Physics 3.0 (`physics3-handbook/docs/writing.md`) as its base: the voice, the banned words, the forms of definitions, statements, examples and problems, the index. It adds what biology needs: the living thing first, few names, mechanisms in steps, evidence for each claim, the scope of each statement, and evolution as the thread. roadmap/levels.md says what changes at each level.

## 40.1 The three questions of every section

A section of Biology 3.0 answers three questions, in this order.

1. **What do we see?** One real thing: a drop of pond water, a boy who bleeds too long, a finch with a thick beak, a graph that goes up and down. A picture shows it.
2. **How does it work?** The mechanism, in steps, with a strip of pictures. Only the parts that the mechanism needs are named.
3. **How do we know?** The experiment or the observation, with its control and its result.

Then two short questions follow where they help: **Where else?** (other organisms, and where the statement fails) and **How did it evolve?**

A section that starts with a definition is a fault, unless it is a page of the reference part of a chapter.

## 40.2 The name budget

A biology textbook can teach more new words in a year than a language course. Most of them are not needed to understand the idea. The handbook has a budget.

| Level | New terms for each 1,000 words, at most | New terms in one section, at most |
| --- | --- | --- |
| elementary | 3 | 2 |
| middle | 5 | 4 |
| high | 7 | 6 |
| undergraduate | 10 | 8 |
| graduate, research | 14 | 12 |

Rules of names:

1. **The idea comes before the name.** "The two copies of each chromosome come together and swap pieces. This is called crossing over."
2. **A name that is used once is not a term.** The text describes the thing in words and puts the name in brackets for the reader who wants to look it up. It does not count and is not asked later.
3. **Plain names first.** "Cell death that the cell itself runs" before "apoptosis", and after that only "apoptosis". One thing has one name in the whole handbook.
4. **Word roots help.** The first time that a Greek or Latin root appears, the text gives its meaning in a few words (*cyto-*, cell). Each volume has a table of its roots.
5. **Gene and protein names carry a hint.** The first use says what the thing does: "p53, a protein that stops a damaged cell from dividing".
6. **Letters are spelled out once.** An abbreviation that is used fewer than four times in a chapter is not used at all.

`bhb check` counts the terms from the `[[concept]]` marks and the registries, and reports the sections that are over budget.

## 40.3 The parts of a chapter

A chapter of an undergraduate volume has these parts, in this order. Lower levels use fewer parts, and research volumes add the state of the field.

1. **The opening plate.** A large picture and a short true story: one organism, one patient, one discovery, one place. It ends with the question that the chapter answers.
2. **Goals.** Three to six lines, stated as actions ("read a pedigree and find how the trait is inherited", "say why a neuron cannot fire twice in one millisecond").
3. **Are you ready?** Three to five short questions, each with the section to read again if the answer is wrong.
4. **The map of the chapter.** One picture that shows the parts of the system and how the sections fit together. The same picture comes back at the start of each part with the current place marked.
5. **Predict.** Before a main idea, the reader writes a prediction. The text comes back to it.
6. **The sections**, each with the three questions of 40.1, a worked example or a worked case, and two or three check-yourself questions.
7. **The lab.** One home lab, field activity or data lab (41-experiments.md).
8. **The simulation.** One Go program (42-figures-and-code.md): what it models, what it leaves out, what to change, and the test that shows it is right.
9. **Across scales.** Half a page that follows one thing from the molecule to the ecosystem, or back. For example, from one changed base to the shape of a red blood cell, to a child who is ill, to the map of malaria.
10. **Wrong ideas.** The ideas that readers bring, each with the evidence that settles it. They come from education research ([part 3](research/3-education-research.md)) and from readers.
11. **Summary.** One page: the main ideas in full sentences, the main picture again, the table of new terms.
12. **Recall.** Ten short questions, three of them on earlier chapters. The answers are on the next page.
13. **Problems.** At least 15, on a ladder of ★ to ★★★. Answers to all, full solutions to ★ and ★★, hints to ★★★.
14. **Talk about it.** Two or three questions with no single answer, and one thing to show a friend.
15. **Notes.** History, people, where the idea is used, other books, and the key papers with one sentence on each.

## 40.4 The biology forms

The source format of Physics 3.0 (fenced divs with a kind and a label) holds: `definition`, `law`, `model`, `derivation`, `example`, `experiment`, `lab`, `simulation`, `estimate`, `misconception`, `safety`, `state`, `theorem`, `proof`. Biology adds these kinds.

| Kind | What it holds | Checks |
| --- | --- | --- |
| `principle` | A general statement of biology, with its scope and its known exceptions | A `scope` field; an `evidence` block or a data lab that tests it |
| `mechanism` | A process in numbered steps, tied to a figure strip with the same numbers | The numbers of the text and of the figure agree; each step says what moves, what changes and what drives it |
| `evidence` | How do we know: the question, the method, the control, the result, what it rules out, what stays open | A source; a control or the word "observation" with the reason that no control was possible |
| `organism` | A profile card: picture, names, place on the tree, size, genome, why biologists study it | The species is in `organisms.yaml` |
| `case` | A patient, a family, an outbreak, a field site, told with real data and no private details | A published source; the line "not medical advice" in the health volumes |
| `field` | A field activity: what to look for, how to count, how to leave the place as it was | The rules for fieldwork; a safety box |
| `tree` | A phylogenetic tree with its source, its method and its uncertainty | The tree file is in `data/`; support values or their absence are stated |
| `compare` | Two or more things side by side in one table with one picture each | Each cell filled or marked "not known" |

## 40.5 The voice

- Plain English in ASD-STE100 style: short sentences, one meaning for each word, the active voice, no em dash, no en dash, one paragraph on one line.
- **The book talks to one person.** "Look at the edge of the leaf." It never talks down, and it never says that something is easy or obvious.
- **No purpose where there is none.** Not "the giraffe grew a long neck to reach leaves", but "giraffes with longer necks left more young, and the young had longer necks". Molecules do not want, know or try. A short metaphor is fine when the text says that it is one, and where it stops being true.
- **No ladder of life.** No "higher" and "lower" organisms, no "primitive" species that live today, no evolution "towards" humans.
- **Scope in the sentence.** "Most mammals", "in *Escherichia coli* at 37 °C". The word "always" needs a source.
- **What is seen and what is inferred.** "The labelled cells moved to the wound" is seen. "The cells help the wound to heal" is inferred.
- **Cause and link are two things.** The text says "causes" only when an experiment or a strong causal analysis shows it, and says which one.
- **Risk in plain counts.** "3 of 1,000 people, and 2 of 1,000 without it", not "50 percent more risk" alone.
- **People first.** "A person with sickle cell disease", not "a sickler". Words about disability, sex, ancestry and body weight follow the guide in 48-quality.md.
- **Honest about the open.** When biologists do not know, the text says so and says what would settle it.
- **No hype.** No "miracle", "breakthrough", "perfect machine" or "blueprint of life". The wonder comes from the living thing.

## 40.6 Worked examples

A biology reader needs to see reasoning, not only arithmetic. The handbook has five kinds of worked example, and each chapter uses at least three.

| Kind | What it shows | Example |
| --- | --- | --- |
| Number | A calculation with units, inputs and a check of size | How many ribosomes does a cell of *E. coli* need to double in 20 minutes? |
| Figure reading | How to read a published figure: axes, controls, error bars, what it does not show | Read the gel of the Meselson and Stahl experiment |
| Design | How to plan an experiment: question, groups, control, sample size, what each result would mean | Does the smell of a cat change where mice eat? |
| Chain of cause | From a change at one level to an effect at another | From a blocked potassium channel to a longer action potential |
| Tree or pedigree | How to infer from a tree, a family or a sequence | Which of these three species is the closest relative of the whale? |

## 40.7 Problems

| Kind | What the reader does |
| --- | --- |
| Recall with a reason | Gives the idea and the evidence for it, not only the name |
| Interpret | Reads a graph, an image, a gel, a tree or a table that the text did not show |
| Predict | Says what happens when a gene is lost, a species is removed, a drug is added, and why |
| Design | Plans an experiment or a survey, with its controls |
| Compute | Estimates a number, uses a model, changes a Go program |
| Data | Analyses a real data set |
| Judge | Decides whether a claim in the news, an advertisement or a paper follows from its evidence |

Each chapter has problems of at least five kinds. No problem asks only for a name.

## 40.8 Research volumes

A research volume adds three parts to each chapter: the state of the question with its date, the open problems with the experiments that may settle them, and the key papers to read next. Its problems are projects: repeat an analysis from open data and open code, compare two methods on one data set, or find the weak point of a claim. A preprint is named as a preprint. A result from one laboratory that nobody has repeated is named as such.
