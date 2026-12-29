---
title: A critical size for yeast and moths
---

Baker's yeast cannot take in table sugar as it is. The cell makes a protein, invertase, that sits between its membrane and its wall and splits the sugar there into two smaller ones. The cell catches about 1 percent of these pieces. The other 99 percent drift away and feed the neighbours [@sanchezgore2013].

In a crowd each cell picks up the pieces of the others. But a cell with few neighbours pours its food into empty water. So a thin culture grows slowly and a thick one fast. If somebody throws away most of the culture each day, the thin one cannot make up for the loss.

Two things pull against each other here. More neighbours help, and too many neighbours crowd. The pond has only the second.

::: definition def:f5-05-allee-effect (Allee effect) {lean="none: a name for a pattern in living populations"}
An **Allee effect** is a rise of the growth per head when a small population gets larger. It is called strong when the smallest populations shrink.
:::

The name honours the zoologist W. C. Allee, who studied what animals gain from company [@allee1932]. The reasons differ from species to species: food that is split together, defence against hunters, or the plain need to find a mate.

## The equation with one more crossing

Take a made-up colony of seabirds that drive gulls away together. A handful of pairs cannot do it, and the gulls take more eggs than the pairs can replace. Let $N$ be the number of pairs and $t$ the time in years. The rate must be below zero for few pairs, above zero in the middle, and below zero in a crowd. That takes one more factor in the logistic equation:
$$ \frac{dN}{dt} = r\,N \left(\frac{N}{A} - 1\right)\left(1 - \frac{N}{K}\right). $$ {#eq:f5-05-allee}

The new factor changes its sign at $N = A$. Our numbers are $r = 0.2$ per year, $A = 50$ pairs and $K = 400$ pairs.

| Pairs $N$ | $N/50 - 1$ | $1 - N/400$ | Change, pairs per year |
| --- | --- | --- | --- |
| 25 | $-0.5$ | 0.9375 | $-2.3$ |
| 50 | 0 | 0.875 | 0 |
| 100 | 1 | 0.75 | $+15$ |
| 200 | 3 | 0.5 | $+60$ |
| 400 | 7 | 0 | 0 |
| 450 | 8 | $-0.125$ | $-90$ |

@fig:f5-05-critical-size draws the rate and what follows from it.

::: figure fig:f5-05-critical-size {fig=f5-05-critical-size width=1 alt="Two panels. Panel a: the rate curve for 0 to 450 pairs dips a little below zero between 0 and 50, rises to about 77 pairs per year near 276, and falls through zero at 400. Under it lies a phase line with a filled circle at 0, an open circle at 50 and a filled circle at 400. Panel b: pairs against years from 0 to 40. From 48 pairs the line sinks to zero, from 52 it climbs to 400, and from 450 it falls to 400."}
A colony with a critical size, with made-up numbers. (a) The rate and, under it, the phase line. (b) Three starts. The two starts of 48 and 52 pairs stay close for years and then part.
:::

Read the phase line. There are three fixed points. The arrows lead to 0 and to 400, and they lead away from 50. So 50 is a *critical size*: a colony that starts below it dies out, and one that starts above it fills the cliff. The point is unstable, so you will never find a colony that rests there.

Test it with the slope. Near a fixed point only one factor is close to zero, and the others hardly change. Near $N = A$ put $N = A + u$. Then $\frac{N}{A} - 1 = \frac{u}{A}$ exactly, and the rest is about $r A (1 - A/K)$. So $\frac{du}{dt}$ is about $r A (1 - A/K) \times \frac{u}{A} = r (1 - A/K)\,u$. The slope at $A$ is $r(1 - A/K)$, above zero when $A$ is smaller than $K$: unstable. In the same way the slope at 0 is $-r$ and at $K$ it is $-r(K/A - 1)$: both stable.

::: example ex:f5-05-two-pairs (Two pairs too few)
At $A = 50$ the slope is $0.2 \times (1 - 50/400) = 0.175$ per year. A colony of 48 pairs has the gap $-2$. After ten years the gap is about $-2 \times e^{0.175 \times 10} = -11.5$, so about 38 pairs are left. The full equation gives 40.1, by our own calculation. A warden who counts 48, 47, 47, 46 may think that the colony is steady. It is already lost, if nothing changes.
:::

## Does it happen?

::: evidence ev:f5-05-yeast-start (Can the start decide between life and death?)
*Question.* Is there a critical size in a real population, with the same food and the same warmth for all?

*Method.* Yeast that splits sugar grew in wells with 2 percent sucrose at 30 °C. Each day one part of the culture went into 667 parts of fresh medium. The cultures began at different densities [@sanchezgore2013].

*Control.* All wells had the same yeast, medium and dilution. Only the first number differed.

*Result.* The cultures collapsed or came quickly to one stable density, and the start decided which. The stable density was $5.96 \times 10^4$ cells in a microlitre, as a mean of three cultures.

*Rules out.* It rules out bad food, a wrong temperature or a weak strain as the reason of the collapse.

*Open.* This is one microbe in a plate, diluted by hand. The experiment does not say how common critical sizes are in the wild.
:::

In the wild nobody can start a hundred colonies. But a pest has done it. The spongy moth (*Lymantria dispar*) came from Europe to North America in 1869, and its small new colonies are watched with traps [@tobin2009]. A female must be found by a male. Where moths are few, many females stay without a mate.

| Moths in a trap at first | Share of colonies that failed, Washington State | Share that failed, Wisconsin |
| --- | --- | --- |
| 2 or fewer | 0.80 | 0.21 |
| 3 to 4 | 0.75 | 0.18 |
| 5 to 6 | 0.50 | 0.15 |
| 7 to 8 | 0.00 | 0.13 |
| 9 to 10 | 0.00 | 0.11 |
| more than 10 | 0.06 | 0.07 |

::: evidence ev:f5-05-moth-colonies (Do small colonies of a moth fail more often?)
*Question.* Does the chance to fail depend on the size of a new colony in the field?

*Method.* Traps with the scent of the female catch males. The table has the share of new colonies that failed to settle, for the years 1974 to 1996 in Washington State and 1996 to 2003 in Wisconsin [@tobin2009; @liebhold2003].

*Observation.* Nobody chose the sizes of the colonies, so this is a comparison and not an experiment.

*Result.* In both places the smallest colonies fail most often. Of 192 possible colonies found in Washington State, 162 died out with no treatment. The share there falls from 0.80 to near zero at about seven moths. In Wisconsin it falls slowly, from 0.21 to 0.07.

*Rules out.* It does not fit a rule in which each colony has the same chance.

*Open.* Small colonies die by bad luck too, even when a moth does not need company. The table cannot separate luck from the lack of mates. The study brings other evidence for the mates: females with few males round them were mated less often.
:::

In the plate there is a line between life and death. In the field there is a slope of chances. Chapter 12, Small numbers, takes up luck.

::: principle prin:f5-05-critical-size (Small groups can fail where large ones thrive) {scope="populations in which neighbours help each other to feed, breed or defend, as in yeast on table sugar and moths that must find a mate" evidence=ev:f5-05-yeast-start}
If the smallest groups shrink and larger ones grow, then there is a critical size between them. It is an unstable fixed point, and the start decides on which side a population goes.
:::

The scope matters. A review found good evidence for an Allee effect in 59 species of animals, but little evidence for a critical density in most populations [@kramer2009].

## The line can move

The critical size belongs to the yeast and to its world together. We put the measured growth rates of the paper into a small calculation and changed only the daily dilution [@sanchezgore2013].

| Part kept each day | Critical density | Stable density |
| --- | --- | --- |
| 1 in 667 | about 430 | about 78,000 |
| 1 in 1,333 | about 3,600 | about 66,000 |
| 1 in 1,739 | about 8,900 | about 54,000 |

The numbers are cells in a microlitre at the end of a day, from the model and not from a count. At 667 the model puts the stable density about 30 percent above the measured one.

As life gets harder, the two points move towards each other. If they meet, both are gone, and each start ends at zero. Near that place the slope at the stable point is close to zero too, so the return after a bad day is slow. In yeast that was driven step by step towards collapse, swings of the density became larger and lasted longer [@dai2012]. Chapter 7, Switches, goes on with points that meet and vanish.

::: check chk:f5-05-how-many-birds
Friends of the seabirds want to found a new colony on an empty cliff with $A = 50$. They can bring 30 pairs a year for two years, or 60 pairs at once. Compare the two plans. (Take the change for 30 pairs, $-2.2$ pairs per year.)
:::
