---
title: Fitness as a number
---

Follow two finches through their whole lives. One lives for ten years, raises many chicks, and three of them live to breed. The other is large and strong, dies in its second year, and leaves nothing. In the next generation the first bird counts three times and the second not at all. This is how the biologists of Daphne Major scored a life: they counted the offspring that joined the breeding population [@grant2011]. A long life and many fledglings both helped, but only because they led to that number.

The count has a name, and the name misleads many people. It does not mean health, strength or speed.

::: definition def:e1-05-fitness (Fitness) {lean="none: a definition of life science with no formal content"}
The **fitness** of a type of organism is the mean number of offspring that one individual of this type leaves in the next generation, counted at the same stage of life, in stated surroundings.
:::

Three parts of the definition do work. It speaks of a type, such as "birds with thick beaks", and of a mean, because one bird can have bad luck. It counts from one stage to the same stage, for example from breeding bird to breeding bird, so that both survival and breeding are inside it. And it names the surroundings, because the number changes with them. The thick beak that raised fitness in 1977 did not raise it in 1985, as the next section shows.

Often you cannot count all the offspring, but you can compare two types. What matters for the next generation is the comparison anyway. If type A leaves 1.26 breeding offspring each and type B leaves 1.20, then A gains on B, whatever the total does.

::: definition def:e1-05-relative-fitness (Relative fitness) {lean="none: a definition of life science with no formal content"}
The **relative fitness** $w$ of one type compared with another is the fitness of the first divided by the fitness of the second. A type with $w = 1$ neither gains nor loses against the other.
:::

In the example, $w = 1.26/1.20 = 1.05$. In words: for each 100 offspring of type B, an equal number of parents of type A leave 105. When $w$ is below 1, people often quote the missing part instead. A type with $w = 0.91$ has a disadvantage of 0.09, or 9 percent.

## Two clones

What does a relative fitness of 1.05 do in the long run? Take the easiest case, two clones. Bacteria divide, and each daughter is a copy of its mother, so a type stays a type. All the cells that come from one cell in this way form a clone. Put two clones in one flask. In each generation a cell of the first clone leaves 1.05 times as many cells as a cell of the second.

Do not follow the numbers of cells. Follow their ratio: the number of cells of the first clone divided by the number of the second. Suppose that the ratio is $1/99$ today, so 1 cell in 100 belongs to the first clone. After one generation the top of the fraction has grown 1.05 times more than the bottom, so the ratio is $1.05/99$. After two generations it is $1.05 \times 1.05/99$. The same factor comes back in each generation.

::: proposition prop:e1-05-odds-multiply (Selection multiplies the ratio)
Two clones live together without mutation and without chance, and the first has the constant relative fitness $w$ compared with the second. Let $r_0$ be the ratio of the first clone to the second at the start. After $t$ generations the ratio is
$$ r_t = r_0\, w^t. $$

::: proof
Let there be $a$ cells of the first clone and $b$ cells of the second, with $b > 0$, so the ratio is $a/b$. In one generation each cell of the second clone leaves $k$ cells, and each cell of the first leaves $wk$, because its fitness is $w$ times as large. The numbers become $wka$ and $kb$. Their ratio is $wka/(kb) = w\,(a/b)$, and $k$ has cancelled. So one generation multiplies the ratio by $w$, whatever $k$ is. Food may run low and $k$ may fall, but both clones feel it. After $t$ generations the ratio has been multiplied by $w$ a total of $t$ times, which is $w^t$.
:::
:::

::: lean prop:e1-05-odds-multiply
:::

The proof shows why the ratio is the right thing to follow. The total can grow, shrink or stay the same, and the ratio does not notice. It also shows that a small number gets its strength from being repeated. The factor 1.05 is close to 1, but multiplied by itself 95 times it is about 103.

::: example ex:e1-05-half-way (When does the first clone reach one half?)
The first clone starts as 1 cell in 100, so $r_0 = 1/99 = 0.0101$. It makes up half of the population when the ratio is 1. How many factors of 1.05 make 99? Logarithms give $\log 99 / \log 1.05 = 94.2$, so generation 95 is the first with more than one half. Check: $0.0101 \times 1.05^{95} = 1.04$, a little above 1.

The answer to the second question of your prediction is therefore about 100. For bacteria that divide once in an hour this takes four days. For a finch with a generation of about 4.5 years [@grant2002] the same number of generations would take more than 400 years.
:::

::: proposition prop:e1-05-fitter-clone-wins (The fitter clone takes over)
Under the same assumptions, let $w > 1$ and let the share of the first clone at the start be larger than 0. Then its share tends to 1 as the number of generations grows.

::: proof
If the first clone is everything at the start, its share is 1 and stays 1. Otherwise the ratio $r_0$ is a number above 0. The share $p$ of the first clone and the ratio $r$ belong together: $p = r/(1+r) = 1 - 1/(1+r)$. Write $w = 1 + d$ with $d > 0$. Multiplying out the $t$ factors gives $w^t \ge 1 + td$, which grows past every bound. So $r_t = r_0 w^t$ grows past every bound, $1/(1+r_t)$ tends to 0, and the share tends to 1.
:::
:::

@fig:e1-05-clone-ratio shows both statements at work, for five values of $w$. On the left is what you would see in the flask: for a long time almost nothing, then a fast rise, then a slow finish. On the right is the ratio on an axis on which each step up is ten times more. There each curve is a straight line, because each generation multiplies by the same factor.

::: figure fig:e1-05-clone-ratio {fig=e1-05-clone-ratio width=1 alt="Two graphs side by side with the generation from 0 to 300 along the bottom. Panel a, the share of the first clone from 0 to 1: the curve for w equal to 1.2 climbs near generation 26, the curve for 1.05 near 95, the curve for 1.02 near 233; the curves for 1 and 0.95 stay near 0. Panel b, the ratio of the first clone to the second on an axis in powers of ten: the same five cases are straight lines that all start at one hundredth. Three rise, the steepest for 1.2, one is flat, and one falls."}
Two clones, calculated with the program `selection-ratio`. (a) The share of the first clone, which starts at 1 in 100. (b) The ratio of the first clone to the second, on an axis in powers of ten. The S-shaped rise in (a) comes from a straight line in (b).
:::

::: simulation sim:e1-05-selection-ratio (Two clones in one flask) {sim=selection-ratio}
The simulation `selection-ratio` makes two clones, divides them generation by generation, and keeps the place full. The check: the ratio is multiplied by exactly $w$ in each generation, and after $t$ generations it is $r_0 w^t$. The run shows that the first clone passes one half in generation 26 for $w = 1.2$, in generation 95 for 1.05, and in generation 233 for 1.02. It leaves out mutation and chance, and $w$ stays the same when a clone becomes common. Run it with `-w 1.01`, and the wait is about twice as long as for 1.02. Run it with `-start 0.0001`, and the rise comes later but is as steep as before.
:::

What do the clones teach about the finches? The direction of the change follows from the relative fitness, and a small advantage is enough if it lasts. But look at the assumptions, for each one can fail. Finches mix their genes in each generation, so a "type" does not stay a type; Chapter 6 deals with that. A single new cell can be lost by accident, whatever its fitness, which is [[genetic-drift>]], and Chapter 7 takes it up. And $w$ has to stay the same. On Daphne Major it did not, and that is the next section.

::: check chk:e1-05-fitness-word
A newspaper calls the fastest cheetah "the fittest". What would you have to count before you could agree, in the sense of @def:e1-05-fitness?
:::

::: check chk:e1-05-ratio-step
Two clones start with 200 cells of the first and 800 of the second. The relative fitness of the first is 1.1. Give the ratio at the start, after one generation and after two. Do you need to know how many cells there are after two generations?
:::

::: check chk:e1-05-below-one
A clone has $w = 0.95$. What happens to its share over many generations, and which line of @fig:e1-05-clone-ratio shows it?
:::
