---
title: Exercises
---

One star means a short problem, and three stars mean a small project.

::: exercise exr:f7-03-name-the-way {level=1 kind=context}
Say for each story whether it is a swap, a mixture, or a line that was never right.

1. A profile of a bottle from March fits line P. A profile from the same bottle in June shows the numbers of P and of Q together.
2. A line is tested in five laboratories on three continents. All five have the same profile, and it is that of a line that is ten years older.
3. In one laboratory the bottles P and Q have each other's profile. In all other laboratories both are right.
:::

::: exercise exr:f7-03-another-pair-of-speeds {level=1 kind=computation}
A line doubles in \qty{36}{h}, a guest in \qty{24}{h}.

1. By which factor does each grow in \qty{72}{h}?
2. How long does the lead of the guest take to double?
3. How many days does one guest in a million need until it is as frequent as the line?
:::

::: exercise exr:f7-03-letters-into-repeats {level=1 kind=computation}
At a place with a word of four letters, the two ends have 141 letters together. A sample gives pieces of 169 and of 184 letters. Write the two numbers of the profile.
:::

::: exercise exr:f7-03-complete-the-name {level=1 kind=context}
A paper says: "We used black B6 mice." Write down four things that you would ask the authors, and say for each one which false conclusion the answer can prevent.
:::

::: exercise exr:f7-03-how-many-places {level=2 kind=estimation}
Cellosaurus lists 169,026 cell lines. Suppose that each came from another person, and that two strangers agree at one place once in ten times.

1. How many pairs of lines are there?
2. How many pairs do you expect to agree by chance at three places? At eight? At 13?
3. How many places do you need so that you expect less than one such pair in a hundred searches of all pairs?
:::

::: exercise exr:f7-03-test-in-time {level=2 kind=computation}
Take the two lines of @ex:f7-03-takeover. Suppose that a profile shows a guest when it makes up at least 1 percent of the cells.

1. How many days after the first cell in a million can the test see the guest?
2. How many days later do both kinds have the same number of cells?
3. A laboratory tests once in three months. What will it most often see: the old line, a mixture, or a new line?
:::

::: exercise exr:f7-03-time-to-half {level=2 kind=derivation}
A slow line has the doubling time $T_s$ and a fast one $T_f$. At the start there are $r_0$ fast cells for each slow one.

1. Show that the lead of the fast line doubles in the time $T = T_s T_f/(T_s - T_f)$.
2. Show that the two are equal after the time $T \log_2 (1/r_0)$.
3. The guest is ten times more frequent at the start. How much earlier is the point of equality, for 20 and \qty{30}{h}?
:::

::: exercise exr:f7-03-x-and-y {level=2 kind=context}
The mark amelogenin shows X in a woman, and X and Y in a man. Judge each case: is the label false, in doubt, or untouched?

1. A line from the breast of a woman shows X and Y.
2. A line from the prostate shows X.
3. A line from the prostate shows X and Y.

Why is the first case stronger than the second?
:::

::: exercise exr:f7-03-share-of-the-guest {level=2 kind=data}
A bottle is sold as A-549. (This is an example with made-up heights.) The table gives the height of each peak at two places.

| Place | Number of repeats | Height |
| --- | --- | --- |
| D18S51 | 14 | 900 |
| D18S51 | 16 | 100 |
| D18S51 | 17 | 900 |
| D18S51 | 18 | 100 |
| D13S317 | 11 | 1,800 |
| D13S317 | 12 | 200 |

1. Use the table of @lab:f7-03-match-a-bottle. Which two lines are in the bottle?
2. Estimate the share of the guest.
3. With the speeds of @ex:f7-03-takeover, how many days ago did they have the ratio of one to a million, and in how many days will they be equal?
4. The team now throws the bottle away. What else must it test?
:::

::: exercise exr:f7-03-four-dishes {level=2 kind=context}
A team stains four dishes for DNA on one day. A is known to be clean, B is known to have mycoplasmas, C and D are the dishes of the experiment.

| Day | A | B | C | D |
| --- | --- | --- | --- | --- |
| Monday | ovals | ovals and points | ovals | ovals and points |
| Tuesday | ovals and points | ovals and points | ovals | ovals and points |
| Wednesday | ovals | ovals | ovals | ovals |

What do you conclude about C and D from each day? On which day can you say most?
:::

::: exercise exr:f7-03-sort-the-sentences {level=2 kind=context}
An invented summary of a paper: "(a) In ECV304, substance S raised the calcium in the cell. (b) The effect was gone when receptor R was blocked. (c) R is therefore a target in blood vessels. (d) T24 cells, used as a comparison, gave the same answer. (e) So the effect is found in two unrelated types of cell."

Which sentences stand, which fall, and which stand after one word is changed? Rewrite the last one.
:::

::: exercise exr:f7-03-plan-for-a-freezer {level=3 kind=context}
A laboratory has 30 lines in its freezer. Six are in daily use, and four come new each year. The money is enough for 40 tests of identity and 100 tests for mycoplasma in a year.

1. Write a plan for one year: which bottle is tested when, and why then.
2. What is done with a new bottle on the day when it arrives?
3. What is written down with each result, so that a stranger can judge it five years later?
4. Which mistake will your plan still miss? Say how likely you think it is.
:::

::: exercise exr:f7-03-fewer-places {level=3 kind=data}
Use the file `profiles.csv` of the data set `false-lines`, and a spreadsheet or a short program.

1. Calculate the match of PC-3 and A-549 at the nine places of the lab, and at all 13.
2. Do the same for all pairs of the eight lines of @fig:f7-03-line-tree, at 13 places. Which is the highest match between strangers?
3. Now use only the first four places of the file. How many pairs of strangers reach 50 percent or more?
4. Write three sentences for a colleague who has little money and would like to read four places only.
:::

::: exercise exr:f7-03-equal-alleles {level=3 kind=derivation}
A place has $k$ alleles, and all are equally common.

1. Show that two strangers have the same pair of numbers with the chance $(2k - 1)/k^3$.
2. For which $k$ is this chance near one in ten, and near one in eight?
3. Some alleles are more common than others in real people. Does this raise or lower the chance? Test your answer with two alleles of the shares 0.9 and 0.1, compared with two of 0.5.
:::

::: exercise exr:f7-03-read-a-real-paper {level=3 kind=context}
Choose an open paper that works with a human cell line or with mice.

1. Copy the sentences that say who the material is, whether it is free of guests, and what its history is.
2. Look up the line in the register of false lines, or the strain at its breeder.
3. Mark what is missing. Which sentence of the summary depends most on it?
4. Write a polite question of three sentences to the authors. It must be useful to them, too.
:::
