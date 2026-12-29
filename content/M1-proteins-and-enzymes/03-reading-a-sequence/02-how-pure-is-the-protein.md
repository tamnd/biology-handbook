---
title: How pure is the protein?
---

Two glasses stand on the bench, and both hold a clear liquid. Put a drop of the first into a cloudy soup of dead bacteria, and the soup clears in a minute. Do the same with the second, and nothing happens. So the lysozyme is in the first glass. That is a test for *activity*: it does not show the protein, it shows what the protein does.

## Two tests, one number

We measure activity in units. A laboratory chooses its own unit and writes down how it was chosen. Here one unit is the amount of lysozyme that clears a fixed volume of the cloudy soup in one minute, at a fixed temperature and pH. Twice as much lysozyme gives twice as many units.

The second test finds all protein. A dye that changes its colour when it binds to protein will do. Now divide one result by the other.

::: definition def:m1-03-specific-activity (Specific activity) {lean="none: a quotient of two measured amounts"}
The **specific activity** of a sample is its activity divided by the mass of all the protein in it:
$$ \text{specific activity} = \frac{\text{units of activity}}{\text{mass of all protein}}. $$
:::

Think of a bag of mixed nuts in which you want the hazelnuts. If you throw out walnuts, the number of hazelnuts stays the same and the bag gets lighter. So the hazelnuts in each kilogram go up, until only hazelnuts are left. It is the same with an enzyme. Each good step throws out other proteins, and the specific activity rises. When it stays the same in one more step of a new kind, the protein may be pure.

::: example ex:m1-03-purification-table (A purification table, with made-up numbers)
Somebody purifies lysozyme from the white of one egg. They measure the first two columns of numbers, and you calculate the rest.

| Step | All protein (mg) | Activity (units) | Specific activity (units in a mg) | Yield (%) | Gain |
| --- | --- | --- | --- | --- | --- |
| extract | 3,000 | 105,000 | 35 | 100 | 1 |
| charge column | 105 | 94,500 | 900 | 90 | 25.7 |
| size column | 84 | 84,000 | 1,000 | 80 | 28.6 |

*Specific activity* after the charge column: $94500/105 = 900$ units in each milligram.

*Yield* is the share of the activity that is still there: $94500/105000 = 0.90$, or 90 percent. The last tenth stayed on the beads or was thrown away in weak fractions.

*Gain* is the new specific activity divided by the first: $900/35 = 25.7$. The protein is about 26 times purer than in the extract.

*How far can it go?* If lysozyme is 3.5 percent of all protein, pure lysozyme is $1/0.035 = 28.6$ times purer than the extract. The table arrives at 28.6 in the last step. So no other protein should be left in a noticeable amount.
:::

Each step also costs something. The last one raised the specific activity by a ninth, and it lost a ninth of the lysozyme. If ten steps each keep 80 percent, the yield at the end is $0.8^{10} = 0.107$, about a tenth. So you want few steps, and each of them should ask a new question.

::: check chk:m1-03-yield-or-purity
Step A gives a yield of 95 percent and a gain of 2. Step B gives a yield of 50 percent and a gain of 40. Which one would you use for a protein that is one part in ten thousand of the extract, and why?
:::

## A picture of the mixture

The table says how much lysozyme there is in each milligram. It does not show the rest. For this you use [[gel-electrophoresis>|a gel in an electric field]]. Volume F7 tells how it is done. Here is what you need to read one.

The sample is heated with a detergent, sodium dodecyl sulfate, called SDS. Its long tails cling to the protein, and the folded molecule opens to a loose chain. Many different proteins bind about the same mass of SDS for each gram [@reynoldstanford1970]. Each SDS has a negative charge, and there are so many of them that the own charge of the protein hardly counts. So all chains run to the positive end. The gel is a net with narrow gaps, and a long chain gets through more slowly than a short one. After an hour the chains stand in the order of their size. A blue dye makes them visible as bands.

@fig:m1-03-gel shows our three samples. The first has many bands, and the third has one.

::: figure fig:m1-03-gel {fig=m1-03-gel width=1 alt="Panel a: a drawing of a gel with four lanes. The lane with markers has bands at 100, 75, 50, 25 and 10 thousand. The extract has strong bands near 77, 45 and 28 thousand and a weaker one near 14 thousand. After the charge column there is one strong band near 14 thousand and two faint ones above it. After the size column there is only the band near 14 thousand. Panel b: a chart of the mass on a scale with equal steps for equal factors against the distance in millimetres. The five markers lie on a falling straight line. A dashed line leads from 53 millimetres to the line and to a mass of 14.7 thousand."}
(a) A drawing of a gel with made-up bands that fit the table. (b) The markers of the same gel. The distance and the logarithm of the mass lie on a straight line, and so the distance of an unknown band gives its mass.
:::

::: example ex:m1-03-read-the-gel (Read a mass from a gel, with made-up numbers)
In @fig:m1-03-gel the marker of 100,000 ran \qty{8}{mm} and the marker of 10,000 ran \qty{62}{mm}. So a mass ten times smaller runs $62 - 8 = 54$ millimetres further. The lysozyme band lies at \qty{53}{mm}. How heavy is the chain?

It lies $62 - 53 = 9$ millimetres above the marker of 10,000, and that is $9/54 = 0.167$ of a tenfold step. So the mass is
$$ 10000 \times 10^{0.167} = 14700. $$
The mass from the sequence is 14,300. The gel is about 3 percent too high, which is good for a gel.
:::

::: evidence ev:m1-03-gel-and-mass (Does the distance on the gel follow the mass?)
*Question.* Can you trust the mass that a gel with SDS gives, for proteins of all kinds?

*Method.* Klaus Weber and Mary Osborn ran about 40 proteins through such gels and measured how far each had moved [@weberosborn1969].

*Control.* The mass of each chain was known already from other methods.

*Result.* The distance fell on one smooth line with the logarithm of the mass. The masses from the gel agreed with the known ones within about 10 percent.

*Rules out.* That the own charge or the folded shape of these proteins decides how far they run. The 40 proteins differed in both, and one line served for them all.

*Open.* Some chains do not obey. Proteins that carry long sugar chains, or that bind less SDS, stand at a wrong place.
:::

::: pitfall pit:m1-03-one-band (One band is not yet one protein)
Two chains of the same size make one band. A protein in small amounts makes a band that is too faint to see. And a pure protein that consists of two chains of different size makes *two* bands, because the SDS lets them come apart. So before you say "pure", ask in several ways: a gel, a new column, a specific activity that no longer rises. Sanger had one more question to ask: how many kinds of first link are there? That is the next section.
:::

::: check chk:m1-03-two-lanes
A sample shows a single band at 30,000. A size column that keeps the protein whole gives 60,000 for the same sample. Name two explanations that fit both results.
:::
