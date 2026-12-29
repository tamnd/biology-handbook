---
title: The lottery of the forest
---

At night a storm throws down one old tree. By morning there is a hole in the forest, with a dozen seedlings at its edge. One of them will stand there in fifty years. Which one? Up to here we looked for reasons. Now suppose that there is none. Suppose that every tree of every species is equal: the same chance to die, the same chance to leave a young one in the hole. How long would the many kinds last?

## Play it by hand

Write the numbers 0 to 9 in a row. Trees 0 to 4 are of species A, and trees 5 to 9 are of species B. Now draw two digits by lot. The first digit is the tree that dies. The second is the parent whose seedling takes its place. If both digits are the same, draw again. Go on with the empty places.

| Draw | Dies | Parent | Trees of A | Trees of B |
| --- | --- | --- | --- | --- |
| start | | | 5 | 5 |
| 3, 7 | A | B | 4 | 6 |
| 0, 5 | A | B | 3 | 7 |
| 8, 2 | B | A | ? | ? |
| 6, 1 | B | A | ? | ? |
| 4, 9 | A | B | ? | ? |

The rows go 4 and 6, 5 and 5, then 4 and 6. Nothing pushes A up or B down. The numbers wander. But there is one place from which they do not come back. When the last A dies, no seedling of A can ever stand here again. So with nothing but luck, the forest loses its species one by one until one is left.

Volume E1 told the same story with copies of a gene in place of trees. There it is called [[genetic-drift>]].

## Two forests, one rule

Ten trees go fast. We let a computer play with 500 trees, 50 of each of ten species, and five deaths a year. That is one tree in a hundred, so a tree lives 100 years on average. @fig:l1-13-lottery-runs shows two runs of the same program.

::: figure fig:l1-13-lottery-runs {fig=l1-13-lottery-runs width=1 alt="Two graphs side by side, forest 1 and forest 2. Years from 0 to 20,000 along the bottom, trees of one species from 0 to 400 up the side. Ten lines start together at 50 trees and wander up and down. In both forests seven lines reach zero and three are left. In forest 1 the species A ends highest, with 302 trees, and B is lost near year 16,000. In forest 2 the species B ends highest, with 325 trees, and A has 100."}
Two runs of a lottery with equal species. Each line is one species, and A and B are the same two species in both runs. The numbers come from our own short program and not from a forest.
:::

A visitor who sees only forest 1 would say that A is the better tree. It is not. After 20,000 years seven of the ten species are gone in each run, and three are left.

How fast does it go? Draw two trees at random and ask whether they differ in species. With ten equal species they differ with a chance of 0.90. Each death lowers this chance a little, on average by the factor

$$ 1 - \frac{2}{N(N-1)} $$ {#eq:l1-13-lottery}

where $N$ is the number of trees. Nothing else is in it, not even the number of species.

::: example ex:l1-13-half-life (How long until half of the difference is gone?)
For $N = 500$ the factor is $1 - 2/(500 \times 499) = 0.999992$. To halve the chance it takes $0.693 \times 500 \times 499 / 2 = 86452$ deaths. At 5 deaths a year this is about 17,000 years. If a tree lives 100 years, it is about 170 lives of a tree.

A limit to check: with $N = 2$ the factor is $1 - 2/(2 \times 1) = 0$. One tree dies, and a child of the other takes its place. Then both are of one species, and the difference is gone after one death. The rule says the same.
:::

A handy form of the rule: the halving time is about $0.35\,N$ lives of a tree. A large forest loses its kinds slowly. For the 21,457 trees of the plot in Panama it would take about 7,400 lives, or 740,000 years. Chance destroys richness, but in a large forest it does so slowly. A forest can hold many kinds for ages without any reason that keeps them.

And the other door is open. If a few new species come in from outside or split off, they make up for the few that luck takes away. Stephen Hubbell built a whole theory on this, first for a dry forest in Costa Rica [@hubbell1979] and then for all communities of similar species [@hubbell2001]. Its name is the [[neutral-theory-of-biodiversity>]].

::: simulation sim:l1-13-lottery (A forest that draws lots) {sim=lottery}
The program `lottery` follows a forest of 500 trees with 10 species, 50 trees of each. All the numbers are made up. Each year 5 trees die, and any tree can be the one. A seedling takes the place at once, and its parent is another tree of the forest, picked by lot. No species is better than another. The program plays 4,000 such forests for 10,000 years and writes them to `sims/L1/lottery/out/`. Species 1 still has 51.3 trees on average, with a standard error of 1.4, so its mean has not moved from 50. But in each one forest species are lost. At the end 4.25 species are left on average, and the most common one has 257 trees. Two trees picked at random differ in species with the chance 0.606, down from 0.902. The exact value is 0.604.

*What it leaves out.* Real species differ in light, water, soil and enemies, and this can keep a rare species from being lost. Most real seeds fall close to their parent. The program does not say that a real forest works by lot. It shows what luck does when nothing else is at work.

*What to change.* In the folder `sims`, run `go run ./L1/lottery -trees 100`. In this small forest only 1.37 species are left on average after the same time. Then run it with `-outside 0.01`, so that one seed in 100 comes from outside the forest. Before you look, say if so few seeds can keep most of the 10 species.
:::

## The two doors, counted

On Barro Colorado the two doors have been counted, over 28 years. This table is for all stems from 1 cm on [@condit2012].

| Between the censuses of | Species at the start | Came | Lost |
| --- | --- | --- | --- |
| 1982 and 1985 | 296 | 2 | 1 |
| 1985 and 1990 | 297 | 4 | 7 |
| 1990 and 1995 | 294 | 4 | 5 |
| 1995 and 2000 | 293 | 4 | 6 |
| 2000 and 2005 | 291 | 5 | 5 |
| 2005 and 2010 | 291 | 3 | 6 |

Add the columns: 22 times a species came, and 30 times one was lost. The list went from 296 to 288. Over the same years 170,933 young trees joined the census, so one in about 7,800 was the first of a species new to the plot. The authors asked how many newcomers a pure lottery would need to hold the richness of this forest. The need and the count agree closely.

## What the lottery is good for

Does this mean that the forest is a lottery? No. The model fits one number, the richness. It must also stand up to others, and there it has trouble.

- Coral reefs in the Indian and Pacific Oceans differ from each other in ways that the neutral model does not give [@dornelas2006].
- Luck is slow. Robert Ricklefs argued that drift by itself cannot explain how fast forests change [@ricklefs2006].
- Neighbours in Ecuador differ more than the model allows (@sec:many-places-in-one-forest), and own neighbours harm (@sec:enemies-near-the-mother-tree). So trees of different species are not equal.

The lottery has another use. It tells you what to expect when nothing special is going on. A species that rises for thirty years, or a list that has lost eight kinds, needs an explanation only if the lottery cannot easily do the same. That is the job of a [[null-distribution]], built here from trees that die.

::: check chk:l1-13-lottery-winner
In forest 2 of @fig:l1-13-lottery-runs species B has 325 of 500 trees. A friend says: "B must be the best competitor." What do you answer, and what would you do to show it?
:::

::: check chk:l1-13-small-and-large
Two islands start with the same species. One holds 1,000 trees and the other 100,000. No seeds come from outside. Which loses its kinds faster, and by what factor?
:::
