---
title: An honest range
---

An and Mai share a jar. It holds 200 beads, 50 of them red, but nobody has told them. An takes 50 beads, finds 9 red ones and writes "about 259". Mai puts them back, shakes, takes 50 and finds 16 red ones. Mai writes "about 152".

Neither made a mistake. What differs is luck, and its size can be worked out.

## Every handful at once

Step 1 of the proof counts all hands of this jar, and a computer does the sums. @fig:l5-13-handfuls has the result.

::: figure fig:l5-13-handfuls {fig=l5-13-handfuls width=1 alt="A bar chart of the number of red beads in a second handful of 50, from 4 to 21. The bars rise to about 15 of 100 handfuls at 12 and 13 and fall again. The bars from 10 to 16 are dark. A second scale above gives the estimate: 6 gives 371, 9 gives 259, 12 gives 199, 16 gives 152 and 20 gives 123."}
All second handfuls of 50 from a jar with 200 beads, 50 of them red, counted exactly. The dark bars lead to an estimate between 150 and 250. The upper scale gives the Chapman estimate.
:::

The commonest handful has 12 red beads and gives 199, close to the truth. It comes in only 15 of 100 tries. In 80 of 100 the estimate lies between 150 and 250. So one estimate in five is off by more than a quarter.

Six red beads fewer than 12 give 371, and six more give 136. So an honest range is longer upwards.

## Which jars fit?

You do not know the jar. You know one handful. So ask of each size of jar: could it have given my handful?

Say that you had 12 red beads, and try a jar of 500 with 50 red ones. There you expect 5 red beads, and 12 or more come in fewer than 1 of 100 handfuls. So this jar does not fit. Our rule is fixed before: a jar does not fit if a count as high as yours, or higher, comes in fewer than 2.5 of 100 handfuls. The same holds for a count as low as yours, or lower.

| Red beads in the hand | Estimate | Jars that fit |
| --- | --- | --- |
| 6 | 371 | 219 to 1071 |
| 9 | 259 | 171 to 560 |
| 12 | 199 | 141 to 364 |
| 16 | 152 | 116 to 241 |

All four ranges hold the true 200, although the first estimate is nearly twice too large. Volume F4 calls such a range a [[confidence-interval>|confidence interval]]. When many people take a handful each and use this rule, at least 95 of 100 of their ranges hold the truth. You do not know if yours is one of them.

## A formula for the pocket

For the field there is a short formula for the [[standard-error>|standard error]], the typical distance between an estimate and the truth.

$$ S = \sqrt{\frac{(M+1)(C+1)(M-R)(C-R)}{(R+1)^2 (R+2)}} $$

$R$ stands three times at the bottom: the more marked animals come back, the smaller $S$ becomes.

::: example ex:l5-13-standard-error (Twelve red beads)
$$ S = \sqrt{\frac{51 \times 51 \times 38 \times 38}{13^2 \times 14}} = 39.8 $$

*A rough range* goes two standard errors to each side: $199.1 - 2 \times 39.8 = 119.5$ and $199.1 + 2 \times 39.8 = 278.7$.
:::

Does it work? For our jar the rough range holds the true 200 in 93 of 100 handfuls, and the jars that fit hold it in 98 of 100. The rough range fails at its upper end, because it is as long down as up.

More work makes the miss smaller. Mark 25 of 200 beads and take 25, and the typical miss is 107. With 50 and 50 it is 45, and with 100 and 100 it is 14.

::: simulation sim:l5-13-beads (Ten thousand handfuls) {sim=beads}
The program fills a jar with 200 beads, 50 of them red, and takes a second handful of 50. It does this 10,000 times and works out the Chapman estimate each time. The mean of all estimates is 199.7, and the typical miss is 44.5, as the exact counts say.

*What it leaves out.* No bead is born, dies, leaves or learns to stay away from the hand.

*What to change.* `-marked 10 -second 10` takes small handfuls. The mean falls to about 93, because $10 + 10$ is far below 200. `-lost 0.2` lets one mark in five fall off, and the mean goes up to about 250. The handfuls give no sign of this.
:::

::: lab lab:l5-13-beads-in-a-jar (Beads in a jar) {kind=home kit=kitchen hazard=1 minutes=60 days=1 replicates=3 people=none control="the same jar without mixing: marked beans laid on top"}
*Question.* How far from the truth is an estimate from two handfuls, and does the rough range hold the truth?

*Your prediction.* Out of 10 ranges, how many will hold it?

::: safety
Dry beans and beads can block the breath of a small child. Keep them away from children under three, and pick up all that fall. Do not eat beans with pen marks.
:::

*You need.* Kit 0, the kitchen: a jar that you cannot see through, up to 300 dry beans or beads of one size, a pen, paper, and a second person.

*Steps.*

1. Your partner fills the jar with 120 to 300 beans and writes the number on a folded paper. You do not learn it.
2. Take out 50, mark them, put them back and shake for ten seconds.
3. Without looking, take out 50 and count the marked ones. Put all back and shake. Do this ten times.
4. Work out the Chapman estimate and the rough range for each handful.
5. Control: lay all marked beans on top and do not shake. Take 50 from the top.
6. Open the paper. Do all steps three times, each time with a new number.

*From counts to an answer.* Write down the mean of the ten estimates, the lowest, the highest, and how many ranges hold the true number. Our exact counts say about nine of ten. No one has done this lab yet with our kit.

*What could be wrong.* Marked beans may feel different to the fingers. A short shake leaves them near the top.

*Next.* Swap 20 beans for 20 new plain ones after the marking. Which way does the estimate move?
:::

In ten minutes you can do steps 1 to 4 with one handful.

::: check chk:l5-13-read-the-range
You mark 50 beads, take 50 and find 9 red ones. A friend says: "So there are 259 beads, plus or minus a few." Write a better sentence.
:::

All this rests on a fair jar. The next one leaks.
