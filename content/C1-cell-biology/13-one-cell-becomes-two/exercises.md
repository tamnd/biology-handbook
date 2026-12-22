---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Write the numbers with their units, and ask of each result: can this be true of a living cell?

::: exercise exr:name-the-stages {level=1 kind=context}
For each cell, name the stage of mitosis, and say which clue decided it.

1. The nuclear membrane is gone, and the chromosomes are tight rods scattered through the cell, some not yet caught by a fibre.
2. The chromosomes sit in a single row across the middle, each held by fibres from both ends.
3. Two groups of chromosomes are moving apart toward the two ends.
4. The chromosomes are still inside an intact nucleus but have wound up into short rods.
:::

::: exercise exr:count-chromatids {level=1 kind=computation}
A fruit fly body cell has 8 chromosomes. A dog body cell has 78.

1. For each, how many chromatids are there just after S phase, before mitosis?
2. For each, how many chromosomes does each new cell get after mitosis?
3. A student says the fly cell "has 16 chromosomes after it copies its DNA". What is wrong with this?
:::

::: exercise exr:phase-shares {level=1 kind=computation}
A HeLa cell goes round in \qty{24}{h}: \qty{11}{h} in G1, \qty{8}{h} in S, \qty{4}{h} in G2 and \qty{1}{h} in M.

1. What fraction of a large dish of these cells do you expect to find in S phase at one instant?
2. What fraction in mitosis?
3. You photograph 240 cells chosen at random. About how many do you expect to catch in mitosis?
:::

::: exercise exr:two-roots {level=1 kind=data}
@fig:exr-two-roots shows the mitotic index measured in two root tips, A and B. The numbers are made up for this problem.

1. Read the mean mitotic index of each root.
2. Taking mitosis as \qty{2}{h} in both, estimate the length of the cell cycle in each.
3. Which root is dividing faster? Say how you can tell from the index alone, before you work out the cycle.
:::

::: figure fig:exr-two-roots {fig=c1-13-exr-two-roots width=0.65 alt="A chart with two groups of five points each. Group A scatters around a mitotic index of 0.10, group B around 0.04. A bar marks the mean of each group with its error. The means do not overlap."}
The mitotic index of five tips from each of two roots, in @exr:two-roots.
:::

::: exercise exr:why-wait {level=1 kind=context}
A cell has lined up all its chromosomes but one, which is gripped by only one pole. Explain in three sentences why the cell should wait, and what would go wrong if it split now. Name the check that makes it wait.
:::

::: exercise exr:label-figure {level=2 kind=data}
@fig:exr-labelled-mitosis shows an animal cell at metaphase with five parts marked by letters. Match each letter to a name: pole, kinetochore, chromosome made of two sister chromatids, spindle fibre from pole to kinetochore, metaphase plate. Then say, for the fibre, what will happen to its length in anaphase.
:::

::: figure fig:exr-labelled-mitosis {fig=c1-13-exr-labelled-mitosis width=0.7 alt="A metaphase animal cell with two poles and chromosomes in a row across the middle. Five letters A to E point to: a pole, a fibre running from a pole to a chromosome, the point on a chromosome where the fibre attaches, a paired X chromosome, and the line along which all chromosomes are placed."}
A metaphase cell with five parts marked, for @exr:label-figure.
:::

::: exercise exr:spindle-drug {level=2 kind=context}
A drug stops spindle fibres from growing or shrinking, so the fibres can no longer grip the chromosomes. A dividing cell meets this drug in early mitosis.

1. At which stage does the cell get stuck, and why?
2. The spindle checkpoint is working. What does it do here?
3. Such drugs are used against some cancers. Why might a drug that jams mitosis harm fast-dividing cells more than slow ones?
:::

::: exercise exr:mitotic-index {level=2 kind=derivation}
A phase lasts a time $t$, and the whole cycle lasts $T$. The population divides steadily, so its number holds.

1. Show that the fraction of cells caught in the phase is $f = t/T$.
2. Rearrange to find $T$ from a measured $f$ and a known phase length.
3. A root has $f = 0.08$ for mitosis, and mitosis lasts \qty{1.5}{h}. Find $T$.
4. Name one thing about a real root that breaks the assumption of a steady number, and say which way it pushes your estimate.
:::

::: exercise exr:broken-checkpoint {level=2 kind=context}
In a mutant cell the spindle checkpoint does not work: the cell begins anaphase on a fixed timer, whether or not every chromosome is gripped.

1. Over many divisions, what happens to the number of chromosomes in the cells of this line?
2. Why is a cell with the wrong number of chromosomes usually in trouble?
3. The experiment of @ev:one-kinetochore used a laser, not a mutant. What did the laser let the researchers do that a mutant could not?
:::

::: exercise exr:onion-count {level=2 kind=data}
A class counts cells in onion root tips and records, for each tip, the cells in each stage.

| Tip | Interphase | Prophase | Metaphase | Anaphase | Telophase |
| --- | --- | --- | --- | --- | --- |
| 1 | 178 | 18 | 6 | 3 | 5 |
| 2 | 205 | 15 | 7 | 2 | 6 |

1. For each tip, find the mitotic index: all the mitotic cells divided by all the cells.
2. Of the mitotic cells, which stage is the most common? What does that say about how long that stage lasts compared with the others?
3. Taking mitosis as \qty{2}{h}, estimate the cycle from the mean of the two tips.
:::

::: exercise exr:growing-correction {level=3 kind=derivation sim=mitosis-count}
In a growing population there are more young cells than old ones, because every cell that divides is replaced by two. A phase at the very end of the cycle is therefore under-counted by the simple rule $f = t/T$.

1. Run the simulation `mitosis-count` with a cycle $T$ and a mitosis of length $t$ at the end of the cycle. Read off the true fraction in mitosis for several ratios $t/T$.
2. The theory for a steadily growing population gives the fraction as $2^{t/T} - 1$ for a phase at the end. Check the simulation against this for $t/T = 0.1$ and $0.05$. How far is it from the simple $t/T$?
3. For an onion root with mitosis a tenth of the cycle, by how much does the simple rule mis-state the cycle? Does it make the cycle look too long or too short?
:::

::: exercise exr:film-a-division {level=3 kind=data}
You film one animal cell from prophase to two separate cells. The frames of @fig:opening-division are taken every ten minutes.

1. From the caption, the whole division takes about an hour and a half. If mitosis is \qty{1}{h} of this, how long does cytokinesis take, roughly?
2. You want to catch metaphase, which lasts only a few minutes. If you take one photograph at a random time during the \qty{90}{min}, what is your rough chance of catching it, if metaphase lasts \qty{5}{min}?
3. Why is filming a better way to study the stages than a single photograph, even though a squashed root tip shows all stages at once?
:::

::: exercise exr:design-s-before-m {level=3 kind=context}
Howard and Pelc showed that DNA is copied in a window set apart from mitosis, with a gap on each side (@sec:the-cell-cycle). Suppose you did not know this. Design an experiment, using a label that a cell takes up only while copying its DNA, to find out whether copying happens during mitosis or at a separate time before it.

1. What would you label, and what would you look for?
2. What result would show that copying and mitosis are separate?
3. What result would show that they happen together?
:::
