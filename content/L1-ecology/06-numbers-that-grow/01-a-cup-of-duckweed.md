---
title: A cup of duckweed
---

Put a cup of water on a bright windowsill and let ten small green leaves float on it. Each leaf is a few millimetres long, with a thin root that hangs in the water. This is duckweed, one of the smallest flowering plants. The small leaf is the whole plant. It has no stem and no leaf of the usual kind, so botanists call it a *frond*. The common species in our example is *Lemna minor*.

Come back at the same hour each morning and count the fronds. Here is a week of such counts. This is an example with made-up numbers, chosen to look like a good week.

| Day | Fronds in the morning | New by the next morning | New for each frond there |
| --- | --- | --- | --- |
| 0 | 10 | 3 | 0.30 |
| 1 | 13 | 4 | 0.31 |
| 2 | 17 | 5 | 0.29 |
| 3 | 22 | 6 | 0.27 |
| 4 | 28 | 9 | 0.32 |
| 5 | 37 | 11 | 0.30 |
| 6 | 48 | 14 | 0.29 |
| 7 | 62 | | |

Cover the last two columns with your hand and fill in three rows by yourself. The third column is a subtraction. The fourth divides the new fronds by the fronds of the morning: 3/10 on day 0, and 6/22 on day 3.

Now compare the two columns. The number of new fronds grows from 3 to 14, so it looks as if the plants work harder each day. They do not. For each frond in the cup, the gain is about 0.3 frond a day, on the first day as on the last. @fig:l1-06-cup-counts shows both views of the same week.

::: figure fig:l1-06-cup-counts {fig=l1-06-cup-counts width=1 alt="Two graphs side by side. Panel a: the number of fronds against the day, eight dots at 10, 13, 17, 22, 28, 37, 48 and 62, which rise more steeply each day. Panel b: the new fronds of a day against the fronds at its start, seven dots at 3, 4, 5, 6, 9, 11 and 14 new fronds, which lie close to a straight line through zero with the words 0.3 new for each frond."}
One week in one cup, an example with made-up numbers. (a) The count rises more steeply each day. (b) The gain of a day against the count at its start. The seven dots lie near a line through zero: twice as many fronds make twice as many new ones.
:::

## Where a new frond comes from

Why should the gain follow the number that is there? Look at one frond from above. At its narrow end it has two small pockets, one on each side, and new fronds grow out of them [@zhang2020]. @fig:l1-06-budding-strip follows one plant through four steps.

::: mechanism mech:l1-06-budding (How one frond becomes two plants)
1. A frond floats on the water. Two pockets lie at its narrow end, and there is tissue in each that can grow.
2. A small frond grows out of one pocket. It is a daughter, still joined to its parent by a short thin stalk.
3. A second daughter comes out of the other pocket while the first one gets larger.
4. The first daughter breaks off and floats away. By then it has a bud of its own.

::: figure fig:l1-06-budding-strip {fig=l1-06-budding-strip width=1 alt="Four panels from left to right, each a drawing of duckweed from above on pale blue water. Panel a: one large green frond with its narrow end down, and two short red lines at the sides of the narrow end that mark the pockets. Panel b: a small pale frond sticks out of the pocket on the left. Panel c: the left daughter is larger, and a second small one sticks out of the pocket on the right. Panel d: the left daughter floats apart and has a small bud of its own, and the second daughter is still joined to the parent."}
Budding in four steps, seen from above. This is a drawing. The fronds of the larger species in the study of @zhang2020 are 5 to 10 mm long, and those of most other duckweeds are smaller. The red lines in (a) mark the two pockets.
:::
:::

The last step carries the whole chapter. The daughter does what its parent does, and so do its own daughters. A frond needs no partner for this, and all fronds that come from one plant in this way are copies of it, apart from rare mutations.

So the gain belongs to the single frond, and the total follows from the number of fronds. That is why we take the fourth column of the table as our measure. It has a name.

::: definition def:l1-06-per-head-growth-rate (Growth rate per head) {lean="none: a definition of life science; the formal content is a quotient"}
The **growth rate per head** $r$ of a population is the number of individuals that it gains in a short time, divided by the number that is there and by that time. Its unit is one over time, such as "per day" or "per year". A negative $r$ means that the population shrinks.
:::

"Per head" is an old way to say "for each individual", and we use it for plants too. The letter $N$ stands for the number of individuals in the population. Chapter 1 called this number the [[abundance]] of a species in a place.

::: example ex:l1-06-rate-of-a-cup (Two cups on one sill)
One cup goes from 10 to 13 fronds in a day. A second cup goes from 40 to 48. Which grows faster?

The second cup gains 8 fronds and the first only 3. For each frond the answer turns round. In the first cup $r = \frac{3}{10 \times \qty{1}{d}} = \qty{0.30}{d^{-1}}$. In the second cup $r = \frac{8}{40 \times \qty{1}{d}} = \qty{0.20}{d^{-1}}$.

A frond in the first cup does better than a frond in the second. The gain of 8 fronds mostly tells you how many plants somebody put in.
:::

The definition speaks of "a short time" for a reason. A frond that is born at noon may start its own bud before the next morning. A day is short enough for a first look, and @sec:doubling-and-the-straight-line makes the step smaller.

How fast is duckweed in real measurements? One team grew 39 clones from 13 species of duckweed under the same conditions. The growth rates ran from 0.153 to 0.519 per day [@ziegler2015]. The slow clones needed 4.54 days to double, and the fastest needed 1.34 days. So our cup, at about 0.3 per day, sits in the middle. No pond gives such light, warmth and food for long.

What have we measured, and what have we assumed? The counts are the measurement. That each frond does the same as every other is an assumption, and it is false in detail: old fronds stop budding, and small ones have to grow first. The rate is a mean over many plants.

::: check chk:l1-06-more-new-same-rate
On day 4 the cup gains 9 fronds and on day 0 it gained 3. Did the plants grow better on day 4? Answer with the rate per head.
:::

::: check chk:l1-06-shrinking-cup
A cup stands in a cold room and goes from 50 fronds to 45 in one day. Give $r$ with its sign and its unit.
:::
