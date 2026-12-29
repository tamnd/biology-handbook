---
title: Where people looked
---

In gardens and parks of southern Vietnam, Cambodia and Thailand you can meet the *yellow-vented bulbul*, *Pycnonotus goiavier*, a brown bird with a patch of yellow under its tail. GBIF, an open library of records of living things, holds 48,370 records of it from mainland Southeast Asia for the years 2005 to 2024 [@gbifbulbul2026]. Where does this bird live?

The easy answer is a map of the records, as in panel (a) of @fig:l1-04-bulbul-map. Cut the region into squares of 1 degree, about 110 km from south to north, and shade each square by its number of records. The darkest square is the one with Bangkok, with 14,064 records. Is Bangkok the capital of the bulbul?

## A second count

Ask for one more number: how many records of *any* bird does the square have? In the square with Bangkok there are 1,095,718. It is where the watchers are. Ten squares out of 144 hold more than half of all bird records of the region.

Now divide. In the square of Bangkok the bulbul makes up 14,064 of 1,095,718 records, or 13 of each 1,000. In the square with Phnom Penh it makes up 8,909 of 197,386, or 45 of each 1,000.

The records of all birds measure how hard people looked, which is called the [[sampling-effort>]]. A record of the bulbul needs two things, a bulbul and a person who looks. The share of the bulbul among all bird records is a first way to take the person out. In Volume F4 you met [[sampling-bias]]: a sample that reaches some members of a population more easily than others. Such a sample does not get better by being large.

::: figure fig:l1-04-bulbul-map {fig=l1-04-bulbul-map width=1 alt="Three maps of mainland Southeast Asia from 8 to 24 degrees north, cut into squares of one degree. Panel a, records of the bulbul: a few dark squares in Thailand and Cambodia, many pale ones, and nothing in the north. Panel b, records of all birds: dark squares in the north as well as in the south. Panel c, corrected: squares with a dot, where the bulbul was recorded, fill the south up to about 20 degrees north; squares with a cross, looked at enough with no bulbul, stand mostly in the north; and grey squares, hardly looked at, lie among them. A scale bar shows 500 kilometres."}
One bird, three maps. (a) Records of the yellow-vented bulbul, 2005 to 2024. (b) Records of all birds in the same squares and years. (c) Three kinds of squares. The text explains "enough". Only squares with at least half land are shown. Counts from GBIF, 29 December 2026 [@gbifbulbul2026]; coast from Natural Earth [@naturalearth2024].
:::

## When does "no record" mean "not there"?

Fifty of the 144 land squares have no record of the bulbul. They are not all alike. The square with Hanoi has 25,224 records of birds and not one bulbul. A square in the east of Myanmar has 4 records of birds and not one bulbul. The first zero says much. The second says almost nothing.

We can put a number on it. Of the squares with bulbuls, half have a share above 2.8 of 1,000 bird records, and half below. Take this middle value as the typical one. In a square with 4 bird records you would then expect $4 \times 0.0028 = 0.01$ records of the bulbul. In the square of Hanoi you would expect $25{,}224 \times 0.0028 = 71$, so there the zero needs a reason.

::: example ex:l1-04-chance-of-none (How many looks are enough?)
Suppose that each record of a bird has the same chance $p = 0.0028$ to be a bulbul, and that the records are independent. The chance that one record is no bulbul is $1 - p$. The chance that none of $n$ records is one is
$$ (1-p)^n. $$

| Bird records $n$ | Expected bulbuls $np$ | Chance of none |
| --- | --- | --- |
| 4 | 0.01 | 0.99 |
| 429 | 1.2 | 0.30 |
| 1,072 | 3.0 | 0.05 |
| 25,224 | 71 | less than $10^{-30}$ |

So we call a square "looked at enough" when three bulbuls would be expected in it. With this $p$ it takes 1,072 records.

*Limit to check.* For $n = 1$ the chance of none is $1-p$, nearly 1. One look tells you almost nothing about a bird that is seen once in 357 records.
:::

Both suppositions are too kind. Bulbuls can be rarer in a place than the typical share. And records are not independent: a birdwatcher who visits one marsh a hundred times sends in thousands of records and never sees a garden. So a careful person asks for more than three. Volume L9 does this better, with repeated visits to the same place and the [[detection-probability>]].

## How large is the area?

Now count the area in two ways. Without the correction, 94 squares have a bulbul, together about 1.12 million square kilometres, and each empty square counts as "not there".

With the correction, the 50 empty squares split in two. In 27 of them people looked enough, and there is no bulbul. In the other 23, with 0.26 million square kilometres, people hardly looked. So the honest answer is a range: from 1.12 million square kilometres, if none of the 23 has the bird, to 1.38 million, if all of them have it.

Can the climate help with the 23? Sort the 144 squares by the mean temperature of the coldest month [@nasapower2026]. The bird is in all 54 squares with a coldest month of 22 °C or more, and in none of the 25 squares below 14 °C. Of the 23 squares that hardly anybody looked at, 11 are below 14 °C. The bird is probably missing there, and the upper end of the range comes down.

Does cold stop the bulbul? This count does not show it. North and south also differ in the dry season, the plants, the other bulbuls and the way the land is used. The cold is a good suspect, and no more.

## The same fault in the whole library

Alice Hughes and co-workers looked at 742 million records of 374,900 species. The records came from less than 7 percent of the surface of the globe, when they cut it into small cells [@hughes2021]. A map of species can turn into a map of roads and cities.

What can you do about it? A program that draws a map from records compares them with a *background*, the climates that were on offer. People used to take it from random points of the region. Steven Phillips and co-workers took it from the records of *all* species of the same group, for 226 species. Then the background has the same roads in it as the records, and the maps became better on average for each method that they tried [@phillips2009]. Our division by all bird records is the simplest form of this repair.

::: lab lab:l1-04-where-is-it-on-the-map (Where is it on the map?) {kind=data data=bulbul-map minutes=60}
*Question.* How large is the area of one species in a region, first as the dots have it and then with a correction for where people looked?

*Your prediction.* Will the corrected area be smaller, larger, or the same? Write down why.

*Work.* You need the table below and a pocket calculator. It has 12 of the 144 land squares, and the folder `bulbul-map` has all of them.

1. Without the correction: count the squares with a bulbul, and multiply by 11,800 km², the mean area of a square.
2. Work out the share of the bulbul, in records of 1,000, for each square that has it. Order the six shares and take the mean of the two in the middle.
3. Work out how many bird records a square needs before three bulbuls are expected.
4. Mark each square without a bulbul as "looked at enough" or "hardly looked at".
5. Write the area as a range, from the squares with the bulbul to these plus the squares that were hardly looked at.

*What could be wrong.* Your middle share comes from few squares, so it differs from the 2.8 of the text. Try steps 3 to 5 with both values.

*Next.* Choose a common species of your own country. The page of GBIF shows its records on a map. Look for a region with many records of its group and none of your species. If you go outside to look for it, stay on public paths, keep away from traffic and from the edge of water, take water against the heat, and go home when you hear thunder. Take only notes and pictures. Never put the exact place of a rare species on an open page.
:::

| Square (degrees north, east) | Records of birds | Records of the bulbul |
| --- | --- | --- |
| 13, 100 (Bangkok) | 1,095,718 | 14,064 |
| 11, 104 (Phnom Penh) | 197,386 | 8,909 |
| 10, 106 (Ho Chi Minh City) | 31,325 | 734 |
| 16, 102 | 112,889 | 250 |
| 18, 98 (Chiang Mai) | 324,566 | 43 |
| 19, 103 | 8,261 | 3 |
| 21, 105 (Hanoi) | 25,224 | 0 |
| 21, 101 | 31,122 | 0 |
| 22, 103 | 12,590 | 0 |
| 13, 108 | 429 | 0 |
| 18, 105 | 680 | 0 |
| 21, 99 | 4 | 0 |

::: check chk:l1-04-lab-result
Give your results for steps 1 to 5 of @lab:l1-04-where-is-it-on-the-map.
:::

::: check chk:l1-04-two-zeros
Two squares have no record of a frog. The first has 3 records of frogs of all kinds, the second 5,000. In both squares somebody plans a road and writes "the frog does not occur here". What do you answer in each case?
:::
