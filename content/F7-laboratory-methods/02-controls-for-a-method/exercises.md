---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Where a problem gives made-up numbers, it says so.

::: exercise exr:f7-02-name-the-lie {level=1 kind=context}
Name for each the control that would have caught it.

1. The warm cells shone before anybody warmed them.
2. The camera saw light from the sheet, and no protein was there.
3. A protein in the milk kept the enzyme from working, and the tube stayed dark.
4. The lane got twice as many cells as the one next to it.
:::

::: exercise exr:f7-02-rounds-behind {level=1 kind=computation}
In each round of copying the number of pieces doubles.

1. How many rounds does one stray piece need to pass a million copies?
2. A sample starts with 32 pieces. By how many rounds is it ahead of a tube with one piece?
3. Another sample starts with 1 piece as well. What does this say about looking for the smallest amounts?
:::

::: exercise exr:f7-02-three-waters {level=2 kind=computation}
A made-up laboratory has one stray piece in one tube of five, each by its own chance.

1. How likely is it that a single tube of water is clean?
2. How likely is it that all of four tubes of water are clean?
3. How many tubes of water do you need so that the dirt shows in at least 95 runs of 100?
:::

::: exercise exr:f7-02-spike-table {level=1 kind=computation}
Sugar in three juices, with made-up numbers. To a second portion of each, 50 units were added.

| Juice | Reading | Reading with 50 added |
| --- | --- | --- |
| apple | 80 | 128 |
| grape | 60 | 90 |
| lime | 5 | 10 |

Calculate for each juice the part of the added sugar that was found, and the corrected reading. For which juice would you trust the corrected value least?
:::

::: exercise exr:f7-02-price-of-division {level=2 kind=data}
Take the table of @ex:f7-02-loading.

1. Calculate the mean of the three raw bands of X at 25 °C and at 37 °C, and the rise.
2. For 37 °C, take the largest value less the smallest and divide by the mean. Do this for the raw bands and for the divided ones.
3. The rise is nearly the same with and without the division. What does this tell you about the loading in this example? Was the division useless?
:::

::: exercise exr:f7-02-false-rise {level=2 kind=derivation}
A protein X does not change at all. The loading control falls to the part $p$ of its value when the cells are treated.

1. Show that X divided by the loading control seems to rise by the factor $1/p$.
2. In the study of the spinal cord, actin was lower by 19.3 percent and tubulin by 7.3 percent [@eaton2013]. Which false factor does each one give?
3. X truly rises by the factor $r$, and the loading control by the factor $q$. What do you read after the division? For which $q$ does a true rise look like no change?
:::

::: exercise exr:f7-02-rim-of-any-plate {level=2 kind=derivation}
A plate has $r$ rows and $c$ columns, both at least 2.

1. Show that $2r + 2c - 4$ of its wells lie at the rim.
2. Calculate the share of rim wells for plates of $4 \times 6$, $8 \times 12$ and $16 \times 24$.
3. Does it help against a dry rim to buy the plate with more wells? Think of the drops as well.
:::

::: exercise exr:f7-02-cups-of-mira {level=2 kind=data}
Mira reads ten cups of coloured water, as in @lab:f7-02-two-readings. The numbers are made up.

| Reading | Cups with less | Cups with more |
| --- | --- | --- |
| names hidden | 4, 5, 5, 4, 5 | 6, 5, 6, 5, 6 |
| names in view | 4, 4, 5, 4, 4 | 7, 7, 6, 7, 7 |

1. Calculate the four means and the two gaps.
2. How much has the knowing added?
3. Mira read the hidden cups first. Which other reason could the larger gap have, and how do you test it?
:::

::: exercise exr:f7-02-a-day-of-forgetting {level=2 kind=estimation}
A made-up group runs 12 gels a week with 15 lanes each and works 45 weeks a year. A lane costs about 10 minutes of work.

1. Estimate how many hours a year go into one more control lane on each gel.
2. A run that cannot be read costs three days of 8 hours. How many spoiled runs a year must the lane prevent to be worth its time?
3. Which cost is missing from this sum?
:::

::: exercise exr:f7-02-read-the-abstract {level=2 kind=context}
A made-up summary says: "Plants that got extract E grew 20 percent taller than untreated plants (12 pots each). The extract was dissolved in dilute alcohol. The pots with extract stood on the bench by the window, and the others on the bench beside it. Height was measured by the first author."

Name four doubts. For each, give the control or the change in the plan that would remove it.
:::

::: exercise exr:f7-02-another-claim {level=2 kind=context}
Use the eight lanes of @fig:f7-02-eight-lanes. Which lanes does each of these claims need?

1. "The antibody sees nothing but X in yeast at 102 kDa."
2. "Yeast has some X at 25 °C already."
3. "The strain without the gene can make X again after the gene was put back."
4. "Two loadings of the same tube give the same band."
:::

::: exercise exr:f7-02-lot-with-a-die {level=2 kind=computation}
You have four controls and put them by lot into the 96 wells of a plate, of which 36 lie at the rim.

1. Calculate the chance that all four lie at the rim. (The first has 36 of 96 wells to fall into, the second 35 of 95, and so on.)
2. How often would this happen in 100 plates?
3. Plan a placing in which it can never happen, and that is still by lot.
:::

::: exercise exr:f7-02-n-ray-plan {level=3 kind=context}
Somebody tells you that they can feel with a hand whether a kitchen magnet lies under a cloth. Plan a test that would convince both of you. Write one page. What is hidden, and from whom? Who keeps the list? How is the order drawn? How many trials do you make, and how many right answers do you both accept as a sign? Fix this before you start. Then do it with a friend and report all trials.
:::

::: exercise exr:f7-02-figure-in-the-wild {level=3 kind=context}
Find an open paper with a blot of a protein of yeast, of a plant or of the worm. Take one figure. Make a table with one row for each lane: what is in it, what it must do, and which doubt it removes. Then answer in five sentences: what was measured, which control is there, which one is missing, what is still not excluded, and what you would ask the authors for.
:::

::: exercise exr:f7-02-program-the-plate {level=3 kind=computation}
Write a small program for the plate of @ex:f7-02-plate-edge. Rim wells read 1.11 and inner wells 1.00, and there is no effect.

1. Put 16 controls by lot into 96 wells and calculate the mean of the controls less the mean of the samples. Do it 10,000 times.
2. What is the mean of the differences, and how far do they scatter?
3. Now draw lots within the rim and within the middle, with 6 controls at the rim and 10 inside. What happens to the scatter?
4. Say in two sentences what the lot does, and what the blocks add to it.
:::
