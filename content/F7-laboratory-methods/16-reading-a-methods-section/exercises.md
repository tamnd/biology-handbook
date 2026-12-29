---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Where a problem gives made-up numbers, it says so.

::: exercise exr:f7-16-read-the-legend {level=1 kind=context}
A figure shows one bar twice as high as another, with this legend: "Mean of n = 3 cultures, error bars standard deviation, X divided by the loading control, a representative blot is shown."

1. Name one thing the legend lets you work out.
2. Name two things you still cannot tell from it.
3. Which one word would you change in the legend to learn the most, and to what?
:::

::: exercise exr:f7-16-one-in-how-many {level=1 kind=computation}
Bik and co-workers screened 20,621 papers and marked 782 with an inappropriate duplication [@bik2016].

1. What share is this, as a percentage to one decimal place?
2. About one paper in how many is that?
3. The 782 split into 230 simple copies, 356 moved or turned and 196 changed. Check that these add to 782, and give each as a share of the 782.
:::

::: exercise exr:f7-16-identifiable-table {level=2 kind=data}
Vasilevsky and co-workers asked, for each material in 238 papers, whether a reader could get the same one. The counts below are from their report [@vasilevsky2013].

| Material | Identifiable | Total |
| --- | --- | --- |
| antibodies | 312 | 703 |
| cell lines | 45 | 104 |
| constructs | 64 | 258 |
| knockdown reagents | 175 | 210 |
| organisms | 331 | 428 |

1. Give the identifiable share for each material, to the nearest percent.
2. Add the five totals and the five identifiable counts, and give the share for all materials together.
3. Which material falls furthest below the whole? Of the materials that are hard to name, which one matters most for reading a blot, and why?
:::

::: exercise exr:f7-16-sd-to-se {level=2 kind=computation}
A legend gives a mean of $n$ cultures with a bar. The standard error is the standard deviation divided by the square root of $n$.

1. For $n = 3$, by what factor is the standard error smaller than the standard deviation?
2. A blot has standard-deviation bars of length 0.36. A reader mistakes them for standard-error bars. What spread does the reader believe the three cultures have?
3. How many cultures would make the standard-error bar half the length of the standard-deviation bar?
:::

::: exercise exr:f7-16-the-running-ratio {level=2 kind=data}
Our running example has these made-up values of X divided by Pgk1: at 25 °C, 1.00, 0.80, 1.20; at 37 °C, 2.70, 3.40, 2.90.

1. Calculate the mean at each temperature, and the fold rise.
2. Calculate the standard deviation of the three values at each temperature.
3. Turn each standard deviation into a standard-error bar, and say which bar a careful legend would name.
:::

::: exercise exr:f7-16-flagged-and-true {level=2 kind=derivation}
A screen looks at every paper. A share $f$ of papers truly carry a duplication. The screen flags a true one with probability $c$, and flags a clean one with probability $e$.

1. Write the share of all papers that the screen flags.
2. Of the papers the screen flags, show the share that truly carry a duplication.
3. Take $f = 0.038$, $c = 1$ and $e = 0.01$. What share of flagged papers are in fact clean? Say in one sentence why a small error rate still matters when the true share is small.

The numbers are made up for the sum: $f$ borrows Bik and co-workers' found rate of 3.8 percent, while $c$ and $e$ are invented.
:::

::: exercise exr:f7-16-set-up-from-the-paper {level=1 kind=computation}
Errington and co-workers planned 193 experiments and found the data they needed publicly available for 4 of them [@errington2021].

1. What share of the 193 had the data to hand, to the nearest percent?
2. Not one of the 193 could be set up from the paper by itself. What share needed a word from the authors?
3. The authors gave strong help for about 41 percent of experiments and no help or no reply for about 32 percent. What share is left in between?
:::

::: exercise exr:f7-16-name-the-rival {level=1 kind=context}
For each claim, name one rival cause and the one measurement that would tell them apart.

1. "Cells shine brighter after the drug, so the drug makes more of protein X."
2. "The treated lane is darker, so the treatment raises every protein in it."
3. "Thirty papers lowered the protein with the same reagent and growth slowed, so the protein is needed for growth."
:::

::: exercise exr:f7-16-missing-from-the-abstract {level=2 kind=context}
A made-up abstract says: "Knockdown of protein X slowed cancer cells by 40 percent (three experiments). Cells were treated with a commercial inhibitor of X and compared with untreated cells. A representative image is shown."

1. Name four things a reader cannot check from this.
2. For each, give the identifier, control or number that would fix it.
3. Name the one rival the abstract leaves standing, and the lane that would rule it out.
:::

::: exercise exr:f7-16-expected-if-independent {level=2 kind=derivation}
Suppose, in a made-up journal, that each material is identifiable with probability 0.54, on its own chance.

1. A paper reports three materials. What is the chance that all three are identifiable?
2. What is the chance that at least one is not?
3. Real papers do worse than this for some materials and better for others. Name one reason the independent guess is too simple.
:::

::: exercise exr:f7-16-time-to-screen {level=2 kind=estimation}
Bik and co-workers screened 20,621 papers by eye [@bik2016]. Suppose a trained reader takes about one minute for the images of one paper.

1. Estimate the hours of screening for all 20,621 papers.
2. At 6 hours of screening a day, about how many working days is that?
3. Name one cost of eye-screening that this estimate leaves out.
:::

::: exercise exr:f7-16-cost-of-a-letter {level=2 kind=estimation}
A made-up reader studies 20 papers for a review and finds that 7 of them leave out a number the reader needs.

1. If a good letter takes 30 minutes to write and half the authors reply, how many replies does the reader expect, and how many hours went into the letters?
2. The reader could instead drop the 7 papers. What does the review lose by that?
3. Which of the two costs is harder to measure?
:::

::: exercise exr:f7-16-the-recovery-chain {level=2 kind=computation}
A method has three steps, and each keeps 90 percent of the protein. (You met this chain in Chapter 1.)

1. What share of the starting protein reaches the gel?
2. A second sample loses 80 percent at one step and keeps 90 percent at the other two. What share reaches the gel, and how does a ratio to a loading control hide or show this?
3. Why does the recovery of a step belong on the checklist of what a methods section leaves out?
:::

::: exercise exr:f7-16-drug-on-gene-less-cells {level=2 kind=data}
In a made-up repeat of the Lin and co-workers design, a drug said to block protein X is put on cells that keep the gene and on cells whose gene is cut. The dose that halves growth (its GI50, in nmol per litre) is measured.

| Cells | GI50 (nmol/L) |
| --- | --- |
| gene kept, run 1 | 10 |
| gene kept, run 2 | 14 |
| gene cut, run 1 | 9 |
| gene cut, run 2 | 15 |

1. Calculate the mean GI50 for each kind of cell.
2. Does cutting the gene change the dose that the drug needs?
3. What does this say about the claim that the drug works by blocking protein X?
:::

::: exercise exr:f7-16-write-the-letter {level=3 kind=context}
Find an open-access paper you are allowed to read, with a figure whose legend gives "n = 3" but does not say whether the three were separate cultures. Write a letter of under 150 words that asks the author for the one thing you need. Name the figure, ask for one or two specific items, say why, and leave the author an easy way to say "I no longer have that". Do not say the figure is wrong.
:::

::: exercise exr:f7-16-figure-in-the-wild {level=3 kind=context}
Find an open paper with a blot, a bar chart or a plot of a protein of yeast, a plant or the worm. Take one figure. For each lane or group, write what is in it, what it must do and which doubt it removes. Then answer in five sentences: what was measured, which control is there, which one is missing, what is still not ruled out, and what you would ask the authors for.
:::

::: exercise exr:f7-16-program-the-screen {level=3 kind=computation}
Write a small program about the screen of Bik and co-workers.

1. From 20,621 papers and a rate of 3.8 percent, draw the number with a duplication 10,000 times, each paper flagged with probability 0.038. What is the mean count, and how far do the counts scatter?
2. Split each flagged paper into simple copy, moved or turned, or changed, with the shares 230 : 356 : 196. Report the mean of each kind.
3. Say in two sentences why a single journal's rate, from far fewer papers, scatters more than the whole.
:::
