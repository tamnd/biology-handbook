---
title: Plants in clumps
---

On Barro Colorado Island in Panama there is a piece of forest, 1000 m long and 500 m wide, in which people know each tree. The first of eight censuses was in 1982 [@condit2019]. For the trees at least 10 cm thick there is an open table with the numbers in each of the 50 hectares, 21,457 trees in all [@condit2002].

Here you can draw a sample, multiply, and then look up the truth. Take two trees, *Gustavia superba* and *Brosimum alicastrum*. @fig:l5-12-clumped has their counts.

::: figure fig:l5-12-clumped {fig=l5-12-clumped width=1 alt="Two tables of one forest plot, with rows 1 to 5 and columns A to J. Each cell is one hectare and holds a count of trees. Upper table, Gustavia superba: most cells hold 1 to 15 trees, but G1 holds 247 and its neighbour H1 holds 63. Lower table, Brosimum alicastrum: all cells hold 0 to 8 trees."}
Trees at least 10 cm thick in each hectare of the forest plot on Barro Colorado Island, census of 1982. North is up. Counts from the table of [@condit2002].
:::

*Brosimum* is spread thinly. The mean is $188 / 50 = 3.8$ trees for each hectare, and no hectare has more than eight. *Gustavia* has a mean of $644 / 50 = 12.9$, but 44 of the 50 hectares have 15 trees or fewer. One hectare, G1, holds 247, more than a third of all. The table marks G1 as young forest, while most of the plot is old.

## Draw five hectares

You can afford five hectares. Draw them with slips of paper, A to J and 1 to 5. Take the mean of *Gustavia* in your five and multiply by 50. The truth is 644.

::: evidence ev:l5-12-five-hectares (The same work, two trees)
*Question.* How good is a sample of five hectares for a tree in clumps and for a tree that is spread out?

*Method.* We let a computer draw five of the 50 hectares, 200,000 times, from the table of [@condit2002], and took the mean of each draw.

*Control.* Both species were counted in the same hectares in the same census. What differs is how the trees stand.

*Result.* For *Brosimum* 62 of 100 samples came within 20 percent of the true mean. For *Gustavia* only 9 of 100 did, and 79 of 100 were too low.

*Rules out.* That the trouble comes from bias. Each hectare had the same chance, and over all draws the mean is right.

*Open.* Other plants give other shares.
:::

Why too low, and not as often too high? The chance that G1 is among the five is one in ten. Nine of ten samples miss it, and without G1 the other 49 hectares have a mean of $397 / 49 = 8.1$, not 12.9. The one sample in ten that has G1 comes out far too high and pays for the nine others.

## What the spread tells you

The counts themselves give a warning. Look at how far they lie from their mean. Volume F4 measures this with the [[variance>]]: square the distance of each count from the mean, add up, and divide by the number of counts less one.

::: example ex:l5-12-same-mean (One mean, two lawns)
*Lawn 1.* Five made-up counts are 3, 3, 1, 4, 2. The mean is $13 / 5 = 2.6$. The squares of the distances add up to 5.2, and the variance is $5.2 / 4 = 1.3$. That is half of the mean.

*Lawn 2.* The counts are 0, 0, 12, 0, 1. The mean is again $13 / 5 = 2.6$. The squares add up to 111.2, and the variance is $111.2 / 4 = 27.8$. That is more than ten times the mean.
:::

Here is the rule of thumb. If plants stood anywhere, each without regard to the others, the variance of the counts would be about as large as their mean. If it is much larger, the plants stand in clumps. If it is much smaller, they keep apart, like rice that was planted in rows. For *Brosimum* the variance is 0.9 times the mean, and for *Gustavia* 96 times. Volume F14 calls the large case [[overdispersion>]].

## What to do about clumps

- *Many small squares in place of few large ones.* Fifty squares of one metre at fifty places meet more clumps, and more gaps, than two squares of five by five metres.
- *Long and thin in place of square.* A strip crosses several clumps, where a square lies inside one or beside it. In 1932 A. R. Clapham counted self-heal, *Prunella vulgaris*, on pieces of ground of one square metre. The mean was 24 in both shapes. The variance was 565 with squares of 1 m by 1 m, and 333 with strips of 4 m by 25 cm (told in [@krebs2017]). The price is a longer edge.
- *Give the spread with the mean.* Write "2.6 plants in a square, counts 0, 0, 12, 0, 1", so that each reader sees the clump. More squares help slowly: to halve the [[standard-error>]] you need about four times as many.

::: lab lab:l5-12-coins-on-a-grid (Coins on a grid) {kind=home kit=kitchen hazard=1 minutes=60 days=1 replicates=5 people=none control="a second cloth with as many coins, spread out over all boxes"}
*Question.* How far does a sample of six boxes miss the true number, when coins lie in clumps and when they are spread out?

*Your prediction.* You will draw six of 36 boxes, five times on each cloth. On which cloth do your five answers differ more?

::: safety
Coins, buttons and beans can block the breath of a small child. Keep them away from children under three and from pets, and count them back into the jar at the end. Wash your hands afterwards.
:::

*You need.* Kit 0, the kitchen: two cloths or sheets of paper with 6 by 6 boxes, about 150 coins, buttons or dry beans, a die, two sheets of card, and a friend.

*Steps.*

1. Turn away. Your friend lays 72 coins on cloth A in four piles of 18, each pile in one box. The other 32 boxes stay empty.
2. On cloth B, the control, your friend lays 72 coins too: one in 12 boxes, two in 12 and three in 12.
3. Your friend covers both cloths with card. You learn neither the total nor which cloth is which.
4. Throw the die twice, for the column and for the row. Your friend tells you the number in this box. Go on until you have six different boxes. Write each zero.
5. Multiply the mean of the six by 36. Do this five times for each cloth.

*From counts to an answer.* Write the five answers of each cloth in a row. On cloth B most answers lie between 60 and 84. On cloth A only a few answers are possible: no pile gives 0, one pile gives $36 \times 18 / 6 = 108$, and two piles give 216. Theory expects a zero in 47 of 100 samples.

*What could be wrong.* Your friend's face may tell where the piles are.

*Next.* Let your friend lay the 72 coins in 24 piles of three. Which cloth do the answers resemble now?
:::

::: check chk:l5-12-read-the-spread
Three plants in eight squares each, with made-up numbers. (a) 5, 4, 6, 5, 5, 4, 6, 5. (b) 0, 0, 21, 0, 0, 18, 1, 0. (c) 4, 7, 2, 6, 5, 3, 8, 5. All have a mean of 5. Which one stands in clumps, which one was perhaps planted, and which one could stand anywhere?
:::

The other half of a fair sample is how long you look, and with how many eyes.
