---
title: The breath of the air
---

On the side of the volcano Mauna Loa, in Hawaii, there is black lava and no forest. The wind comes from the open Pacific. In March 1958 an instrument began to measure the carbon dioxide of this air for Charles David Keeling. The first monthly mean was 316 molecules in each million. The measurements still go on, and anybody may download them [@noaamlo].

@fig:l1-16-mauna-loa shows what came out. The line rises, and it goes up and down on the way. The small waves are not errors of the instrument. The highest month is nearly always May, and the lowest is September or October. Year after year the air breathes.

::: figure fig:l1-16-mauna-loa {fig=l1-16-mauna-loa width=1 alt="Panel a, carbon dioxide at Mauna Loa in parts in a million from 1958 to 2026: a wavy line rises from 316 to about 429 and gets steeper. Panel b, the mean wave of one year: dots rise to 3.4 above the trend in May and fall to 3.5 below it in September."}
Carbon dioxide in the air at Mauna Loa, in molecules in each million. (a) The monthly means from March 1958 to November 2026. (b) The wave of one year: the mean difference between each month and the trend, for the ten years 2016 to 2025. Data from [@noaamlo].
:::

What breathes there? From May to September the forests, fields and grasslands of the north are green, and they take in more carbon than all living things there give back. In the northern winter the leaves are down, and the soil and the animals go on breathing out. The south has less land, so its seasons do not cancel the wave. The fall from May to September is about 6 molecules in each million.

## The slope

Now look at the rise. The steps grow.

| Year | Yearly mean, molecules in each million | Rise per year since the row above |
| --- | --- | --- |
| 1960 | 316.9 | |
| 1980 | 338.8 | 1.1 |
| 2000 | 369.7 | 1.5 |
| 2020 | 414.2 | 2.2 |
| 2025 | 427.4 | 2.6 |

Where does the extra carbon come from? A second group of bookkeepers adds up the coal, oil and gas that are burned, the cement that is made and the forests that are cleared. For the ten years from 2015 to 2024 they get this, in billions of tonnes of carbon a year [@friedlingstein2026]:

| Into the air | | Where it went | |
| --- | --- | --- | --- |
| coal, oil, gas and cement | 9.8 | stayed in the air | 5.6 |
| cleared land | 1.4 | into the sea | 3.2 |
| | | into plants and soil | 2.4 |
| together | 11.2 | together | 11.2 |

One molecule in each million of the air stands for 2.12 billion tonnes of carbon. From 2015 to 2025 the line on the volcano rose by 2.63 a year. This is $2.63 \times 2.12 = 5.6$ billion tonnes. The two books agree. The errors are not small: the land takes up 2.4 with a margin of 0.8.

So about half of what people release stays in the air, and sea and land take the rest. Chapter 17, People in the web, asks what follows.

## Where the carbon is

The air is a small pool. @fig:l1-16-carbon-pools sets it beside the others, with the numbers for the time before industry, about 1750, when the flows were near balance [@canadell2021].

::: figure fig:l1-16-carbon-pools {fig=l1-16-carbon-pools width=1 alt="Five squares whose areas show billions of tonnes of carbon: air 591, plants 450, soil 1,700, surface of the sea 900, sea below 37,100. Arrows carry the yearly flows: 113 from air to plants, 61 back, 52 from plants to soil, 52 from soil to air, 54 each way between air and sea, 275 each way between the surface and the sea below."}
The carbon of five pools about the year 1750, in billions of tonnes, and what flows between them in a year. The area of each square shows the amount. The number of years in each square is its residence time. Data from [@canadell2021]. The flows are rounded so that each pool balances, and the split of the flow out of plants uses the mean of [@collalti2019].
:::

Work out one of them yourself. Each year 113 go from the air to plants and 54 to the sea. So an atom stays in the air for $591/(113 + 54) = 3.5$ years on average. In plants it is 4 years, a mean over grass that lives for weeks and wood that stands for a century.

Of 100 atoms, 91 are in the sea below the surface at any time, and only one is in a plant. Life is a short stop on the way.

The figure leaves out much. It has no permafrost, no rivers and no rocks, and it treats each pool as well mixed. It is good for the question "where is the carbon?" and poor for "what happens in this forest?".

::: simulation sim:l1-16-carbonatom (A million years of one carbon atom) {sim=carbonatom}
The program `carbonatom` follows one carbon atom through air, plants, soil, the surface of the sea and the deep sea. The pools and flows are those of the natural cycle about the year 1750 [@canadell2021]. The share of photosynthesis that plants keep, 0.46, is a mean over many forests [@collalti2019]. At each moment chance decides if the atom leaves, and by which way. The mean stay in a pool is the pool divided by the flow out of it. For the air this is $591/167 = 3.5$ years, for plants 4.0, for soil 33, for the surface of the sea 2.7 and for the deep sea 135. The program writes the diary of the atom to `sims/L1/carbonatom/out/`. In a million years the atom leaves the air 3,852 times. Half of the times it is back within 16 years. It is in the deep sea for 91.6 percent of the time, and 91.1 percent of the carbon is there. In the air it spends 1.36 percent of the time, and the air holds 1.45 percent of the carbon.

*What it leaves out.* Each pool is well mixed, so a leaf and a trunk count as one. Rivers, rocks, frozen soils and the carbon that people have added since 1750 are missing. The stay of one atom in the air is not the time for which extra carbon dioxide stays there. An atom that goes into the sea changes places with one that comes out.

*What to change.* In the folder `sims`, run `go run ./L1/carbonatom -years 1000`. In this short walk the atom is in the deep sea for 98 percent of the time and never enters a plant. Then run it with `-plants 225`, half the carbon in plants with the same flows. Before you look, say what happens to the mean stay in a plant and to the share of time there.
:::

## A trap

An atom stays in the air for only 3.5 years. Does that mean that the extra carbon dioxide will be gone in a few years, if we stop adding it?

It does not. When an atom goes from the air into the sea, another one comes out. The two change places, and the amount in the air stays the same. The 3.5 years measure this *swap*. The extra amount falls only by the *difference* between what goes in and what comes out, and this difference is small beside the flows.

::: estimate est:l1-16-extra-carbon (How long for the extra carbon?)
In 2024 the air held about 898 billion tonnes of carbon, which is 307 more than about 1750. Sea and land took up $3.2 + 2.4 = 5.6$ a year. If all release stopped today and the two went on at the same rate for ever, the extra would be gone after
$$ \frac{307}{5.6} = 55 \text{ years.} $$
In truth the uptake gets weaker as the extra gets less, because it is the extra that drives it. So the time is much longer than 55 years.
:::

Two questions, two times: how long does an atom stay, and how long does a change last?

## Lab

::: lab lab:l1-16-mauna-loa (The slope and the breath) {kind=data data=mauna-loa-co2 minutes=60}
*Question.* How fast does the carbon dioxide at Mauna Loa rise, and has its wave within a year changed?

*Your prediction.* Write down two numbers before you begin: the value for May of next year, and by how much you think you may be wrong.

*Work.* Use the table, or open the whole data set in a spreadsheet.

| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2024 | 422.8 | 424.6 | 425.4 | 426.5 | 426.9 | 426.9 | 425.6 | 423.0 | 422.0 | 422.4 | 423.9 | 425.4 |
| 2025 | 426.7 | 427.1 | 428.2 | 429.6 | 430.5 | 429.6 | 427.9 | 425.5 | 424.4 | 424.9 | 426.5 | 427.5 |

1. For each year, find the highest and the lowest month and the fall between them.
2. Compare January 2024 with January 2025, then February with February, and so on. Take the mean of the twelve differences. Why is this better than December minus January of one year?
3. Use the slope of the last ten years, 2.6 a year, to forecast May 2026. The measured value was 432.3 in May 2026. How far off were you?
4. Compare the mean wave of 1959 to 1968 with that of 2016 to 2025, from the whole data set. The column without the season helps you.

*What could be wrong.*

- *One place.* One mountain stands for the whole air only because the winds mix the air. Other stations have other waves.
- *A gap.* An eruption stopped the instrument on 29 November 2022. Until July 2023 the numbers come from the next mountain, 34 km to the north.

*Next.* Find the numbers of a station near the South Pole at the same address. Say first how its wave should look.
:::

::: check chk:l1-16-two-books
The people who add up coal and oil never look at the volcano. Why does it matter that the two results agree? What would you think if the air had gained more than people had released?
:::
