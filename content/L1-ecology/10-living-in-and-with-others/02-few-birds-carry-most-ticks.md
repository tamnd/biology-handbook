---
title: Few birds carry most of the ticks
---

A great tit, *Parus major*, weighs less than four sheets of printer paper. In a wood in southern Germany a team caught breeding great tits at their nest boxes, looked through the feathers, and counted the ticks [@rollins2021]. They wrote down one number for each bird and let it go. The team published the list, so you can look at it yourself.

In the spring of 2019 there were 365 birds and 681 ticks. The mean is $681 / 365 = 1.87$ ticks per bird. So a normal bird has about two ticks? Look at the list.

## What the mean hides

| Ticks on the bird | Birds found | Birds expected if ticks fell at random |
| --- | --- | --- |
| 0 | 145 | 56 |
| 1 | 75 | 105 |
| 2 | 52 | 98 |
| 3 | 36 | 61 |
| 4 | 20 | 29 |
| 5 to 7 | 18 | 15 |
| 8 or more | 19 | 0.3 |

The commonest number is none. Forty percent of the birds have no tick, and 19 birds have eight or more. One has 18. Now order the birds by their load and take the top fifth, 73 birds. They carry 442 of the 681 ticks, and $442 / 681 = 0.65$. A fifth of the birds feeds two thirds of the ticks.

The last column is the yardstick. Imagine that each of the 681 ticks drops on a bird by lot, and that each bird has the same chance. Chapter 1, The questions of ecology, threw squares on a field in this way. Even by lot, some birds get none and some get four. But hardly any bird would get eight. @fig:l1-10-ticks shows how far the real birds are from this.

::: figure fig:l1-10-ticks {fig=l1-10-ticks width=1 alt="Bars show the number of birds for each number of ticks from 0 to 18. They fall from 145 birds with no tick over 75, 52, 36 and 20 birds to a long low tail that ends with one bird at 18. A line with open dots shows what random throws would give: 56 birds with none, 105 with one, 98 with two, and almost none beyond seven."}
Ticks on 365 great tits in the spring of 2019 (bars), and what we expect if 681 ticks fall on the birds by lot (line). Data: Rollins and others [@rollins2021], from the open list.
:::

::: example ex:l1-10-variance-over-mean (One number for the clumps)
When things fall at random, the variance of the counts is about equal to their mean. So we divide the one by the other. For the birds of 2019 the variance is 7.52 and the mean 1.87, and $7.52 / 1.87 = 4.0$. Random throws would give 1. If each bird had the same number of ticks, the variance and the ratio would be 0. In 2018 the ratio was 21, because a few birds had more than forty ticks.
:::

Ecologists call this uneven spread [[parasite-aggregation>]]. Is it a habit of ticks on tits? In 1998 a group collected 49 published data sets of worms and other large parasites in wild hosts [@shaw1998]. Random throws fitted one of the 49. A curve for clumped counts fitted 45. So a host with a mean load is rare. Most hosts have few guests, and a few hosts have many.

## Why so uneven?

The list does not tell. Several causes give the same shape. Birds differ in where they feed, and a bird that searches near the ground meets more ticks. Ticks hatch in batches, so a bird that brushes the right grass gets twenty at once. Birds may differ in how well their body fights the bite. Each of these causes would clump the ticks, and a histogram cannot tell them apart. That needs a test, for example with birds moved by lot, and nobody did this here.

The shape has consequences all the same, whatever its cause:

- *The mean is a poor guest book.* "Two ticks per bird" is true and describes few birds.
- *A small sample misses the heavy loads.* If you catch five birds, you will often find no bird with eight ticks. In 2019 only 19 of 365 had so many.
- *The harm is uneven too.* If two ticks do little and twenty do much, then most of the harm falls on few birds, and a mean load near two tells you nothing about it.
- *Few hosts can feed most of the next generation.* One study looked at yellow-necked mice, *Apodemus flavicollis*, in the woods of northern Italy. The fifth with most ticks held about 80 percent of the potential to pass on a virus that ticks carry [@perkins2003].

::: check chk:l1-10-five-birds
A student catches five great tits and finds 0, 0, 1, 0 and 2 ticks. The student writes: "The wood has few ticks, 0.6 per bird." What is missing in this statement?
:::

::: lab lab:l1-10-ticks-on-tits (Three springs of ticks) {kind=data data=tit-ticks minutes=45}
*Question.* Is the spread of ticks over birds as uneven in each year, or was 2019 a special spring?

*Your prediction.* The mean was 1.87 ticks in 2019 and 6.17 in 2018. Will the share of the ticks on the top fifth of the birds be smaller, the same or larger in 2018? Write it down.

*Work.* You need the folder `data/L1/tit-ticks/extract/` of this handbook and a table program, or paper and a calculator. No network and no birds are needed.

1. Open `birds-by-ticks.csv`. It tells for each year how many birds had 0, 1, 2 and more ticks. Draw one histogram for each year with the same axes.
2. For each year work out the number of birds, the number of ticks and the mean.
3. Which share of the birds has no tick? What would random throws give? Use $e^{-m}$, where $m$ is the mean.
4. Open `ticks-per-bird.csv`. Order the birds of one year by their load. Add up the ticks of the top fifth and divide by all ticks.
5. Take five birds of 2018 by lot, for example with numbered slips of paper, and work out their mean. Do this ten times.

*What you should see.*

| Year | Birds | Ticks | Mean | Birds with none | Share on the top fifth |
| --- | --- | --- | --- | --- | --- |
| 2017 | 162 | 545 | 3.36 | 39 | 65 percent |
| 2018 | 283 | 1,746 | 6.17 | 102 | 80 percent |
| 2019 | 365 | 681 | 1.87 | 145 | 65 percent |

The ten means of step 5 jump. Many lie far below 6, and now and then one lies far above.

*What could be wrong.* Small ticks under the feathers are easy to miss. The birds were breeding adults at nest boxes, not all birds of the wood. The team did not catch the same number at the same time each year, and ticks have their season.

*Next.* The birds of one year came from twelve plots. Suppose that one plot has many ticks and the others have few. How would this change the histogram? Which column would you ask the team for?
:::

::: check chk:l1-10-equal-loads
In a fish farm each of 100 fish carries between 9 and 11 lice, and the mean is 10. Is the variance larger or smaller than the mean? What could make the loads so even?
:::

Most hosts live with few guests. Can such guests still move the numbers of a whole population? A bird of the moors gave one of the best answers, and then the answer became less neat.
