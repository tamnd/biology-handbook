---
title: Parakeets in a city park
---

In the plane trees of Seville, in the south of Spain, a loud green flock comes in at dusk. The birds have long tails and red beaks, and the males have a dark ring round the neck. They are rose-ringed parakeets, *Psittacula krameri*, from Africa and southern Asia. A second kind, the grey and green monk parakeet, *Myiopsitta monachus*, comes from South America and builds large nests of sticks. Neither belongs to the old bird life of the city. Both came in cages. @fig:l1-06-parakeets shows what followed.

Between 1975 and 2021 traders brought more than 60,000 rose-ringed and more than 190,000 monk parakeets into Spain, all caught in the wild. Most came before 2005, because the European Union then stopped the trade in wild-caught birds. In Seville the trail leads to a park, where somebody let out a small group of both kinds in 1992 [@hernandezbrito2022]. What happened next? Dailos Hernández-Brito and co-workers counted. Parakeets sleep together in a few large trees, so for the rose-ringed kind they counted the birds that flew in to the roosts after the breeding season. For the monk kind they counted nest chambers and multiplied by the mean number of birds for a chamber.

::: figure fig:l1-06-parakeets {fig=l1-06-parakeets width=1 alt="Panel a: a drawing of a green parakeet with a red beak, a long tail and a dark ring with a red edge round its neck, on a branch. Panel b: a graph on an axis with equal steps for 1, 10, 100, 1,000 and 10,000 birds against the year from 2000 to 2021. Six filled dots for the rose-ringed parakeet stand at 10, 50, 1,000, 1,200, 1,367 and 6,300. Four rings for the monk parakeet stand at 8, 70, 96 and 1,487."}
Two kinds of parakeet in one city. (a) A drawing of a male rose-ringed parakeet. (b) The numbers that the paper prints in its text [@hernandezbrito2022]. The early values are rough, and the monk numbers of 2013 and 2021 are estimates. The team itself counted from 2013 on.
:::

The rose-ringed parakeet went from about 10 birds in 2000 to 6,300 in 2021. The authors give a mean growth rate of 0.23 per year. On the multiplying axis the dots climb over almost three steps of ten.

::: example ex:l1-06-parakeet-rates (A rate for each stretch of years)
A mean can hide much, so take the dots two by two. We leave out 2000, because a rate that rests on "about 10" birds is rough. From 2002 to 2011 the number went from 50 to 1,000. The ratio is 20, and $\ln 20 = 3.00$, so $r = \frac{3.00}{\qty{9}{a}} = \qty{0.33}{a^{-1}}$. That is a doubling every two years.

| Years | From | To | Rate per year |
| --- | --- | --- | --- |
| 2002 to 2011 | 50 | 1,000 | 0.33 |
| 2011 to 2013 | 1,000 | 1,200 | 0.09 |
| 2013 to 2015 | 1,200 | 1,367 | 0.07 |
| 2015 to 2021 | 1,367 | 6,300 | 0.25 |

The rate was never constant. It was high, then low, then high again. Two reasons are possible, and the numbers do not separate them. Perhaps the birds had bad years. Perhaps a roost was missed and found again later.
:::

## Why the start is so quiet

Compare the two kinds. In 2000 they had about the same number. In 2015 there were 1,367 of one kind and fewer than 100 of the other. Then the monk parakeet went from 96 to about 1,487 in six years, a rate of 0.46 per year. Had something held it back until 2015?

A slow start is common, and it has two causes that look alike. The first is arithmetic: a population at a constant rate is small for a long time, as the mat in the pond was. The second is a true lag: the rate itself is lower at the start than later. How could you tell them apart? On the multiplying axis, arithmetic gives a straight line from the first dot. A true lag gives a flat part and then a bend upwards.

A team tested this with 36 populations of deer, goats, sheep and other hoofed animals that people had set free in new places. In 17 of the 36 the slow start was longer than steady growth would give [@kelly2021]. So a true lag is common, and it is not a law. The mouflon, a wild sheep, shows the other case: two animals on an island in the far south became 100 in 12 years, a rate of 0.33 per year.

Why would the rate be low at first? Animals in a small group may find few mates, the founders may be old, or the first patch may be a bad one. For the parakeets of Seville nobody has shown which of these holds.

## What the numbers do not say

The counts say how many. Three more questions remain.

*What do the birds do to others?* Rose-ringed parakeets nest in holes in trees, and other animals need the same holes. The authors hold the parakeets responsible for the decline of the largest colonies of a threatened bat and of a threatened falcon in the region, because the parakeets fight them for the holes [@hernandezbrito2022].

*Why did these two species do it, when most released birds die out?* We see the winners. For each species that spreads, many cages were opened with no result, and nobody made a graph of them.

*Will it go on?* The line of @fig:l1-06-parakeets can be drawn on beyond 2021 with a ruler. At 0.25 per year the 6,300 birds would become a million in about 20 years. The ruler does not know how many holes and roosts the city has. For the monk parakeets the growth slowed after 2018. In 2019 the city began a programme that mainly lowers the breeding success of the rose-ringed kind, and workers take down nests of the other kind. The count of 2021 does not tell us yet what this work has done [@hernandezbrito2022].

To hold a population steady, you must remove as many as it gains. At a rate of 0.25 per year this is about 14 birds in a group of 50 and about 1,800 in a flock of 6,300, year after year. A population of a new species is cheapest to stop when it is hardest to notice.

::: check chk:l1-06-lag-or-arithmetic
A new weed covers 1, 2, 4, 8 and 16 square metres in five years in a row. People notice it in the fifth year and say: "It slept for four years." Did it?
:::

::: check chk:l1-06-winners-only
Somebody collects the growth rates of ten famous invaders and concludes that newly arrived species grow at 0.3 per year. What is missing from the collection?
:::
