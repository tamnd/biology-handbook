---
title: Blowflies in a cage
---

In the 1950s Alexander Nicholson kept blowflies in cages in Australia. The species is *Lucilia cuprina*, whose grubs can grow in the skin of living sheep. Nicholson asked what sets the number of animals in a population. So the flies lived, laid eggs and died in their cage for a year, and the adults were counted every other day.

In the cage that we follow, the larvae had as much food as they could eat. The adults got 0.4 g of ground liver a day, however many they were [@nicholson1957; @pompblowflies]. A fly needs such food to make eggs. So the food for the eggs was the only thing that ran short.

## One year of counts

@fig:f5-08-blowfly-counts has the 180 counts in its upper part. Nothing in the care of the cage had a rhythm of five weeks. The number did.

::: figure fig:f5-08-blowfly-counts {fig=f5-08-blowfly-counts width=1 alt="Two graphs one above the other, with days from 0 to 360. Above, dots of counts rise to about nine peaks between about 4,000 and 9,000 flies and fall to a few hundred between them. Below, the line of the model has regular waves between 600 and 4,500 flies."}
Counted flies above, and the line of a model below, on two scales. The counts are Nicholson's; the line is computed from @eq:f5-08-blowfly.
:::

Read the start of the table. On day 0 there were 948 adults. Then came, every other day, 942, 911, 858, 801, 676, 504, 397, 248 and 146. For 18 days flies died and next to none came out. Then the count was 1,801 on day 20, 6,235 on day 22, and 8,921 on day 26. In eight days the cage filled sixtyfold.

The counted peaks lie on the days 26, 66, 96, 144, 188, 220, 254, 288 and 334. From the first to the last are 308 days with eight gaps, which makes 38.5 days for one turn. The single gaps run from 30 to 48 days, so this clock is a poor one.

## Where the delay sits

An egg laid today is an adult two weeks later: it must first be a larva and then a pupa. Few flies share the liver well and lay many eggs. A crowd gets little liver each and lays few. But the flies that come out today were laid by the flies of two weeks ago.

::: model mod:f5-08-blowfly (Flies with a youth) {lean="none: a set of assumptions about a population, written as an equation"}
*Assumptions.* One day of crowding acts on the eggs of that day only. New adults come out one delay $\tau$ after the egg. The more adults, the fewer new flies come from each, by the factor $e^{-N/N_\mathrm{m}}$. Adults die at the same rate $g$ at each age and in each crowd.

*The equation.*
$$ \frac{dN}{dt} = P\, N(t-\tau)\, e^{-N(t-\tau)/N_\mathrm{m}} - g\, N(t) $$ {#eq:f5-08-blowfly}

*Where it fails.* Real flies differ in age, and an old one may die sooner. Chance is left out, and so is any change of the flies in a year of life in a cage.
:::

William Gurney and co-workers put forward this equation for Nicholson's flies in 1980 [@gurney1980]. The first term is the flies that come out, the second the flies that die. Its numbers come from the counts themselves. A public set of fitted values has $P = \qty{3.28}{d^{-1}}$, $N_\mathrm{m} = 680$ flies, $g = \qty{0.161}{d^{-1}}$ and $\tau = \qty{14}{d}$ [@pompblowflies]. The delay was put in by hand, and the others were fitted, with chance as a part of the model. I leave chance out here.

Now make a table by hand. How many flies come out per day two weeks after a crowd of $N$, and how many die per day in it?

| Flies in the cage | 170 | 340 | 680 | 1,360 | 2,040 | 4,000 |
| --- | --- | --- | --- | --- | --- | --- |
| New adults per day, two weeks later | 435 | 677 | 821 | 604 | 333 | 37 |
| Deaths per day, now | 27 | 55 | 109 | 219 | 328 | 643 |

A crowd of 4,000 leaves fewer young than 170 flies do. The most young come from 680 flies, and that is what $N_\mathrm{m}$ means. Near 2,040 flies births and deaths agree.

::: example ex:f5-08-resting-flies (Where the cage would rest)
At rest the number is the same now and a delay ago, so $P e^{-N^*/N_\mathrm{m}} = g$, and $N^* = N_\mathrm{m} \ln(P/g)$. With $P/g = 3.28/0.161 = 20.4$ and $\ln 20.4 = 3.02$,
$$ N^* = 680 \times 3.02 = 2050 $$
flies, to three figures. The mean of the counts is 2,480. Close, and yet the cage was at rest on no day of the year.
:::

## Round once

Put the table into motion, and the cage goes round in four steps, as @fig:f5-08-blowfly-turn shows.

::: mechanism mech:f5-08-blowfly-turn (One turn of the cage)
1. **Few flies, many eggs.** A few hundred adults share the liver, and each lays well. Nothing is seen of it in the count, for the young are larvae.
2. **The crowd comes out.** Two weeks later the adults of those eggs appear, day after day, and the number shoots over the resting number.
3. **A crowd, few eggs.** Thousands of adults share the same liver, and each gets too little to lay. Yet more flies still come out, from eggs of the days before the crowd.
4. **Deaths, and nobody new.** The eggs of the crowd are missed two weeks later. Deaths go on at a rate of 0.161 a day, until so few are left that they lay well again.

::: figure fig:f5-08-blowfly-turn {fig=f5-08-blowfly-turn width=1 alt="Four drawings of a cage with the same lump of liver. Panel a: two flies, and nine pupae in the tray below. Panel b: ten flies and arrows from the tray into the cage. Panel c: ten flies and an empty tray. Panel d: three flies and an empty tray."}
One turn of the cage in four steps. The lump of liver is the same in each.
:::
:::

How long must the turn be? The model rests if $\tau$ is below 7.4 days. With 8 days it swings once in 24 days, and with 14 days once in 37.6 days. That is close to the 38.5 of the counts, and 2.7 delays long.

It is not four delays, because here a number that nobody refills falls by itself, at the rate $g$. The quarter turn of @prop:f5-08-quarter-turn holds for the plain rule of @eq:f5-08-small-gap only.

## Is it the delay?

::: evidence ev:f5-08-blowflies (Do the flies make their own rhythm?)
*Question.* Does the rhythm come from outside, or from the flies and their late answer?

*Method.* Nicholson gave the cage the same food each day for a year, and the adults were counted every other day [@nicholson1957; @pompblowflies].

*Control.* The food was the same all year and had no beat of five weeks. The cage was itself the control for others in which something was changed [@pompblowflies].

*Result.* Nine peaks, on average 38.5 days apart. Counts that lie 38 days apart go together (a correlation of 0.57), and counts that lie half as far apart go against each other ($-0.69$).

*Rules out.* A beat from outside with this period, as far as the care of the cage was known.

*Open.* It is one cage without a twin. The year says nothing certain about how often such a rhythm appears.
:::

The model does well in one respect: a delay that belongs to the fly gives a period that was found in the count. Its faults can be read from the figure too. The counted peaks reach 8,921 flies, and the computed ones 4,471. The low counts reach 60, and the computed ones stop at 579. Many real peaks are double, and the later part of the year looks different from the first.

And a period is one number. Another mechanism with a delay of the same length could give it too. That a crowded fly lays less is an assumption of the model, and this row of counts holds no eggs. A count of eggs would test the model harder than another count of flies.

What would show it wrong? Take a third of the adults out of the cage each day. Then the crowd never forms, and if the model is right the swing dies. If it goes on, the cause was somewhere else.

::: check chk:f5-08-nobody-new
At the start of a fall there are 5,000 flies, and for 14 days nobody new comes out. Deaths go on at the rate $g = \qty{0.161}{d^{-1}}$, so the share left after $t$ days is $e^{-gt}$. How many flies are left?
:::

::: check chk:f5-08-other-larvae
In another cage the adults get plenty and the *larvae* run short. Say in two sentences where the brake now sits, and whether it is still late.
:::
