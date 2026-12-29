---
title: Protein X goes up
---

Two dots, two bars, one sentence. Before you ask whether the sentence is true, find out what the picture says.

## What a dot is

Start at the axis on the left. It does not say "protein X". It says "X divided by Pgk1, mean at 25 °C set to 1". So the height is no amount. It is a comparison of two bands, and then a comparison with the cool cells.

Now the small print below the graph: "Dots are means of three cultures. Bars are standard deviations." A *culture* is one flask of yeast that grew by itself. So each dot stands for three flasks, and its bar tells how far the three lay apart. The [[standard-deviation]] was the subject of Chapter 7 of Volume F4.

Without that small print the picture would say much less. A bar can be a standard deviation, a [[standard-error]] or a [[confidence-interval]], and for the same data the three have different lengths.

## Twelve numbers behind two dots

Behind the graph is a table. The numbers in it are made up, and we shall use them in the whole volume.

| Culture | Band of X | Band of Pgk1 |
| --- | --- | --- |
| 25 °C, first | 100 | 100 |
| 25 °C, second | 84 | 105 |
| 25 °C, third | 114 | 95 |
| 37 °C, first | 297 | 110 |
| 37 °C, second | 289 | 85 |
| 37 °C, third | 319 | 110 |

Each number is the darkness of one grey band, summed over its area. We say "band units" and mean: as the picture program counts them.

Why is there a second protein? Pgk1 is a [[loading-control>|loading control]]. It is an enzyme that yeast holds in large amounts, at 25 °C and at 37 °C. If one lane got more liquid than the next, both its bands get darker. Then the *ratio* of the two bands stays the same. Whether Pgk1 may play this part is a question of its own, and Chapter 2, Controls, asks it.

::: example ex:f7-01-dots-from-bands (From twelve bands to two dots)
*Example with made-up numbers.* Divide each band of X by the band of Pgk1 in the same lane. At 25 °C you get
$$ 100/100 = 1.00, \quad 84/105 = 0.80, \quad 114/95 = 1.20. $$
At 37 °C you get
$$ 297/110 = 2.70, \quad 289/85 = 3.40, \quad 319/110 = 2.90. $$
The means are $(1.00 + 0.80 + 1.20)/3 = 1.00$ and $(2.70 + 3.40 + 2.90)/3 = 3.00$. These are the two dots. The standard deviations are 0.20 and 0.36, and these are the two bars.

*What the graph has hidden.* The second culture at 37 °C has the weakest band of X in its group, 289, and still the highest ratio. Its lane had the weakest band of Pgk1. You see this only in the table, or when all six values are drawn as points.
:::

## Who is protein X?

Protein X has a real name: Hsp104 of baker's yeast, *Saccharomyces cerevisiae*. It is a chain of 908 residues with a mass of 102,000 [@uniprothsp104yeast]. The gene is written *HSP104*, and "Hsp" stands for heat shock protein. When heat makes other proteins clump, Hsp104 pulls single chains out of the clump, so that they can fold again. The cell makes more of it when it gets warm [@uniprothsp104yeast].

What does the cell gain from it? Yolanda Sanchez and Susan Lindquist tested it in 1990.

::: evidence ev:f7-01-hsp104-tolerance (Does Hsp104 help yeast to stand heat?)
*Question.* Yeast that has been warm for a while can later stand a heat that would kill it otherwise. Does it need Hsp104 for this?

*Method.* The gene *HSP104* was taken out of yeast. Mutant and normal cells were set in great heat, once straight away and once after a time in mild warmth [@sanchezlindquist1990].

*Control.* Normal cells went through the same heat. In a further test the normal gene was put back into the mutant.

*Result.* The two kinds grew at the same rate. In sudden heat they died at the same rate too. After mild warmth the normal cells had gained tolerance, and the mutant had not. With the gene put back, it gained tolerance again.

*Rules out.* That the mutant was weak in general, or that some other damage to its DNA was to blame.

*Open.* The test says that Hsp104 is needed, and not how much of it a cell makes. For that, somebody has to measure an amount.
:::

So the graph asks for the thing that this test left open: how much more of the protein is there?

## The claim and the measurement

The title of the graph says "protein X rises". The measurement says "a grey band got darker". Between the two lies a long chain of steps, and each step is a sentence that must be true. So write the two side by side.

::: compare cmp:f7-01-claim-and-measurement (What is claimed and what was measured)
| | The claim | The measurement |
| --- | --- | --- |
| Of what | living yeast cells | grey bands on a sheet |
| What | the amount of Hsp104 in a cell | darkness of a band, divided by the darkness of another |
| How many | yeast of this kind, in general | three cultures at each temperature |
:::

Nothing is wrong with a measurement that differs from the claim. Nearly all of them do. But somebody must have tested the step from one to the other.

So ask four questions of each graph in this book. *What was measured? What must be true for the claim to follow? How could it go wrong? What would I ask to see?*

::: check chk:f7-01-read-the-bar
The same three ratios at 25 °C could be drawn with a bar of 0.20 or with a bar of 0.12. Both are correct. What are the two bars, and what must the small print say?
:::

