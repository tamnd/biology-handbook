---
title: A life on one line
---

Go back to the weed at the foot of the wall. In early spring it is a flat ring of leaves, no wider than a coin. Then a thin stem goes up, with flowers and long pods. A few weeks later the pods split, and the plant is dead. Its seeds lie in the soil, some of them for years [@kramer2015].

You can write this life on one line: a seed, a time of growth, one time of flowers, an end. You can do the same for a whale or a person, and lay the lines side by side, as in @fig:l1-05-life-lines.

::: figure fig:l1-05-life-lines {fig=l1-05-life-lines width=1 alt="Seven bars on an axis of time from one week to three hundred years, with equal steps for equal ratios. Each bar is pale up to the age at which the female can breed and dark from there to the record age. Thale cress, about seven weeks, and black bamboo, 120 years, end with a coloured dot: they breed once and die. House mouse: 42 days and 4 years. Little brown bat: 210 days and 34 years. Great tit: 1 and 15 years. Human: 13 and 122 years. Bowhead whale: 22 and 211 years."}
Seven lives on one axis. Equal steps mean equal ratios, so the step from 1 to 10 years is as long as the step from 10 to 100. The dark part ends at the longest life on record, and most animals die long before it. Animals: females in the AnAge database [@demagalhaes2024]. Thale cress: fast lines [@kramer2015]. Bamboo: one form of black bamboo [@yamada2023].
:::

The house mouse can breed at 42 days, the little brown bat at 210 days and the bowhead whale at 22 years. By then each mouse born with the whale has been dead for many years. The bamboo grows for 120 years, flowers once and dies.

::: definition def:l1-05-life-history (Life history) {lean="none: a definition of life science with no formal content"}
The **life history** of an organism is the timetable of its life in numbers. It says how fast the organism grows, at what age and size it first breeds, and how often it breeds. It also says how many young it has, how large they are, and how the risk of death changes with age. For a species or a population it is the mean of these numbers over many individuals.
:::

The *age at maturity* is the age at which an individual can first breed. You will meet it in each section.

## Counting daughters

How many daughters does one egg leave, on average? If the answer is one, each female replaces herself, and the numbers stay about the same. If it is below one, the population shrinks.

You can count this by hand. Here is an example with made-up numbers for a small bird. We follow 1,000 eggs that hold females, and we count only the eggs of the next generation that hold females too. A bird breeds for the first time at the age of one year.

| Age (years) | Alive | Daughter eggs of each | Daughter eggs in all |
| --- | --- | --- | --- |
| 0 | 1,000 | 0 | 0 |
| 1 | 200 | 2 | 400 |
| 2 | 100 | 3 | 300 |
| 3 | 50 | 4 | 200 |
| 4 | 25 | 4 | 100 |
| 5 | 0 | 0 | 0 |

Each number in the last column is the product of the two before it. The sum of the column is 1,000. So 1,000 eggs leave 1,000 daughter eggs, or one for each egg. Such a table is a [[life-table>]], and the sum for each egg is the [[net-reproductive-rate>]]. Volume L2 builds on both. Here you only need the way of counting.

A bird of three years lays twice as many eggs as a bird of one year. Yet the birds of one year give twice as many eggs in all, because there are four times as many of them.

::: example ex:l1-05-wait-a-year (What does it cost to wait?)
Suppose that the birds of the table do not breed in their first year, and that nothing else changes. The 400 daughter eggs of the first year are gone. The sum is $300 + 200 + 100 = 600$, which is $600/1000 = 0.6$ for each egg.

A population with 0.6 daughters for each egg shrinks to a little more than one third in two generations, since $0.6 \times 0.6 = 0.36$. So a bird can afford to wait only if the waiting gives something back: more eggs later, larger young, or a better chance to live. The next sections look for such gains.
:::

## Time counts too

Early young have a second advantage, and it does not show in the sum. Take two made-up kinds of insect. In both, each female leaves two daughters and dies. In the first kind she does it at the age of one year, and in the second at the age of two years. Both leave two daughters for each egg. Start each with one female.

| Years | Matures at 1 year | Matures at 2 years |
| --- | --- | --- |
| 0 | 1 | 1 |
| 1 | 2 | 1 |
| 2 | 4 | 2 |
| 3 | 8 | 2 |
| 4 | 16 | 4 |

After four years the early kind has four times as many females. It has had four generations in the time of two. The effect depends on growth. In a population that keeps its number, each female leaves one daughter, and one times one is one, however fast the generations follow each other. So early breeding pays most where numbers grow.

Both tables say what early breeding gains, and nothing in them says what it costs. If there were no cost, an organism that breeds at birth, has countless young and never dies would leave the most offspring. The rest of the chapter asks what stands in the way.

::: check chk:l1-05-daughters-by-hand
In the table of the small bird, suppose that a new hunter on the island takes only birds older than two years, so that no bird reaches the age of three. How many daughter eggs does one egg now leave? Which rows changed?
:::
