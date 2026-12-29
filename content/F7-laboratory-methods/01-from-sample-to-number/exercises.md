---
title: Exercises
---

All data in the exercises are made up, unless a source stands beside them.

::: exercise exr:f7-01-four-steps {level=1 kind=computation}
A protein goes through four steps with the recoveries 0.90, 0.80, 0.50 and 0.95.

1. What share is left at the end?
2. Which step would you try to improve, and why?
:::

::: exercise exr:f7-01-read-a-legend {level=1 kind=context}
A graph shows two columns with bars. The legend says: "GFP in warm and cool yeast. Means and standard errors. One representative experiment is shown." GFP is a protein that shines green. Say what is measured, and name three things that you cannot know from this legend.
:::

::: exercise exr:f7-01-half-the-bar {level=1 kind=computation}
Six cultures have the ratios 1.9, 2.3, 2.6, 2.0, 2.4 and 2.0.

1. Calculate the mean, the standard deviation (0.28) and the standard error.
2. Which bar is longer, and by which factor?
:::

::: exercise exr:f7-01-wall-takes-twenty {level=1 kind=computation}
A tube swallows 20 units of a protein, whatever is in it.

1. Two samples hold 40 and 120 units. Which ratio do you measure?
2. Both samples are made ten times as strong. Which ratio do you measure now?
3. What does this say about work with small amounts?
:::

::: exercise exr:f7-01-grey-sheet {level=2 kind=computation}
In a made-up blot the bands are 150 and 390 units. An empty lane gives 30.

1. Calculate the ratio with and without taking off the empty lane.
2. Somebody took the empty lane from another sheet, and it gives 70. Which ratio do they report?
3. Is the grey of the sheet noise or a lean?
:::

::: exercise exr:f7-01-line-by-hand {level=2 kind=data}
Known samples of 5, 10, 20 and 40 ng give bands of 31, 54, 99 and 196 units.

1. Find slope and intercept with least squares, or draw the line by eye and say so.
2. An unknown gives 120 units. How many nanograms are in it?
3. Another unknown gives 260 units. What do you do?
:::

::: exercise exr:f7-01-limit-of-a-method {level=2 kind=data}
Eight blanks give 12, 9, 14, 11, 10, 13, 8 and 11 units. A nanogram brings 4 units.

1. Calculate the mean and the standard deviation of the blanks.
2. Find the limit of the blank and the limit of detection in units. Take the spread of a weak sample to be that of a blank.
3. How many nanograms above a blank is the limit of detection?
:::

::: exercise exr:f7-01-count-the-squares {level=2 kind=estimation}
You count yeast in a drop under the microscope, and each square holds about 6 cells.

1. How many squares do you need for an uncertainty of 5 percent from chance?
2. How many for 1 percent?
3. The flask had stood still, and the drop came from the top. Which of your two numbers is now of use?
:::

::: exercise exr:f7-01-molecules-of-pgk {level=2 kind=estimation}
One count gave 314,000 molecules of Pgk1 in a yeast cell without stress [@uniprotpgk1yeast]. Its mass is \qty{44700}{g/mol}.

1. How many molecules lie in a lane with the protein of 890,000 cells?
2. How many nanograms are that?
3. Your sheet is linear up to 100 nanograms of a protein. What does this mean for a loading control?
:::

::: exercise exr:f7-01-ratio-with-recoveries {level=2 kind=derivation}
Two samples hold the amounts $a$ and $b$. The steps keep the share $r$ of the first and the share $q$ of the second.

1. Show that the measured ratio is the true ratio $b/a$ times $q/r$.
2. A loading control of the same amount in both samples goes through the same steps. Show that the ratio of ratios is again $b/a$.
3. Name the two assumptions that part 2 has used.
:::

::: exercise exr:f7-01-plan-the-lanes {level=2 kind=estimation}
In a pilot test readings of one flask differ with a standard deviation of 0.30, and flasks with 0.10. You have twelve lanes for each temperature.

1. Calculate the standard error for twelve flasks with one lane each and for three flasks with four lanes each.
2. A flask costs you an hour and a lane five minutes. Which plan do you take?
:::

::: exercise exr:f7-01-judge-two-papers {level=2 kind=context}
Two groups measured how much protein X rises.

Group A: "3.1 times. One culture of each kind, 12 lanes each, standard error 0.05."

Group B: "2.6 times. Five cultures of each kind on five days, one lane each, standard error 0.35. Whole blots are in the supplement."

1. Which result would you build on, and why?
2. What would you ask of the other group?
3. Do the two results contradict each other?
:::

::: exercise exr:f7-01-find-the-lean {level=2 kind=context}
In a laboratory all values of protein X on Friday are a fifth higher than on Monday. Give three possible causes in the chain of @mech:f7-01-six-steps, and for each a control or known sample that would show it.
:::

::: exercise exr:f7-01-audit-a-graph {level=3 kind=context}
Take a graph with bars from an open paper about plants, yeast or worms. Walk it back to the organism as in @sec:every-step-back-to-the-cell.

1. Write down what was measured, what a point is, what n is and what the bar is.
2. Name for three steps a doubt, and look in the methods for the control that answers it.
3. Name one control that you miss, and what it would have shown.
:::

::: exercise exr:f7-01-simulate-the-wrong-n {level=3 kind=computation}
Write a short program. Two groups of three flasks come from the *same* population, with a spread of 0.20 between flasks. Each flask is read three times with a spread of 0.02.

1. Draw 5,000 such experiments. In each, compare the groups once with the three flask means and once with all nine readings, with a t test.
2. In what share of the experiments is the p-value below 0.05 in each way?
:::
