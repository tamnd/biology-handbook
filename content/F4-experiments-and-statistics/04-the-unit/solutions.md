---
title: Solutions
---

## Are you ready?

::: answer chk:f4-04-ready
1. A test is fair when the groups differ in the one thing under question and in nothing else that could touch the result.
2. A control group is the group held back from the treatment, built to show what would have happened without it. An experiment needs one because a treated group on its own has nothing to be compared against.
3. The next flip does not know what the last did. Two measurements are independent when knowing one tells you nothing about the other.
4. The mean of five readings of one plant tells you about that one plant, not about plants in general.
5. The farmer gave the feed to the field, not to each cow, since one bag fed the whole field.
:::

## Check yourself

::: answer chk:f4-04-name-the-unit
The unit is the greenhouse, because the pest killer was sprayed on the greenhouse, not on each leaf. There is one unit on the sprayed side. The twenty leaves are twenty looks at that one greenhouse.
:::

::: answer chk:f4-04-change-the-unit
Give each fish its own measured portion in its own bowl, so the feed is assigned to the fish one at a time. It is the giving that fixes the unit because the unit is whatever you could feed or not feed on its own, and a fish you feed from its own bowl is such a thing while a fish sharing one tank is not.
:::

::: answer chk:f4-04-which-kind
(a) Technical: the same sample read again. (b) Biological: three separate people, each a fresh unit. (c) Technical: one culture split across four dishes is four looks at one culture.
:::

::: answer chk:f4-04-why-average
Taking the mean of the four cells first gives one number per mouse, so the final comparison counts the five mice, which is where the treatment was given. Working with all twenty at once would count the looks as units and overstate the confidence.
:::

::: answer chk:f4-04-spot-it
The fault is pseudoreplication, of the repeated kind. The true n is two per group, the number of rats. The 120 counts the looks, sixty readings over an hour from each of two rats, not independent tries of the drug.
:::

::: answer chk:f4-04-which-coat
It is the shared coat: all fed plants on one bench, all unfed on another. The true unit is the bench, one per group, because anything the bench does, such as more light, rides with the fertiliser.
:::

::: answer chk:f4-04-read-the-factor
(a) With r of 0 the factor is $1 + 99 \times 0 = 1$, so the 100 looks are worth 100 independent draws. (b) With r of 0.1 the factor is $1 + 99 \times 0.1 = 10.9$. (c) The honest spread of the mean is about 10.9 times the pooled estimate of its variance, so the honest error bar is about $\sqrt{10.9}$, roughly 3.3 times, wider than the pooled one.
:::

::: answer chk:f4-04-effective-n
Closer to 4. The 200 measurements come in four tight clusters, so most of the 200 repeat what each mouse already said, and the number of fresh draws from the variation between mice is near four.
:::

::: answer chk:f4-04-do-it
Step one: for each of the six trees, take the mean of its ten leaves, giving six numbers. Step two: compare the three fed tree means with the three unfed tree means. The n for the final comparison is three per group, the number of trees.
:::

::: answer chk:f4-04-more-confidence
Measuring more cells per mouse will not help, because it adds looks at the three mice you already have, not fresh mice. Run more mice instead, which adds independent tries of the drug.
:::

## Problems

::: answer exr:f4-04-name-unit
1. Unit the rabbit, measured blood sugar; 4 units treated. 2. Unit the tank, measured fish mass; 3 units treated. 3. Unit the arm within a person, measured redness; 10 arms treated, though the two arms of one person are paired, not independent.
:::

::: solution exr:f4-04-name-unit
In each case the unit is what the treatment was assigned to. The drug went into each rabbit, so the rabbit is the unit and the six daily readings are looks. The fertiliser went into each tank's water, so the tank is the unit and the twenty fish are looks. The cream went onto each arm, so the arm is the unit; here the two arms belong to one person, so the treated and control measures are paired within a person, a point Chapter 11 returns to.
:::

::: answer exr:f4-04-bio-or-tech
1. Technical. 2. Biological. 3. Technical. 4. Biological.
:::

::: solution exr:f4-04-bio-or-tech
A biological replicate is a fresh independent unit; a technical replicate is a repeat look at one unit. The same sample read three times (1) and one batch of dough split into four tins (3) are repeat looks at one thing. Three separate ponds (2) and four different plants (4) are fresh units, each free to vary on its own.
:::

::: answer exr:f4-04-true-n
1. Used 300, should be 3. 2. Used 8, should be 8. 3. Used 50, should be 2.
:::

::: solution exr:f4-04-true-n
The honest n is the number of independent units. 1. The drug went to three mice, so n is three; the 300 counts cells. 2. Each person was measured once and the treatment went to each person, so n of 8 is right. 3. The treatment went to each tank, so n is two per group; the 50 counts fish within the tanks.
:::

::: answer exr:f4-04-spot-fault
1. The unit is the tank, one per group. 2. The shared coat: all treated fish in one tank, all controls in another. 3. Use several small tanks per group, assign the speaker to tanks at random, and count the tank as the unit; or house fish singly and treat each on its own.
:::

::: solution exr:f4-04-spot-fault
The sound was played to a tank, so every fish in the treated tank shares the one speaker, the one water and the one setting, and the forty fish are forty looks at one unit. This is the shared coat of pseudoreplication, where the place is the true unit. To make the fish, or a group of fish, a real replicate, you must be able to assign the sound to it on its own: run many small tanks, give the speaker to half of them at random, and treat the tank as the unit, so the number of tanks is the n.
:::

::: answer exr:f4-04-factor
1. Factor 1; the 10 looks are worth 10 independent draws. 2. Factor $1 + 9 \times 0.5 = 5.5$; the 10 are worth roughly 2 independent looks. 3. Because the factor keeps growing with m, so the variance of the mean falls little once r is well above 0.
:::

::: solution exr:f4-04-factor
The factor $1 + (m-1)r$ says how the likeness inside a unit slows the gain from more looks. At r of 0 (1) the looks are independent and the factor is 1. At r of 0.5 with m of 10 (2) the factor is 5.5, so the mean of the 10 carries about the spread of $10/5.5$, near 2, independent looks. Raising m to 100 (3) raises the factor to about 50, nearly cancelling the $1/100$, so the honest spread of the mean barely falls: the extra looks mostly repeat the unit.
:::

::: answer exr:f4-04-two-designs
1. Design B, 30 mice, has the larger effective sample size, because it has more independent units. 2. With strong likeness inside a mouse, Design A is worth about 3 tries and Design B about 30. 3. Spend extra effort on more units, not on more looks per unit.
:::

::: solution exr:f4-04-two-designs
Confidence rests on the number of independent tries, which is the number of mice. Design B runs the drug on thirty mice and Design A on three, so B has ten times the independent tries even though both gather 300 cell readings. When cells within a mouse are strongly alike, the extra cells in Design A add little, so A is worth near its three mice and B near its thirty. The rule: to buy confidence, add units, not looks.
:::

::: answer exr:f4-04-trace-back
1. Because you cannot tell which cells share an animal, so you cannot collapse them to one number per animal. 2. A column naming the animal each cell came from. 3. Record the unit of every measurement as you take it.
:::

::: solution exr:f4-04-trace-back
The two-step cure needs you to group the looks by their unit, and the sheet has thrown that grouping away. Without an animal column every row looks independent, which is the miscount that causes pseudoreplication. One column giving the animal identity of each cell would let you take the mean per animal and then compare animals. The lesson is to record the unit of each measurement at the moment you make it, never after.
:::

::: answer exr:f4-04-repeated-measures
1. The unit is the plant, so the study has one unit. 2. The repeated kind, one unit measured again and again over time. 3. The ten readings can show how that one plant's height changed over the ten weeks, a growth curve for the plant, but not whether the feed works across plants.
:::

::: solution exr:f4-04-repeated-measures
The feed was given to one plant, so the plant is the unit and there is one of it. Counting the ten weekly heights as n of 10 is the repeated coat of pseudoreplication, because the ten are looks at one plant over time, strongly alike from week to week. What they honestly describe is the track of that single plant through the weeks. To ask whether the feed works, you need many plants, fed or not, each a unit.
:::

::: hint exr:f4-04-design-home
Start by naming the unit: the thing you could play music to, or not, on its own. A single pot by a speaker is one unit, so you need several pots per group. Technical replicates here are repeat readings of the saucer for one pot, which you average to steady that pot's value. Watch for warmth or draught near the speaker tangling with the sound.
:::

::: answer exr:f4-04-design-home
A good plan names the pot as the unit and runs several pots per group, say five with music and five without, because one pot could drink oddly on its own and you need the spread across pots. A technical replicate is a second or third reading of one pot's saucer drop on the same day, averaged into one number for that pot. The two-step analysis takes the mean saucer drop for each pot, then compares the five music means with the five quiet means. A guard against tangle is to keep all pots in the same light and warmth and deliver the music through a small speaker at each music pot, so heat or draught from one source does not ride with the sound.
:::

::: hint exr:f4-04-audit
Find the sentence that gives the sample size, often in the methods or a figure caption, and the sentence that says how the treatment was given. Set the two against each other: was the n the thing treated, or the thing measured.
:::

::: answer exr:f4-04-audit
A strong write-up names what the treatment was assigned to, and so the unit, states the reported n and whether it counts units or looks, and, where it counts looks, gives the honest n as the number of units and says the error bars and p value would widen once the looks are collapsed. Where it counts units, the write-up points to the clue that settled it, such as a methods line saying each value is the mean of several wells per animal, or a figure with one point per animal.
:::
