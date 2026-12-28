---
title: Barriers one after another
---

Back to the two monkeyflowers, and to the two hybrids among 2,336 plants. What stops the others? The team did not look for *the* barrier. They followed the life of a possible hybrid from the start and asked at each step how many are lost [@ramsey2003].

## Before the seed

**Place.** *Mimulus cardinalis* lives mainly from sea level to 2,000 metres, and *M. lewisii* from 1,600 to 3,000 metres. Most plants of one kind have no plant of the other kind within the reach of a bee. The team compared the places of old museum plants and calculated how often the two could meet. The difference in place stops 58.7 percent of the mixing that would happen if they lived all together.

**Visitors.** Where they do meet, at middle heights, the team watched the flowers for 86 hours. They saw 259 visits to *M. lewisii*, and every one was by a bee. They saw 141 visits to *M. cardinalis*, and 138 were by a hummingbird. To carry pollen across, one animal must go from one kind to the other. The team saw 42 trips that took in more than one flower. In one of the 42, the animal changed the kind. From this they put the barrier at 97.6 percent.

**Pollen.** Suppose pollen of both kinds lands on one flower. The pollen of the flower's own kind does better in the race to the egg cells. On *M. lewisii* this stops 70.8 percent of the crosses that are left, and on *M. cardinalis* 95.8 percent.

These three act before a hybrid exists. The first cell of a new body, made when sperm and egg join, is the *zygote*. So barriers of this kind get their name from it.

::: definition def:e1-12-prezygotic (Prezygotic barrier) {lean="none: a term of biology, not a statement of mathematics"}
A **prezygotic barrier** acts before fertilisation. It keeps two kinds from meeting, from mating, or from joining their sex cells. Examples are different places, seasons, visitors and calls, and pollen that loses the race.
:::

## After the seed

What if a hybrid seed is made all the same? The team raised hybrids in a greenhouse next to plants of both parents. The hybrids lived as well as their parents, and they flowered as often. But their pollen was poor. Only about one third as much of it was alive, compared with the pollen of the parents. They also set less seed. The hybrids stand in the world as healthy plants with few grandchildren.

::: definition def:e1-12-postzygotic (Postzygotic barrier) {lean="none: a term of biology, not a statement of mathematics"}
A **postzygotic barrier** acts after fertilisation. The hybrid dies early, grows badly, is sterile or has weak young. The mule, the young of a horse and a donkey, is strong and in almost all cases sterile.
:::

## How much is left

Now put the fences in a row. This is the step where intuition fails, so do it with a count. Imagine 10,000 chances for a hybrid seed on *M. lewisii*, in a world without barriers.

- The difference in place stops 58.7 percent. 4,130 chances are left.
- The visitors stop 97.6 percent of these. 99 are left.
- The race of the pollen stops 70.8 percent of the 99. About 29 are left.

A later barrier can work only on what the earlier ones let through. So the shares that get *through* are multiplied, not added.

::: proposition prop:e1-12-shares-multiply (What gets through several barriers) {lean="none: one line of arithmetic with shares, written out in the proof"}
Let each barrier stop a fixed share of the chances that reach it: $b_1$ for the first, $b_2$ for the second and $b_3$ for the third. The share that is left after all three is
$$ L = (1 - b_1)(1 - b_2)(1 - b_3). $$ {#eq:e1-12-what-is-left}
:::

::: proof
Start with all chances, a share of 1. The first barrier stops the share $b_1$, so $1 - b_1$ goes on. The second stops the share $b_2$ of what reaches it, so the part $1 - b_2$ of $1 - b_1$ goes on, which is the product of the two. The third does the same with that product.
:::

::: example ex:e1-12-monkeyflower-left (How much is left on *M. lewisii*?)
With $b_1 = 0.587$, $b_2 = 0.976$ and $b_3 = 0.708$,
$$ L = (1 - b_1)(1 - b_2)(1 - b_3) = 0.00289. $$
About 3 chances in 1,000 are left. On *M. cardinalis* the race of the pollen stops 95.8 percent, and only 4 in 10,000 are left.
:::

@fig:e1-12-barriers draws the same steps. Note the scale: each line down is a factor of ten.

::: figure fig:e1-12-barriers {fig=e1-12-barriers width=1 alt="A graph with steps. The upright axis shows the share of the mixing that is left, from 1 down to 0.0001, with one line for each factor of ten. From left to right: no barrier, 1; different height, 0.41; different visitors, 0.0099; race of the pollen, 0.0029 for seeds on Mimulus lewisii, filled points, and 0.00042 for seeds on Mimulus cardinalis, hollow points. The largest step down is at the visitors."}
What is left of the mixing after each barrier before the seed, for the two monkeyflowers. Each line on the upright axis is a tenth of the one above it. The two kinds differ at the last step, because the race of the pollen is harder to win on *M. cardinalis*. Values from [@ramsey2003].
:::

The team went on with the barriers after the seed and found a total of 99.7 percent for *M. lewisii* and 99.99 percent for *M. cardinalis*. The barriers *before* the seed give more than 99 percent of that total. The weak pollen of the hybrids matters little, although it is a strong barrier when you look at it by itself. Few chances are left for it to stop.

::: evidence ev:e1-12-monkeyflowers (What keeps the monkeyflowers apart?)
*Question.* Which barriers keep *M. lewisii* and *M. cardinalis* apart, and how strong is each?

*Method.* The team mapped old museum plants, watched the visitors for 86 hours at a place where both grow, put mixed pollen on flowers, and raised hybrids and parents side by side [@ramsey2003].

*Control.* Each cross between the kinds was compared with a cross within the kind, made in the same greenhouse. Without this, poor seed could be the fault of the greenhouse. The counts of hybrids in the field were a second check, because the numbers from the parts did not use them.

*Result.* Place, visitors and pollen stop almost everything. The parts predict that far fewer than one seed in a hundred is a hybrid. The field gave two hybrids among 2,336 plants, about 0.09 percent.

*Rules out.* It rules out that the two are kept apart by hybrids that cannot live, since the hybrids live well. It also rules out that one barrier does the whole work.

*Open.* The barriers were measured today. They do not tell which of them came first, when the two kinds began to part.
:::

## Look for a barrier near you

You can look for a barrier by visitors in any garden, on a warm day without wind.

::: field field:e1-12-shared-visitors (Do two flowers share their visitors?) {hazard=1 minutes=60 season=spring replicates=10 people=none}
*Question.* When two kinds of flower grow close together, do the same animals visit both?

*Do.* Find two kinds of flower in bloom, not more than about two metres apart. Choose one that is wide and open and one that has a tube, if you can. Watch ten periods of five minutes from a stool, and rest between them. For each visitor, note which kind it lands on first and which kind it goes to next. Do not catch or pick anything. When you leave, take your stool, your notes and all litter with you, and leave the place as you found it.

*Count.* Make a table with two rows, first flower, and two columns, next flower. If the animals do not care, a change of kind is as common as you expect from the numbers of open flowers. Compare what you see with that.

*Control.* Before you start, count the open flowers of each kind. A kind with ten times the flowers gets more visits without any choice by the animals.

::: safety
Bees and wasps can sting. Sit still, keep about one metre away, and do not wave your arms or touch the flowers. Do not do this activity if you are allergic to stings. Do not taste any plant. Stay away from roads and deep water, tell someone where you are, and take water and a hat with you.
:::
:::

::: check chk:e1-12-order-of-barriers
In the monkeyflowers, the pollen of hybrids has only about a third of the living grains, a strong barrier. Why does it add almost nothing to the total?
:::

::: check chk:e1-12-sort-barriers
Sort these into prezygotic and postzygotic. (a) Two crickets sing different songs. (b) Hybrid tadpoles die before they grow legs. (c) One plant flowers in April and the other in August. (d) Hybrid birds live long and lay eggs that never hatch.
:::

::: check chk:e1-12-two-half-barriers
Two barriers each stop half of the chances that reach them. How much of the mixing is stopped in total?
:::
