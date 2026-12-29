---
title: Two equations for hunter and prey
---

A lynx on the hunt leaves a track in the snow with a row of long leaps at its end. Some rows end at a tuft of white fur, and others end at nothing. We now let such hunts, thousands of them, run together into four numbers.

Let $x$ be the number of prey and $y$ the number of hunters. We count hares per square kilometre and lynx per 100 square kilometres, so that both numbers are easy to say. From Chapter 3, Rates of change, we take the [[rate-equation]]: an equation that says how fast a number changes, given its value now. The story of the last section has four flows, so four terms.

$$ \frac{dx}{dt} = a x - b x y $$ {#eq:f5-09-prey}

$$ \frac{dy}{dt} = d x y - c y $$ {#eq:f5-09-hunter}

In words: the prey gain their births and lose those that are eaten. The hunters gain by eating and lose their dead.

::: model mod:f5-09-lotka-volterra (Lotka and Volterra's hunter and prey) {lean="none: a set of assumptions and a pair of equations, with no statement to prove"}
**Assumed:** two kinds, well mixed, with no age, no season, no hiding place and no third kind. Prey have food without limit. A hunter never gets full. A meal turns into young at once.

**Parameters:** all four are above zero. For the prey, $a$ is births less other deaths per head and year. The number $b$ says how fast one hunter clears the field of prey. For the hunters, $c$ is deaths per head and year. And $d$ is young per hunter and year for each unit of prey.

**Fails when:** any of this matters. We shall see that it does.
:::

The pair is known as the equations of [[lotka-volterra-predation>|Lotka and Volterra for predation]], and Volume L2 uses it in the field. One limit is quick to check. With no hunters, $y = 0$ and @eq:f5-09-prey says $dx/dt = ax$: the prey grow without end, as in [[exponential-growth>]], where each year multiplies by the same factor. With no prey, @eq:f5-09-hunter says $dy/dt = -cy$, and the hunters fade away.

## Follow them by hand

Take made-up numbers that make the arithmetic light: $a = 0.8$ and $c = 0.5$ per year, $b = 0.04$ and $d = 0.01$ in the units that belong to them. Start with 100 hares and 20 lynx, and go in steps of half a year. In each step work out the four flows and multiply each by one half.

| Year | Hares $x$ | Lynx $y$ | Hares born | Hares eaten | Lynx born | Lynx dead |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 100 | 20 | 40 | 40 | 10 | 5 |
| 0.5 | 100 | 25 | 40 | 50 | 12.5 | 6.2 |
| 1 | 90 | 31.2 | 36 | 56.2 | 14.1 | 7.8 |
| 1.5 | 69.8 | 37.5 | 27.9 | 52.3 | 13.1 | 9.4 |
| 2 | 45.3 | 41.2 | | | | |

Do the third line yourself: 90 hares plus 36 born less 56.2 eaten leaves 69.8. The lynx still grow while the hares already fall. Then food runs short. Go on, and the lynx fall too, the hares come back, and it begins again.

Nothing outside drives this. No winter, no sickness and no plan is in the equations.

## Four quarters of a turn

When does each number stand still? Write the first equation as $x(a - by)$. With prey present it is zero when $y = a/b$. Write the second as $y(dx - c)$: it is zero when $x = c/d$. These two lines are the [[nullcline|nullclines]] of Chapter 5, Phase lines and planes: the lines on which one of the numbers does not change. Where they cross, both rest:

$$ x^* = \frac{c}{d}, \qquad y^* = \frac{a}{b}. $$ {#eq:f5-09-rest}

The resting number of prey has only the hunters' rates in it, and the resting number of hunters has only those of the prey.

::: example ex:f5-09-rest-point (Where hares and lynx would rest)
With $c$ at 0.5 and $d$ at 0.01 the hares rest at $x^* = 0.5/0.01 = 50$ per square kilometre. With $a$ at 0.8 and $b$ at 0.04 the lynx rest at $y^* = 0.8/0.04 = 20$ per 100 square kilometres.

Check it with the flows. Hares born: $0.8 \times 50 = 40$ a year. Hares eaten: $0.04 \times 50 \times 20 = 40$ a year. Lynx dead: $0.5 \times 20 = 10$. Lynx born: $0.01 \times 50 \times 20 = 10$.
:::

The two lines cut the [[phase-plane]], the plane with one number on each axis, into four quarters. In each quarter the signs of the two rates are fixed. @fig:f5-09-four-quarters goes through them.

::: mechanism mech:f5-09-four-quarters (Once round the loop)
1. **Many hares, few lynx.** Food is plenty and lynx are born faster than they die. Hares are still more than are eaten. Both rise.
2. **Many hares, many lynx.** More hares are eaten than are born. Hares fall, while the lynx still rise.
3. **Few hares, many lynx.** There is too little to eat. Both fall.
4. **Few hares, few lynx.** The hares have peace and rise. The lynx still fall, until there is food again.

::: figure fig:f5-09-four-quarters {fig=f5-09-four-quarters width=1 alt="Four panels, each with a small phase plane, one quarter shaded and an arrow in it, and below it a hare and a lynx, each with an arrow up or down. Panel 1, lower right: both up. Panel 2, upper right: hares down, lynx up. Panel 3, upper left: both down. Panel 4, lower left: hares up, lynx down."}
Hares go to the right and lynx go up. The arrow in the shaded quarter shows the way of time.
:::
:::

So the turn has one direction: anticlockwise, when prey lie on the level axis. The prey have their best time first, and the hunters follow. @fig:f5-09-loop-and-waves shows the same run in two ways.

::: figure fig:f5-09-loop-and-waves {fig=f5-09-loop-and-waves width=1 alt="Panel a: over 25 years, a solid curve for hares swings between 20 and 100 and a dashed curve for lynx between 10 and 35, with peaks about two years later. Panel b: the same run in the plane of hares and lynx is one closed loop, anticlockwise round a point at 50 hares and 20 lynx."}
One run from 100 hares and 20 lynx. (a) Against time: the lynx peak comes 1.9 years after the hare peak. (b) In the phase plane the run is a loop, and one turn takes 10.4 years. Made-up numbers.
:::

::: check chk:f5-09-which-quarter
There are 30 hares and 35 lynx, with the numbers of the example. Which quarter is this? Work out both rates of change and check their signs.
:::

::: check chk:f5-09-better-hares
Better food raises $a$ from 0.8 to 1.0 per year. Which of the two resting numbers changes, and to what?
:::
