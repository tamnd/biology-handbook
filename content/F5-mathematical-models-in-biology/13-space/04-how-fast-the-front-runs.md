---
title: How fast the front runs
---

The front comes towards you. To find its speed, do not look at the full land behind it. Look at the thin edge, where the first few animals live.

There $N$ is small compared with $K$. So the bracket $1 - N/K$ is nearly 1, crowding plays no part, and the equation becomes easier:

$$ \frac{\partial N}{\partial t} = D \, \frac{\partial^2 N}{\partial x^2} + rN. $$ {#eq:f5-13-edge}

::: definition def:f5-13-travelling-wave (Travelling wave) {lean="none: a name in words for a kind of movement; no formal statement is made"}
A **travelling wave** is a pattern that moves along at a steady speed and keeps its shape.
:::

The wave of people that runs round a stadium is one, and the front of the muskrats may be another. In the stadium each person stands up and sits down again, and only the wave moves on.

## A guess with one free number

How does the edge fall off? Try an exponential. Let the density fall by the same factor in each kilometre, and let the whole thing move to the right at the speed $v$:

$$ N = N_0 \, \mathrm{e}^{-a(x - vt)}. $$

The number $a$ says how steep the edge is. With $a = 0.2$ per kilometre the density falls to $\mathrm{e}^{-1}$, about a third, over 5 kilometres. The speed $v$ is what we want.

::: derivation der:f5-13-speed (The speed of an edge with the steepness a) {lean="none: a short piece of algebra on a trial solution; each step is checked on the page"}
Put the guess into @eq:f5-13-edge.

*The left side.* The time $t$ stands in the exponent as $+avt$. So the derivative with respect to $t$ brings down the factor $av$:
$$ \frac{\partial N}{\partial t} = a v \, N. $$

*The slope and the slope of the slope.* The place $x$ stands there as $-ax$. Each derivative with respect to $x$ brings down a factor $-a$, and two of them give $(-a)(-a) = a^2$:
$$ \frac{\partial^2 N}{\partial x^2} = a^2 N. $$

*Together.* The equation becomes $avN = Da^2 N + rN$. Where there are animals $N$ is not zero, so we may divide by it, and then by $a$:
$$ v = D a + \frac{r}{a}. $$ {#eq:f5-13-v-of-a}
:::

So there is no *one* speed. Each steepness has its own. The first part, $Da$, is the push of movement, large for a steep edge. The second, $r/a$, is the push of growth, large for a shallow one, which already has a few animals far ahead.

Fill the table for $r = 1.1$ per year and $D = 27.5$ square kilometres per year.

| Steepness $a$ in 1/km | 0.05 | 0.1 | 0.2 | 0.4 | 0.8 |
| --- | --- | --- | --- | --- | --- |
| Movement $Da$ in km/yr | 1.4 | 2.8 | 5.5 | 11.0 | 22.0 |
| Growth $r/a$ in km/yr | 22.0 | 11.0 | 5.5 | 2.8 | 1.4 |
| Speed $v$ in km/yr | 23.4 | 13.8 | 11.0 | 13.8 | 23.4 |

Draw the last row as a curve, and you see a valley. Its bottom lies at 11 kilometres a year, where the two pushes are equal.

## The bottom of the valley

Where are the two pushes equal? Set $Da = r/a$. Then $a^2 = r/D$, so $a = \sqrt{r/D}$. Put this into @eq:f5-13-v-of-a. Both parts give $\sqrt{rD}$, and together

$$ v = 2\sqrt{rD}. $$ {#eq:f5-13-front-speed}

Is it the lowest point in every case? Compare any other $a$ with it. The difference is a square:

$$ D a + \frac{r}{a} - 2\sqrt{rD} = \left( \sqrt{Da} - \sqrt{\frac{r}{a}} \right)^2. $$

Multiply the bracket out to check it: the middle part is $2\sqrt{Da} \sqrt{r/a} = 2\sqrt{rD}$. A square is never below zero, so no $a$ gives a lower speed.

Which of all these speeds does a front take? A start with a long thin tail of animals over the whole land would run faster, for each place has its first animals already. But the muskrats started in one place, with nobody at all far away. For such a start the answer is the bottom of the valley.

::: principle prin:f5-13-lowest-speed (The front takes the lowest speed) {scope="logistic growth, small steps by chance, the same land everywhere" evidence=ev:f5-13-ciliate-front lean="none: a theorem on partial differential equations that is outside the Lean library of the volume"}
Let the density follow @eq:f5-13-fisher, and let there be no animals beyond some place at the start. Then after a long time the front moves with the speed $2\sqrt{rD}$, which the growth rate and the diffusion coefficient fix together.
:::

Kolmogorov, Petrovsky and Piskunov proved this [@kolmogorov1937]. We borrow it, and check it with a computer below.

What does the formula say? The limit $K$ is not in it. The front does not care how full the land is behind it. That is why the extra muskrats of 1927 did not make the edge go faster: *they were in the wrong place*, far behind the front. The edge is pulled along by the few animals in front.

::: example ex:f5-13-speed-with-units (The front of the muskrats)
With $r = \qty{1.1}{1/yr}$ and $D = \qty{27.5}{km^2/yr}$ the speed is
$$ v = 2\sqrt{\qty{1.1}{1/yr} \times \qty{27.5}{km^2/yr}} = \qty{11}{km/yr}. $$
The units fit: the root of square kilometres per year squared is kilometres per year, a speed.

Now four times the growth, with the same wandering:
$$ v = 2\sqrt{\qty{4.4}{1/yr} \times \qty{27.5}{km^2/yr}} = \qty{22}{km/yr}. $$
Twice the speed, and not four times.
:::

The formula also has a width. The steepness at the bottom is $\sqrt{r/D}$, so the edge fades over a stretch of about $\sqrt{D/r}$. For the numbers of the example this is 5 kilometres. So thin a front looks like a line on the map, and only for this reason can anybody draw an outline.

## How long is "a long time"?

In the run of @fig:f5-13-front the place of half density moved 9.2 kilometres in year 6, 10.1 in year 10 and 10.7 in year 25. So the speed comes close to 11 slowly, and from below.

::: simulation sim:f5-13-front (A range that grows along a coast) {sim=front}
The program `front` lets animals wander along a coast and have young. The density follows diffusion with logistic growth. The numbers are made up: $r = 1$ for each year and $D = 25$ km² for each year. At the start the first 5 km of the coast are full, and there are no animals beyond them. The front is the place where the density is half of the limit, and the program writes its path to `sims/F5/front/out/`. The theory gives the speed $2\sqrt{rD}$, here 10 km each year. In year 10 the front moves at 9.04 km each year, and in year 50 at 9.85. It is then 464 km along the coast. So the speed comes close to that of the theory slowly, and from below.

*What it leaves out.* The coast is one straight line with the same land at each place. The animals take small steps, and a few that travel far could make the range grow much faster. Far ahead of the front the program counts tiny parts of an animal, and whole animals make a slower front.

*What to change.* In the folder `sims`, run `go run ./F5/front -d 100`. With four times the diffusion, the speed at the end is 19.71 km each year, twice as high. Then run it with `-r 4 -years 12.5`. Before you look, say what four times the growth does to the speed.
:::

::: check chk:f5-13-limits-of-speed
What does $2\sqrt{rD}$ give when nobody moves, and when nobody has young? Does it fit what you know about these two cases?
:::

::: check chk:f5-13-gene-speed
A new allele has the advantage $s = 0.01$ in each generation, and $D = 1250$ square kilometres per generation. These are made-up numbers. How fast does it travel, and how many generations does it need for 1,000 kilometres?
:::
