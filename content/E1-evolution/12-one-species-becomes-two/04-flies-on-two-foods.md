---
title: Flies on two foods
---

The shrimps leave a doubt. They were apart for millions of years, and nobody watched. Can you see a barrier appear? In the 1980s Diane Dodd did, in a laboratory at Yale, with cages of the fly *Drosophila pseudoobscura* [@dodd1989].

All her flies came from one wild population of Bryce Canyon in Utah. They had been divided into eight cages. Four cages got food made with starch, and four got food made with maltose, the sugar of malt. Both foods are poor for this fly. It took several months until the populations were healthy. By then each had become adapted to its food. In the starch cages, for example, one form of the enzyme that cuts starch became more common. No fly ever moved from one cage to another.

Nobody chose flies by their partners. No one took out the flies that would have mated with a stranger, because no strangers were there. The only pressure that differed was the food. About one year after the start, Dodd asked a question that has nothing to do with food: with whom do these flies mate?

## The mating chamber

She took 12 virgin females and 12 males from each of two populations and put all 48 into a clear box. The flies of one population had the tip of one wing clipped, so that she could tell them apart. In the next test the other population was clipped. Then she wrote down each pair that mated, for 60 to 90 minutes. The result of one such test is a table with four numbers.

| | starch male | maltose male |
| --- | --- | --- |
| starch female | 22 | 9 |
| maltose female | 8 | 20 |

If the flies did not care, the four numbers would be about the same. But 42 of the 59 matings joined flies with the same food in their past, and 17 joined flies with different food.

To compare many such tables you need one number for each. Take the matings of like with like, subtract the matings of unlike, and divide by all.

::: definition def:e1-12-isolation-index (Isolation index) {lean="none: a definition of a measured index from counts"}
The **isolation index** of a mating test is
$$ I = \frac{m - u}{m + u}, $$ {#eq:e1-12-isolation-index}
where $m$ is the number of matings between partners of the same kind and $u$ the number between partners of different kinds.
:::

If all partners are of the same kind, $I$ is 1. If the flies do not care, $I$ is near 0. A value below 0 means that they prefer strangers.

::: example ex:e1-12-index-by-hand (The index of one box)
In the box above, $m = 22 + 20 = 42$ and $u = 9 + 8 = 17$. So
$$ I = \frac{m - u}{m + u} = 0.424. $$
Out of every ten matings, about seven were between flies of the same food and three between flies of different foods.
:::

## The test that makes it evidence

One box shows a preference. It does not show that the *food* has caused it. Perhaps any two cages that stay apart for a year become strangers, by chance, as in Chapter 7. This is where the design of eight cages pays off. Dodd also put together two cages of the *same* food.

In a box with two of the starch cages, the counts were 18 and 15 for the first females, and 12 and 15 for the second. That gives 33 matings within a cage and 27 between the cages, an index of 0.10, which is what chance easily gives with 60 matings.

::: evidence ev:e1-12-dodd (A barrier as a by-product)
*Question.* Do populations that adapt to different foods also begin to avoid each other as mates, although nobody selects for that?

*Method.* Eight cages from one population, four on starch and four on maltose, with no movement between them. After about a year, mating tests between all pairs of cages with different food. Before each test, the flies grew up for one generation on one ordinary food [@dodd1989].

*Control.* Mating tests between cages of the same food. These cages had been apart for as long as the others.

*Result.* All 16 pairs of a starch and a maltose cage gave a positive index, from 0.18 to 0.49, with a mean of 0.33. In 11 of the 16 the preference was larger than chance explains. The cages with the same food gave a mean of 0.05 for starch and of -0.01 for maltose, and none was larger than chance.

*Rules out.* Separation by itself does not do it, because cages with the same food were as long apart and did not avoid each other. The smell of the food does not do it, because all flies of a test grew up on the same ordinary food.

*Open.* The test does not say what the flies notice, or which genes changed. The barrier is also not complete.
:::

@fig:e1-12-dodd shows both kinds of test. The bars for the two kinds of test hardly touch.

::: figure fig:e1-12-dodd {fig=e1-12-dodd width=1 alt="Two panels. Panel a: two tables of four squares each, with the area of a filled circle in each square for the number of matings. In the upper table, starch and maltose flies, the circles on the diagonal are large, 22 and 20, and the other two are small, 9 and 8. In the lower table, two cages of starch flies, the four circles are nearly the same, 18, 15, 12 and 15. Panel b: a scale of the isolation index from minus 0.3 to 0.6. A bar for pairs of cages with different food runs from 0.18 to 0.49 with a mark at 0.33. A bar for two starch cages runs from minus 0.06 to 0.15 with a mark at 0.05. A bar for two maltose cages runs from minus 0.21 to 0.18 with a mark at minus 0.01. A line marks 0, no preference."}
Dodd's flies. (a) The matings in two of the boxes; the area of each disc shows the count. Above: a starch cage with a maltose cage. Below: two starch cages. The females are in the rows and the males in the columns. (b) The range of the index over all pairs of cages, with a mark at the mean. Values from [@dodd1989].
:::

## What a by-product is

How can a change in food change the choice of a mate? No one knows for this case, but one can say how such a thing could happen. An allele that helps to digest starch may also change the substances on the skin, and flies taste and smell each other in courtship. Or it sits on the chromosome close to an allele that does. Selection sees the digestion. The change in courtship comes along. It is a by-product in the sense of Chapter 8: a change that comes with a trait under selection, although it was not selected itself.

The monkeyflowers of @sec:barriers-one-after-another may be such a case too. A red tube brings hummingbirds to the flower. That it also keeps away the pollen of the pink neighbour may be a side effect.

This answers a puzzle that troubled Darwin. Sterile hybrids do no good to anyone. So how can natural selection make them? It need not. It works on food, heat and light, and the barriers come along.

::: check chk:e1-12-mean-of-two
In a third box, the counts of matings are 26 and 10 for the starch females, and 9 and 29 for the maltose females, with the starch males in the first place each time. Calculate the isolation index.
:::

::: check chk:e1-12-no-control
Suppose Dodd had tested only pairs of a starch cage and a maltose cage. Which other explanation could a reader then hold on to?
:::
