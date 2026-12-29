---
title: Mixing gets slower and slower
---

First without young. Set 16 snails down in the middle of a lawn. Each goes a bit here and a bit there, and after an hour they are spread around the place where they started.

Volume C1 has this as [[diffusion>]]: spreading by the [[random-walk>]] of each particle. Here we need it as a rule for *densities* on a map, so we begin with a row of boxes.

## Sixteen snails in a row of boxes

Draw a row of boxes, each one step wide. The middle one holds 16 snails. The rule of one step of time: from each box a quarter goes to the left, a quarter goes to the right, and a half stays.

After one step the middle box has 8, and its two neighbours have 4 each. Do the second step by hand. A box keeps half of its own snails and gets a quarter from each neighbour:

$$ \tfrac12 \times 4 + \tfrac14 \times 8 + \tfrac14 \times 0 = 4. $$

| Step | | | | | | | |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 16 | 0 | 0 | 0 |
| 1 | 0 | 0 | 4 | 8 | 4 | 0 | 0 |
| 2 | 0 | 1 | 4 | 6 | 4 | 1 | 0 |
| 3 | 0.25 | 1.5 | 3.75 | 5 | 3.75 | 1.5 | 0.25 |

Add up each row: there are always 16. The quarters of a snail in the last row are the mean of many lawns, and the rule speaks of such means. @fig:f5-13-boxes goes on to step 8.

::: figure fig:f5-13-boxes {fig=f5-13-boxes width=1 alt="Three panels with bars over a row of boxes. Panel a, start: one bar of 16. Panel b, after 2 steps: bars 1, 4, 6, 4, 1. Panel c, after 8 steps: a low wide hill with 3.1 in the middle. Under each panel a double arrow shows the width of the cloud: 0, 1 box and 2 boxes to each side."}
Sixteen snails, mixed by a quarter to each side in every step. Four times the time gives twice the width. The double arrows show the root of the mean square distance.
:::

How wide is the cloud? Left and right count alike, so we square the distances before we take the mean. After two steps

$$ \frac{1 \times 2^2 + 4 \times 1^2 + 6 \times 0 + 4 \times 1^2 + 1 \times 2^2}{16} = 1, $$

and the root of 1 is 1 box. This is the [[mean-square-displacement>]] of Volume C1. It grows by one half in each step. So after 8 steps it is 4, and the width is 2 boxes. For a width of 4 boxes you must wait for step 32.

So a cloud that only mixes gets wider more and more slowly. The line of the muskrats does not bend like that.

## What a box sees

Why does a box gain or lose? Write $N$ for its own number, and let $m$ be the share that goes to each side, here a quarter. In one step the box gets $m$ times the number on the left and $m$ times the number on the right, and it gives away $2mN$. Together:

$$ \text{change of } N = m \, (N_{\text{left}} - 2N + N_{\text{right}}). $$

A box on top of a hill loses, a box in a hollow gains. And a box on an even slope, with neighbours at 3 and 7 and itself at 5, does not change at all, although snails pass through it all the time.

::: definition def:f5-13-bend (Bend of a density) {lean="none: a name for one bracket of the rule above it, not a statement"}
The *bend* of a density at a place tells how much the two neighbours together have more than twice the place itself. It is above zero in a hollow, below zero on a hill, and zero on a straight slope.
:::

::: example ex:f5-13-calculus-box (A little calculus: curly letters and second derivatives)
Now $N$ depends on the place $x$ and on the time $t$. If we stand at one place and watch the clock, the rate of change is $\partial N/\partial t$. If we stop the clock and walk along the line, the slope is $\partial N/\partial x$. The curly letter says that the other variable is held still.

The *second* derivative $\partial^2 N/\partial x^2$ is the slope of the slope. For small boxes it is the bend, divided by the square of the width of a box. Test it on the hollow $x^2$. Its slope is $2x$, and so its second derivative is 2 at each place. With boxes of width 1 around the place 3 the bend is $2^2 - 2 \times 3^2 + 4^2 = 2$. The same number.
:::

Take boxes of width $\Delta x$ and steps of length $\Delta t$. Divide the rule by $\Delta t$ on both sides, and write the bend as the second derivative times $(\Delta x)^2$:

$$ \frac{\partial N}{\partial t} = \frac{m (\Delta x)^2}{\Delta t} \, \frac{\partial^2 N}{\partial x^2}. $$

The fraction in front holds all that counts about the walk. It is the [[diffusion-coefficient>]]:

$$ D = \frac{m (\Delta x)^2}{\Delta t}. $$ {#eq:f5-13-d-from-boxes}

::: model mod:f5-13-diffusion (Diffusion along a line) {lean="none: a model of movement; what follows from it is checked with numbers"}
Animals or molecules wander by chance, each for itself, everywhere in the same way, and none is born or dies. Then the density follows
$$ \frac{\partial N}{\partial t} = D \, \frac{\partial^2 N}{\partial x^2}. $$
In words: *the density at a place rises where the profile is hollow, and falls where it is a hill.*
:::

Check the units. $D$ must be a length squared divided by a time, for example square kilometres per year. And check the size. In the row of boxes $D = \frac14$. Volume C1 says that the mean square distance along a line is $2Dt$, so $\frac12$ in each step, as you found by hand.

::: example ex:f5-13-muskrats-that-only-wander (Muskrats that wander and have no young)
Later in the chapter we need a value of $D$ for muskrats, and $D = \qty{27.5}{km^2/yr}$ will be a fair one. How wide is the cloud after 22 years?
$$ \sqrt{2 \times \qty{27.5}{km^2/yr} \times \qty{22}{yr}} = \qty{34.8}{km}. $$
The real edge of 1927 lay at 252 kilometres. Wandering by itself is far too slow, and it gets slower.
:::

Growth without wandering is as bad: one pond is full of muskrats, and the next one is empty for ever.

::: check chk:f5-13-hill-hollow-slope
Three boxes in a row hold (a) 2, 6, 2, (b) 2, 4, 6, (c) 5, 1, 5. A quarter of each box goes to each side. By how much does the middle box change in one step?
:::

::: check chk:f5-13-nine-times
A cloud of midges that wanders by chance is 2 metres wide after 10 seconds. When is it 6 metres wide?
:::
