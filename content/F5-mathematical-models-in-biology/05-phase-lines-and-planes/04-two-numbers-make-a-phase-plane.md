---
title: Two numbers make a phase plane
---

Lift a small flowering bulb out of its pot. Above are the leaves, which make sugar in the light. Below are the roots, which bring water. Neither can grow without the other. So one number is not enough to say how the plant stands. You need two: the mass of the leaves and the mass of the roots.

This bulb and its numbers are made up. Let $x$ be the leaf mass and $y$ the root mass, both in grams, and $t$ the time in weeks. Tell the story as a list of gains and losses.

- The store in the bulb gives the leaves 4 grams a week and the roots 1 gram a week.
- Each gram of roots brings water for 0.5 grams of new leaf a week.
- Each gram of leaves brings sugar for 0.5 grams of new root a week.
- Old parts die. Each week the plant loses mass at the rate of 1 gram for each gram that is there.

In boxes and arrows there are two rounded boxes. Each has an arrow in and an arrow out. Two dashed arrows with a plus sign cross between them, because each box helps the other. In symbols:
$$ \frac{dx}{dt} = 4 + 0.5\,y - x, \qquad \frac{dy}{dt} = 1 + 0.5\,x - y. $$ {#eq:f5-05-bulb}

Each equation needs both numbers. So a phase line for the leaves is no use: at $x = 5$ they may grow or shrink, and it depends on the roots.

## A state is a point

Draw one axis to the right for the leaves and one upwards for the roots. Then a plant with 2 grams of leaves and 1 gram of roots is one point. As the plant grows, its point moves and draws a path.

::: definition def:f5-05-phase-plane (Phase plane) {lean="none: a name for a drawing"}
A **phase plane** is a drawing with one state variable on each axis, so that each point is one state of the system. An arrow at a point shows in which direction and how fast the state moves from there.
:::

Read it as a map. The point is where the system is, and the path is where it goes. A path on a map says nothing about the hour. If the time matters, put a dot on the path for each week.

## A change is an arrow

Where does the plant with 2 and 1 grams go next? Ask both equations. The first gives $\frac{dx}{dt} = 4 + 0.5 \times 1 - 2 = 2.5$, and the second $\frac{dy}{dt} = 1 + 0.5 \times 2 - 1 = 1$. The leaves gain 2.5 grams a week and the roots 1 gram a week. So draw an arrow from the point: 2.5 parts to the right and 1 part up. An arrow has two parts, and each equation gives one part. @fig:f5-05-plane-arrows shows this arrow and many more. Try five points.

| State $(x, y)$ | $dx/dt$ | $dy/dt$ | The arrow points |
| --- | --- | --- | --- |
| $(2, 1)$ | $+2.5$ | $+1$ | right and up |
| $(2, 7)$ | $+5.5$ | $-5$ | right and down |
| $(9, 1)$ | $-4.5$ | $+4.5$ | left and up |
| $(9, 7)$ | $-1.5$ | $-1.5$ | left and down |
| $(6, 4)$ | $0$ | $0$ | nowhere: a fixed point |

::: figure fig:f5-05-plane-arrows {fig=f5-05-plane-arrows width=1 alt="Two panels with leaf mass from 0 to 10 grams to the right and root mass from 0 to 8 grams upwards. Panel a: a point at 2 and 1 with a level part of 2.5 to the right, an upright part of 1, and the arrow that joins them. Panel b: a grid of short arrows that all lean towards a filled circle at 6 and 4. A path with a dot for each week runs from 2 and 1 to the circle."}
The made-up bulb. (a) One state and its arrow, made of two parts. (b) Many arrows, all drawn with one length, so that they show the direction and not the speed. The dots on the path are one week apart.
:::

All arrows lead towards the point $(6, 4)$. The path from $(2, 1)$ follows them. The dots lie far apart at first and close together at the end: the plant grows fast and then settles.

::: example ex:f5-05-follow-the-arrows (Two steps with a ruler)
Follow the arrows by hand with steps of half a week. This is the method of short steps from Chapter 3, Rates of change, used twice at once.

*Step 1.* At $(2, 1)$ the rates are 2.5 and 1. Half a week adds half of each: $2 + 0.5 \times 2.5 = 3.25$ and $1 + 0.5 \times 1 = 1.5$.

*Step 2.* At $(3.25, 1.5)$ the rates are $4 + 0.75 - 3.25 = 1.5$ and $1 + 1.625 - 1.5 = 1.125$. The new state is $(4.0, 2.06)$.

After one week the exact solution has $(3.77, 1.99)$. The ruler goes a little too far, because it holds each rate for half a week.
:::

## Paths do not cross

At each point there is one arrow, because each equation gives one number there. So two paths cannot cross. If they did, the state at the crossing would have two directions at once. Mathematics 3.0, Volume N4, has the theorem, for rates that change smoothly with the state.

This helps the pencil. Once you have drawn one path, every other path must stay on its own side of it. But it holds only when the two numbers are the whole state. If the season or a third number also counts, then paths in this picture can cross, because the picture shows only a shadow of the state.

::: check chk:f5-05-one-arrow
The bulb has 8 grams of leaves and 4 grams of roots. Compute both rates and say in words what the plant does next. Sketch the arrow.
:::

::: check chk:f5-05-crossing-paths
Someone plots two field populations of hare and grouse, year by year, and their paths cross. Which two explanations come to your mind?
:::
