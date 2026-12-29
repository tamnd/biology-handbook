---
title: More shells, more kinds
---

Two friends walk along the same beach after the same tide. One turns over 20 shells, notes the kinds and puts them back. The other does the same with 200. In the evening they compare. The first has seen ten kinds and the second twenty-three. Which beach is richer? There is only one beach.

Nobody would fall for this with two friends and one beach. With the Silurian and the Neogene it is easier to fall for. So let us find out how a count grows when nothing changes but the number of finds.

## A sea with four kinds

Take the smallest case. A sea has four kinds of shells, and the numbers are made up. Half of all shells are of kind 1, 30 percent of kind 2, 15 percent of kind 3 and 5 percent of kind 4. You draw one shell, note it, put it back and stir. How many kinds do you see after two draws?

Take the kinds one by one. You miss kind 4 in one draw with the chance 0.95. You miss it twice with the chance $0.95 \times 0.95 = 0.9025$. So you see it at least once with the chance $1 - 0.9025 = 0.0975$. The table does the same for the other three.

| Kind | Chance in one draw | Chance to miss it twice | Chance to see it |
| --- | --- | --- | --- |
| 1 | 0.50 | 0.2500 | 0.7500 |
| 2 | 0.30 | 0.4900 | 0.5100 |
| 3 | 0.15 | 0.7225 | 0.2775 |
| 4 | 0.05 | 0.9025 | 0.0975 |

Add the last column: 1.635. That is the mean number of kinds in two draws. The sum is right because each kind adds one to your count if it turns up, and nothing if not. Do the same for more draws, and the mean grows.

| Draws | 1 | 2 | 5 | 10 | 20 | 50 | 100 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Mean number of kinds | 1.00 | 1.64 | 2.58 | 3.18 | 3.60 | 3.92 | 3.99 |

The count climbs fast, then slowly, and it creeps up to 4. The sea had four kinds all the time.

Now with letters. Let $S$ be the number of kinds in the sea, $n$ the number of draws, and $p_i$ the chance that one draw gives kind $i$.

::: proposition prop:e4-16-more-draws-more-kinds (More draws, more kinds)
A world has $S$ kinds, and one draw gives kind $i$ with probability $p_i$, a number from 0 to 1. The draws are independent. Then the mean number of kinds found in $n$ draws is
$$ \sum_{i=1}^{S} \bigl( 1 - (1 - p_i)^n \bigr). $$
It never falls when $n$ rises, and it is never above $S$.
:::

::: proof
Look at one kind $i$. One draw misses it with probability $1 - p_i$. The draws are independent, so all $n$ draws miss it with probability $(1 - p_i)^n$. It is found at least once with probability $1 - (1 - p_i)^n$.

Let kind $i$ count 1 if it is found and 0 if not. The mean of this count is the probability to find it. The number of kinds found is the sum of these counts, and the mean of a sum is the sum of the means. That gives the formula.

One more draw multiplies $(1 - p_i)^n$ by $1 - p_i$, a number from 0 to 1. So the chance to miss kind $i$ never grows, and no term of the sum falls. Each term is at most 1 and there are $S$ of them, so the sum is never above $S$.
:::

The proof checks the arithmetic and not the rocks. A dig is no bowl of shells: finds come in clusters, a bed may give only one habitat, and people pick up what is large. The formula says what the number of finds does if nothing else plays a part.

@fig:e4-16-draws shows a sea of 24 kinds, which is nearer to a real one: few kinds are common and many are rare.

::: figure fig:e4-16-draws {fig=e4-16-draws width=1 alt="Four panels with one sea of 24 kinds of shells, drawn as 24 places in a grid. After 10 finds 7 places are filled, after 40 finds 15, after 160 finds 23, and after 640 finds all 24."}
One sea, four samples. A filled place is a kind that was found, an empty one a kind that was missed. A computer drew the finds at random from made-up shares; the most common kind has 26.5 percent of all shells and the rarest 1.1 percent. This result is simulated.
:::

From panel (a) to panel (d) the number of kinds rises from 7 to 24. A person who takes the four panels for four periods would write that variety rose more than threefold. The formula gives the mean for such samples: 6.8, 15.1, 22.7 and 24.0.

## The cure: the same number of draws

If unequal samples mislead, take equal ones. The friend with 200 shells picks 20 of them with closed eyes and counts again. Now both counts are fair.

::: definition def:e4-16-equal-size (Sampling to equal size) {concept=sampling-standardisation lean="none: a rule for comparing collections"}
**Sampling to equal size** means: before you compare the number of kinds in two collections, take from each a random sample with the same number of finds, and compare the kinds in these samples.
:::

You need no dice. The formula gives the mean at once, with $p_i$ as the share of finds that kind $i$ has in the collection. Ecologists use the same step for living plants and animals under the name [[rarefaction>]].

Does it always put the richer sea first? Test it before you trust it. Sea A has 20 kinds, all equally common. Sea B has 25 kinds, but one of them makes up 52 percent of all shells and the other 24 have 2 percent each.

| Draws from each sea | A (20 kinds) | B (25 kinds) |
| --- | --- | --- |
| 20 | 12.8 | 9.0 |
| 50 | 18.5 | 16.3 |
| 200 | 20.0 | 24.6 |

With 20 or 50 draws the poorer sea looks richer. In sea B most draws bring the same shell again. So equal samples compare two things at once: how many kinds there are, and how evenly the finds are spread over them. A fair count needs equal samples that are also large.

::: simulation sim:e4-16-sampling-curve (Two worlds and two collections) {sim=sampling-curve}
The program `sampling-curve` draws fossils from two worlds that do not change. World A has 150 kinds and world B has 60. In each of them a few kinds are common and many are rare. All the numbers are made up. The program writes the counts to `sims/E4/sampling-curve/out/`. The first 100 fossils of world A hold 47 kinds, the first 200 hold 74 and the first 1,000 hold 137. World A had 150 kinds all the time, and only the sample grew. The mean count is the sum of $1 - (1 - p_i)^n$ over all kinds. It gives 46.3, 70.2 and 133.0. Now compare two collections, 100 fossils from A and 1,000 from B. The raw counts are 47 and 60 kinds, so the poorer world seems richer. Take 100 fossils from each, and the counts are 47 and 43, in the right order. In 2,000 repeats the raw counts were right 0 times and equal samples 1,977 times.

*What it leaves out.* Real fossils come in groups, and one bed gives many fossils of the same few kinds. A soft body that leaves no fossil is missing from the 150 kinds. The program knows the true number of kinds. For the real past nobody does.

*What to change.* In the folder `sims`, run `go run ./E4/sampling-curve -fossils-a 10 -fossils-b 100`. Equal samples of 10 fossils are too small: they are right in only 1,070 of 2,000 repeats. Then run it with `-uneven-a 2 -uneven-b 0`. Now a few kinds take most of the fossils of world A, and all kinds of world B are equally common. Before you look, say if equal samples can still find the richer world.
:::

::: check chk:e4-16-two-beaches
One collection has 300 finds of 40 kinds, another 3,000 finds of 60 kinds. Can you say which place is richer? What would you do next?
:::

With this tool we go back to the cabinet and count the twelve drawers for a second time.
