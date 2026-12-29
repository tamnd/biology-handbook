---
title: The shortest supply
---

At Rothamsted in England lies a long field called Broadbalk. Since 1843 wheat has grown on it, almost every year, in long strips. Each strip gets its own mixture of fertilizer, and the mixture changes little over the decades [@poulton2024].

If a plant needs nitrogen, phosphorus and potassium, what happens when you give it two of them and leave out the third?

::: evidence ev:l1-03-broadbalk (Which mineral holds the wheat back?)
*Question.* Does wheat gain a little from each mineral that you add, or does one of them hold back all the others?

*Method.* Strips of the same field got no fertilizer, or nitrogen (N), or phosphorus (P) and potassium (K) with magnesium (Mg), or mixtures of these. The numbers are the mean harvest of grain of one variety over the years 1985 to 1990, in tonnes for each hectare [@poulton2024]. They are drawn in @fig:l1-03-broadbalk.

*Control.* One strip has had no fertilizer since 1843, and all strips share the field, the variety and the weather. But the strips are not repeated and not set out at random, because nobody asked for that in 1843. So a difference of a few tenths of a tonne may come from the soil of a strip.

*Result.* Without nitrogen, the other minerals added almost nothing: 1.30 tonnes against 1.18. Nitrogen by itself gave 2.79. Nitrogen with phosphorus gave 4.10, and nitrogen with phosphorus and potassium gave 5.54.

*Rules out.* It rules out the idea that each mineral adds its own fixed amount. If it did, all of them together would have given $1.18 + (2.79 - 1.18) + (1.30 - 1.18) = 2.91$ tonnes, about half of what was harvested.

*Open.* The strips tell what happens after more than a century of the same treatment, and not in the first year.
:::

::: figure fig:l1-03-broadbalk {fig=l1-03-broadbalk width=0.95 alt="A bar chart of the grain harvest in tonnes for each hectare, from 0 to 6, for five strips of the Broadbalk field. Nothing added: 1.18. Phosphorus, potassium and magnesium without nitrogen: 1.30. Nitrogen: 2.79. Nitrogen and phosphorus: 4.10. Nitrogen, phosphorus and potassium: 5.54. The first two bars are almost equal, and each later bar is much taller than the one before."}
Wheat on five strips of the Broadbalk field, mean of the years 1985 to 1990, one strip for each bar. The standard error that the source gives for such means is about 0.4 tonnes [@poulton2024].
:::

Read the bars as one shortage after another. On the poor strip nitrogen is the shortest supply. Give nitrogen, and the harvest rises until phosphorus runs short. Give phosphorus too, and it rises until potassium runs short.

## The idea and its name

::: definition def:l1-03-limiting-resource (Limiting resource) {lean="none: a term of biology, not a statement of mathematics"}
A **limiting resource** of a population at a place and a time is a resource of which more, with nothing else changed, would let the population grow more.
:::

Notice how the definition is tested: you add the resource and look. Measuring how much of it there is does not suffice. A soil can hold little of a mineral that the plant needs even less.

The rule behind the strips was written down in 1828 by Carl Sprengel, who studied soils in Germany. A plant that lacks one substance it needs does not thrive, however much there is of the rest. Later Justus von Liebig's books on farming made the rule famous under Liebig's name [@vanderploeg1999]. It is called the **law of the minimum**: growth is set by the supply that is shortest compared with the need.

"Compared with the need" is the important part. Wheat needs far more nitrogen than phosphorus. So a kilogram of nitrogen may be too little while a kilogram of phosphorus is plenty. So ask of each supply by itself: how much harvest could it pay for?

::: example ex:l1-03-minimum (Which supply runs out first?)
In this example with made-up numbers one tonne of grain takes up 20 kg of nitrogen, 4 kg of phosphorus and 5 kg of potassium. The soil of one hectare can give 100 kg, 12 kg and 40 kg.

*What each supply could pay for.* Nitrogen: $100/20 = 5$ tonnes. Phosphorus: $12/4 = 3$ tonnes. Potassium: $40/5 = 8$ tonnes.

*The harvest.* It stops at the smallest of the three, 3 tonnes. Phosphorus is limiting, although nitrogen is the mineral that the crop takes most of.

*Now add 12 kg of phosphorus.* It could then pay for $24/4 = 6$ tonnes. But the harvest rises only to 5 tonnes, because now nitrogen runs out first. The second half of the bag was partly wasted.
:::

In symbols, let $G_1$, $G_2$ and $G_3$ be the growth that each supply could pay for by itself.

::: model mod:l1-03-minimum (The law of the minimum) {lean="none: a rule about supplies, tested by field trials"}
*Assumptions.* The plant needs the substances in fixed shares. One substance cannot stand in for another. All other conditions stay the same.

*Result.* The growth is the smallest of the growths that the supplies allow:
$$ G = \min(G_1, G_2, G_3). $$ {#eq:l1-03-minimum}

*Where it fails.* A plant that is short of phosphorus can grow more roots and find more of it. A supply can help to get another one. The plants of a field are not all short of the same thing on the same day.
:::

Check it in a simple case. When two supplies are far larger than the third, only the third counts, and doubling it doubles the growth.

## A corner or a curve?

If the rule held exactly, the harvest should rise in a straight line with nitrogen, hit a corner and stay flat. Look at another set of strips of Broadbalk. They have plenty of the other minerals and more and more nitrogen (means of 1996 to 2000 for another variety [@poulton2024]).

| Nitrogen, kg for each hectare | Harvest, tonnes for each hectare | Gain from the last step |
| --- | --- | --- |
| 0 | 1.28 | |
| 48 | 3.18 | 1.90 |
| 96 | 5.28 | 2.10 |
| 144 | 6.10 | 0.82 |
| 192 | 7.16 | 1.06 |
| 240 | 7.62 | 0.46 |
| 288 | 8.00 | 0.38 |

The first two steps give about two tonnes each, and the last two less than half a tonne each. There is no sharp corner. The gain shrinks step by step. So the law of the minimum is a good first question, "which supply is shortest?", and a poor forecast near the bend.

Outside the farm the difference is larger. Stanley Harpole and co-workers collected 641 studies in which people had added nitrogen, phosphorus or both to lakes, seas and land. In more than half of them the two together did more than one would expect from each by itself. In 28 percent the plants responded only to both together, or to each of the two when it was added by itself [@harpole2011]. This is called co-limitation. A community of many species can be short of two things at once, since one species lacks this and its neighbour that.

In the green pond nitrogen and phosphorus are plentiful. The algae grow until something else is short, and that is often light, which they take from each other. Chapter 16, Matter, tells which of the two minerals counts in lakes.

::: check chk:l1-03-how-to-find-out
You suspect that nitrate limits the algae of a pond. A friend measures the nitrate and finds little. Why is this not enough, and what small trial with jars would you do?
:::
