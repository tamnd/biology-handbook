---
title: Sheep, grass and winters
---

The Soay sheep, *Ovis aries*, of Hirta are small, brown and wild. The last people left the island in 1930, and sheep from the smaller island of Soay were brought over soon after. Since then nobody has fed them or shorn them. Most deaths come before the new grass does, and hunger is the main cause [@soayreport2015].

## Twenty-two Augusts

Panel (a) of @fig:l1-07-sheep shows the counts of 22 years [@soayreports2023]. The line does not climb and settle, as it did for the seals. It jumps, for example from 902 to 1,568 in one year and from 2,147 to 1,292 in another. But look at the range: in 22 years the count was never below 900 and never above 2,300.

::: figure fig:l1-07-sheep {fig=l1-07-sheep width=1 alt="Two graphs. Panel a, sheep counted in August from 2002 to 2023: the line zigzags between 902 in 2002 and 2,208 in 2009. A hollow square at 911 in 2009 is labelled predicted. Panel b, change to the next year against the number of sheep: 21 dots, with the factor from 0.5 to 2 up the side and a level line at 1. The dots with few sheep lie above the line, and most dots with many sheep lie below it. A straight falling line crosses the level line near 1,770 sheep. Two dots with a ring, near 2,150 and 2,200 sheep, stand at 0.60 and 0.93."}
The Soay sheep of Hirta. (a) The count of each August, and the 911 sheep that were predicted for 2009. (b) The factor by which the number changed until the next August, against the number of sheep. The scale up the side is one of factors: a halving is as far below 1 as a doubling is above it. The falling line is our own fit. The two dots with rings are the years 2009 and 2011. Counts from the annual reports [@soayreports2023].
:::

Now sort them, as you did with the fish. The middle of the 22 counts is 1,784 sheep. Take each year and ask: was the next count higher or lower?

| Sheep in August | Years | Next count higher | Next count lower |
| --- | --- | --- | --- |
| Fewer than 1,784 | 11 | 11 | 0 |
| More than 1,784 | 10 | 2 | 8 |

After each August with few sheep the number rose. After most Augusts with many sheep it fell. A straight line through the dots of panel (b) crosses "no change" at about 1,770 sheep.

But look also at how far the dots lie from the line. With about 2,150 sheep the number once fell by 40 percent and once by 7. So the crowd gives the direction, and something else decides how far.

## What else moves the numbers?

Weather is the first suspect. In 2009 the people of the project thought that they had it: the winters of the crashes had more rain in February than the others. Then they looked for the years that did not fit. In 1986 the population fell steeply, and that February was the driest of the whole record. In 2007 and 2008 there were many sheep and wet Februaries, and there was no crash [@soayreport2009]. A year later one of them went through all the years again with a better record of the weather, and found no single cause in the climate that fits all crashes. A high number of sheep came before each one, together with a shifted mix of ages and sexes [@soayreport2010].

The mix matters, because sheep are not alike. Old animals, lambs and rams die in a bad winter more often than ewes in their best years [@soayreport2015]. So the same weather can do different things to two populations of the same size [@coulson2001].

And what saved the sheep in the winter of 2008? The grass grew through that autumn and winter at an unusual rate, and the sheep ate it as it grew [@soayreport2009]. The model counted sheep and not grass.

::: evidence ev:l1-07-sheep (Does the number of sheep hold itself down?)
*Question.* Does the number of sheep fall more often when it is high?

*Method.* All sheep of the island were counted each August. We compare the change to the next August with the number of sheep, for 21 changes between 2002 and 2023 [@soayreports2023].

*Observation.* There is no second island where the number is held level, so this is an observation and not an experiment. For comparison we shuffle the 21 changes with a program and build new series from them. In such a series the crowd has no effect on the change.

*Result.* In the real series 19 of the 21 changes go towards the middle: up from below it or down from above it. In the shuffled series it is 13 on average. Among 40,000 of them, about two in a thousand reach 19.

*Rules out.* It speaks strongly against a population that only drifts up and down by chance.

*Open.* An error in a count makes the same false pattern: a count that is too high by accident is followed by a "fall". The test does not say how large these errors were, or whether grass or worms carry the effect.
:::

## Setting the level and shaking it

In the 1930s A. J. Nicholson argued that animal numbers are in balance, and that competition within the species makes the balance [@nicholson1933; @hixon2002]. In a rose garden in Adelaide Davidson and Andrewartha came to the opposite result. For 14 years they counted a tiny insect, *Thrips imaginis*, in the flowers, day after day. Four numbers that came mostly from the weather accounted for 78 percent of the variation between years [@davidson1948; @birch1993]. Andrewartha saw no effect of density, and no room for one [@birch1993].

Who was right? Two questions had been mixed. The first asks what shakes the numbers from year to year: for thrips and sheep, much of that is weather and food. The second asks why the numbers stay within bounds for decades. Rain takes no notice of how many sheep there are, so it can push the number, but it does not bring it back. Only a cause that pushes harder down when there are many, or up when there are few, brings the number back.

This gives the name its meaning. **Population regulation** is the tendency of a population to rise when it is small and to fall when it is large, so that it stays within bounds. A review said later that both sides were partly right [@hixon2002]. Regulation needs density dependence, but enemies can bring it as well as competition.

::: principle prin:l1-07-regulation (No regulation without density dependence) {scope="a population that nobody enters or leaves, over many generations" evidence=ev:l1-07-sheep}
A population that stays within bounds over many generations has a birth rate that falls, or a death rate that rises, when its density is high. Causes that take no notice of the density can move the numbers, but they do not bring them back.
:::

One study went through counts of 1,198 species. It found such a pull in 33 to 50 percent of them with some methods and in 66 to 94 percent with others [@brook2006]. The true share is still debated, because most series are short and most counts have errors [@johnson2024].

::: lab lab:l1-07-shuffled-sheep (Shuffle the sheep) {kind=data data=soay-sheep minutes=45}
*Question.* Could the pattern of the 22 sheep counts come about without any effect of the crowd?

*Your prediction.* In the real series 19 of 21 changes go towards the middle. Guess how many would do so in a series in which the crowd has no effect.

*Work.* You need the 22 counts in `extract/counts.csv` of the data set, 21 small cards and a calculator or a spreadsheet.

1. Divide each count by the one before it. For 2003 this gives $1{,}568/902 = 1.74$. Write each of the 21 factors on a card.
2. Shuffle the cards. Start with 902 sheep, turn the cards one by one, and multiply. You get 22 numbers.
3. Find the middle of your 22 numbers: the mean of the 11th and the 12th when they stand in order of size.
4. Go through the series. Count one point each time a number below the middle is followed by a higher one, or a number above the middle by a lower one.
5. Repeat steps 2 to 4 at least five times.

*What could be wrong.* Some factors may be large because a count was wrong, and shuffling does not remove such errors.

*Next.* Shuffle the 22 counts in place of the 21 factors, and count the points again. Why is the result now closer to 19?
:::

::: check chk:l1-07-two-causes
A cold spring kills 3 of each 10 butterflies in a meadow, whether there are 100 or 10,000. A fungus kills 1 of 10 when there are 100 butterflies and 6 of 10 when there are 10,000. Which of the two can regulate the population? Which can shake it?
:::
