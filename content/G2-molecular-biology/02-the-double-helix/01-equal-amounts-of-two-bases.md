---
title: Equal amounts of two bases
---

A strip of filter paper hangs in a glass jar in New York. It is about 1950. At the top somebody has set down one drop, and a solvent creeps past it down the paper. The paper stays white, and there is nothing to see. But hold it before a lamp that gives ultraviolet light, and four dark patches show themselves, one below the other. They are adenine, guanine, cytosine and thymine, and they come from the DNA of a calf.

## Weighing four letters

Erwin Chargaff, Ernst Vischer, Charlotte Green and others used such strips to ask a plain question: how much of each base is in DNA? The work goes in three steps. Hot acid cuts the bases from the sugars. [[chromatography|Chromatography]] on paper parts the four. Then each patch is cut out and washed into a small glass cell, and its absorption of ultraviolet light gives the amount.

Before this, most chemists had a simple picture. DNA, they thought, repeats a group of four over and over, one of each base. This is the *tetranucleotide hypothesis*. If it is true, each base must make up a quarter, in any DNA. And a molecule that repeats the same four letters can carry no message.

The numbers did not agree with it, as one bacterium shows, the avian tubercle bacillus, which makes birds ill.

::: example ex:g2-02-share-of-each-base (From measured amounts to shares)
Chargaff gave the amounts as moles of base for each mole of phosphorus. For the avian tubercle bacillus the table has A 0.12, G 0.28, C 0.26 and T 0.11 [@chargaff1950]. What share of all bases is each?

Each nucleotide has one phosphorus and one base, so the four numbers should add up to 1. They add up to
$$ 0.12 + 0.28 + 0.26 + 0.11 = 0.77. $$
About a quarter of the bases was lost on the way. If all four were lost to the same extent, you find the shares when you divide by the sum:

| Base | Amount | Share |
| --- | --- | --- |
| A | 0.12 | $0.12/0.77 = 0.156$ |
| G | 0.28 | $0.28/0.77 = 0.364$ |
| C | 0.26 | $0.26/0.77 = 0.338$ |
| T | 0.11 | $0.11/0.77 = 0.143$ |

Four equal parts would be 0.25 each. A and T differ by about a tenth, and so do G and C. But G is more than twice as much as A.
:::

## Two numbers that go together

@fig:g2-02-ratios shows the ratios for eleven sources, from ox and wheat to bacteria. The ratio of A to G runs from 0.4 to 1.74. In the two upper rows the dots stand in a narrow heap round 1.

::: figure fig:g2-02-ratios {fig=g2-02-ratios width=1 alt="A dot plot with three rows of eleven dots on a scale from 0.4 to 2. In the row A to T all dots lie between 0.95 and 1.12, and in the row G to C between 0.86 and 1.20. In the row A to G they are spread from 0.4, marked avian tubercle bacillus, to 1.74. A vertical line stands at 1."}
Ratios of the amounts of two bases in the DNA of eleven kinds of living things. The dashed line stands at equal amounts. The values are those that Chargaff printed in 1951 [@chargaff1951; @nelson2013].
:::

::: definition def:g2-02-chargaff-rules (Chargaff's rules) {lean="none: rules read from measured amounts, not a statement of mathematics"}
**Chargaff's rules** say for DNA with two strands: the amount of A equals the amount of T, and the amount of G equals the amount of C. The share of G and C together differs from species to species.
:::

From the first rule follows a third: purines and pyrimidines are present in equal amounts, since A + G equals T + C. So one number describes the whole make-up. If G is 0.36, then C is 0.36 too, and the rest, 0.28, is shared equally by A and T, 0.14 each. That answers the first question of your predictions. We call the share of G and C together the *GC share*. For this bacterium it is 0.72, and for people it is about 0.41.

::: evidence ev:g2-02-base-amounts (Do the four bases come in equal amounts?)
*Question.* Is DNA a chain that repeats the same group of four bases?

*What each idea predicts.* A repeated group gives 25 percent of each base. A chain with a free order can have any amounts, and they may differ between species.

*Method.* Erwin Chargaff and co-workers freed the bases with acid, parted them on paper and measured each by its ultraviolet light [@chargaff1950].

*Control.* Known mixtures of pure bases went through the same steps. And DNA from different organs of the same animal was compared.

*Result.* The shares differed widely between species and were nearly the same in liver, spleen and thymus of cattle. In each DNA A was close to T, and G was near C, with more spread.

*Rules out.* A repeated group with one of each base, in all DNA that was measured.

*Open.* Why the two pairs are equal. Chargaff wrote in 1950 that the ratios were noteworthy, and that nobody could yet say whether this was more than an accident [@chargaff1950].
:::

The numbers were in print for three years. The table says *that* A equals T. It does not say *why*. Two explanations are possible at least. A and T could be neighbours along one chain, always one beside the other. Or they could stand opposite each other in two chains. To decide we need a clue about the shape.

## How equal is equal?

Few of the ratios are 1.00. Wheat gives 1.00 and 0.97, and yeast gives 1.20 for G to C. Is this still a rule? A quarter of the bases could be lost, as you saw, and the loss differs from base to base. The pyrimidines come off the sugar only in harsher acid than the purines, and harsh acid destroys some of what it frees. So a ratio of 1.1 can come from the method. A ratio of 0.4, as for A to G in the bacterium, cannot. Today genomes are read letter by letter, and in the DNA of a chromosome with two strands the count of A equals that of T to the last one.

The best test of a rule is a case that must *not* obey it, if you have understood the rule. In 1959 Robert Sinsheimer examined the DNA of the phage $\phi$X174, a tiny virus of bacteria. Its bases did not fit at all: there was about a third more T than A. This and other odd habits of the DNA made sense if it had one strand and not two [@sinsheimer1959]. So the equality comes from having two chains, and with one chain it is gone.

::: check chk:g2-02-one-number
In the DNA of a bacterium 31 percent of the bases are A. Give the shares of the other three bases. Which assumption did you make about the DNA?
:::

::: check chk:g2-02-single-strand
A virus has 24 percent A, 31 percent T, 24 percent G and 21 percent C, measured to within 1 percent. What do you conclude about its DNA?
:::
