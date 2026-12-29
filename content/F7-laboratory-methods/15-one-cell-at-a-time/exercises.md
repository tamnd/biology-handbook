---
title: Exercises
---

One star means a short problem, and three stars mean a small project.

::: exercise exr:f7-15-mean-of-a-mixture {level=1 kind=computation}
The dark cells of a culture have 20 units of light, and the bright ones 820.

1. What is the mean when a quarter of the cells is bright?
2. The mean is 620. Which share is bright?
3. In which of the two cultures is the median close to 20?
:::

::: exercise exr:f7-15-dip-in-the-current {level=1 kind=estimation}
Cells pass a hole of Coulter's kind, and the current falls by 2 units for a yeast cell \qty{5}{\micro m} wide.

1. How far does it fall for a cell \qty{10}{\micro m} wide?
2. Two cells of \qty{5}{\micro m} pass together. How far does it fall?
3. Which width would you calculate for this pair if you took it for one round cell?
:::

::: exercise exr:f7-15-shares-of-a-file {level=1 kind=data}
Here is the count of one file of yeast. The numbers are made up.

| Gate | Events that are left |
| --- | --- |
| all | 20,000 |
| whole cells | 16,000 |
| single cells | 14,000 |
| living cells | 12,600 |
| green cells | 3,150 |

1. Which share of the living single cells is green?
2. Which share of all events is green?
3. A summary says "25 percent of the cells" and another "16 percent". Are both right?
:::

::: exercise exr:f7-15-two-windows {level=1 kind=computation}
Use the table of shares of @sec:colours-that-spill-over.

1. A cell has 500 units from the green dye and 1,000 from the yellow one. What do the two windows read?
2. A cell reads 100 and 900. What does it carry?
3. A cell reads 80 and 20. What does it carry?
:::

::: exercise exr:f7-15-other-shares {level=2 kind=derivation}
Another pair of dyes has other shares. Of the green dye 90 of 100 units fall into the green window and 10 into the yellow one. Of the yellow dye 20 fall into the green window and 80 into the yellow one.

1. Write the two equations.
2. Solve them for the light of the two dyes.
3. A cell reads 650 in the green window and 850 in the yellow one. Correct it, and test your answer.
4. What happens to your solution when both dyes have the same shares, half and half? Say it in words.
:::

::: exercise exr:f7-15-tight-gate {level=2 kind=data}
Use the counts of @fig:f7-15-three-gates.

1. How many living single cells does gate A keep that gate B leaves out? How many of them are green?
2. Which share of these larger cells is green?
3. Say in one sentence what the figure tells about size and green light in this culture.
4. A third person keeps only the larger half. What will they report?
:::

::: exercise exr:f7-15-line-that-moves {level=2 kind=data}
The table has made-up counts for a control and a sample, 5,000 cells each, with three places for the line.

| Line at | Control, beyond the line | Sample, beyond the line |
| --- | --- | --- |
| 20 | 500 | 1,900 |
| 30 | 50 | 1,450 |
| 50 | 5 | 1,000 |

1. Give the shares in percent for each line.
2. For each line estimate the share of cells that are truly positive and lie beyond the line. Assume that the dark cells of the sample behave as the control does.
3. Why do the three answers still differ?
4. Which of the lines would you choose, and when would you have to choose it?
:::

::: exercise exr:f7-15-five-readers-count {level=2 kind=data}
Five readers did the lab of @sec:a-gate-is-a-decision. These answers are made up. By eye they found 34, 41, 58, 47 and 39 percent. With the control they found 41, 43, 39, 41 and 42 percent.

1. Calculate the mean and the span for both ways.
2. Does the smaller span show that the second way is right?
3. What would a sixth reader with a wrong rule for the control tell you?
4. The next group works with another plot in which the two clouds are far apart. What do you expect for the two spans?
:::

::: exercise exr:f7-15-running-case {level=2 kind=computation}
The running case has medians of 210, 190 and 230 at 25 °C, and 610, 680 and 630 at 37 °C, all made up.

1. Calculate the mean and the standard deviation of each group of three.
2. Calculate the standard error of the difference of the two means.
3. The strain without the green tail gives 30 units at 25 °C and 60 at 37 °C. Correct the two means and calculate the quotient again.
4. Why is it not enough to measure this strain at one temperature?
:::

::: exercise exr:f7-15-design-a-switch {level=2 kind=context}
You want to know whether a gene of yeast is turned on by a warm bath as a switch or as a dial. A strain with a green reporter for the gene is given.

1. What do you measure, at how many times, and in how many cultures? Say it in words, without amounts.
2. Which result speaks for a switch, and which for a dial?
3. Name a control for the own light of the cells and one that shows that the method can see two peaks.
4. Which result would leave the question open?
:::

::: exercise exr:f7-15-judge-a-passage {level=2 kind=context}
This passage is made up. "Yeast cells were analysed by flow cytometry (n = 10,000). Cells were gated on FSC to select cells of normal size. After treatment 62 % of the cells were GFP positive compared with 48 % before (P < 0.001), which shows that the treatment doubles the expression of the gene in nearly every cell."

1. What was measured?
2. What can the gate on forward light have done?
3. What is $n$?
4. Name two faults in the last part of the sentence.
5. Write the sentence so that it says no more than the data.
:::

::: exercise exr:f7-15-pairs-in-the-beam {level=2 kind=estimation}
A cell needs 4 millionths of a second to cross the beam.

1. Which share of the time is the beam busy at 5,000 cells in a second, and which at 25,000?
2. Take 100 cells, 40 green and 60 dark. Ten of the green ones cross the beam together with a dark one. How many events are there, and how many of them are green?
3. Compare the share of green events with the share of green cells.
4. A sorter puts all green events into one tube. Which share of the cells in this tube is dark?
:::

::: exercise exr:f7-15-count-or-look {level=2 kind=context}
Choose for each question between counting in the stream and looking at pictures, and give a reason.

1. Do all cells of a culture carry the reporter, or have some lost it?
2. Does the daughter cell of a yeast get as many spots as the mother?
3. Has a leaf nuclei with two, four and eight sets of chromosomes?
4. How long after the warm bath does one and the same cell begin to glow?
:::

::: exercise exr:f7-15-width-after-correction {level=3 kind=derivation}
A cell has the green light $g$ and no yellow light. The units are counted portions, so a count of $K$ wobbles by $\sqrt{K}$.

1. Use @eq:f7-15-windows and @eq:f7-15-unmix to find the wobble of the corrected $y$ as a formula in $g$.
2. Calculate it for $g = 100$, $1000$ and $10000$.
3. Compare it each time with $g$. Is a bright green cell a problem for finding a weak yellow one?
4. Where would you put the line for yellow, and with which control would you find it?
:::

::: exercise exr:f7-15-read-real-gates {level=3 kind=context}
Find an open paper on yeast, on plants or on cells of the mouse that shows a plot of flow cytometry. Write down the gates in their order, the count or share after each, the control for each line and the number of cultures or animals. Then name the gate that could change the answer most, and say what you would ask the authors to show. End with one sentence on what the figure shows in any case.
:::
