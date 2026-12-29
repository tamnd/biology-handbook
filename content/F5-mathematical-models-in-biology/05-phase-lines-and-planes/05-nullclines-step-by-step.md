---
title: Nullclines, step by step
---

A page full of arrows is slow work, with two small sums for each point. There is a faster way. First ask only where the arrows turn.

Between a place where the leaves grow and a place where they shrink, there must be places where they do neither. Those places form a line. The same holds for the roots. These two lines cut the plane into a few fields, and in each field all arrows lean the same way.

::: definition def:f5-05-nullcline (Nullcline) {lean="none: a name for a set of points"}
A **nullcline** of a state variable is the set of all points of the phase plane at which the rate of change of this variable is zero.
:::

A nullcline is not a path. As a rule, the state crosses it and goes on.

## The recipe

Take the bulb of @eq:f5-05-bulb, a pencil and four small drawings. @fig:f5-05-nullcline-strip shows them.

::: mechanism mech:f5-05-nullclines (How to draw nullclines and arrows)
1. *Where do the leaves stand still?* Set the first rate to zero and solve for $y$: from $4 + 0.5 y - x = 0$ follows $0.5 y = x - 4$, so $y = 2x - 8$. Draw this line. On it nothing moves to the right or left, so the arrows on it stand upright. Up or down? Ask the second equation at one point: at $(5, 2)$ it gives $1 + 2.5 - 2 = 1.5$, so up. Beyond $x = 6$ they point down.
2. *Where do the roots stand still?* Set the second rate to zero: $1 + 0.5 x - y = 0$, so $y = 1 + 0.5 x$. Draw this line. On it nothing moves up or down, so the arrows on it lie level. At $(2, 2)$ the first equation gives $4 + 1 - 2 = 3$, so right. Beyond $x = 6$ they point left.
3. *Fill the fields.* The lines cut the plane into four fields. Test one point in each, as in the table of the last section, and draw one slanted arrow. The lines cross where both rates are zero. That is a fixed point.
4. *Let a state go.* Start anywhere and follow the arrows. Cross the first line upright and the second line level. The path from $(9, 1)$ goes left and up until it nears the crossing.

::: figure fig:f5-05-nullcline-strip {fig=f5-05-nullcline-strip width=1 alt="Four copies of one plane with leaves to the right and roots upwards. Panel a: a steep line from 4 on the lower edge, with upright arrows that point up to the left of the crossing and down to the right of it. Panel b: a flat rising line from 1 on the left edge, with level arrows that point right before the crossing and left after it. Panel c: both lines, a filled circle where they cross at 6 and 4, and one slanted arrow in each of the four fields. Panel d: the same lines with three paths that end at the circle."}
Four drawings for one phase plane. Solid line: the leaves stand still. Dashed line: the roots stand still. In (d) three starts lead to the filled circle.
:::
:::

Check the crossing with algebra. Both lines give $y$, so set them equal: $2x - 8 = 1 + 0.5x$. Then $1.5 x = 9$, so $x = 6$ and $y = 2 \times 6 - 8 = 4$.

Two mistakes are common. Someone puts level arrows on the line where the leaves stand still. But no change of $x$ means no step to the side, so the arrow is upright. And someone looks for fixed points where a line meets an axis. A fixed point needs both rates at zero, so one line of each kind must meet there.

## A flower and its only bee

Now use the recipe where the answer is not plain from the start. On a made-up island a plant has one kind of bee, and the bee visits this one plant. Let $x$ be the number of plants and $y$ the number of bees, both in hundreds, and $t$ the time in years.

*In words.* A visit brings seed, so new plants come in proportion to the bees. Young bees need flowers. With few flowers a meal is hard to find, so few young come. With more they come fast, and then nests get scarce and the number levels off. Plants and bees die at the rate 1 per year. In symbols:
$$ \frac{dx}{dt} = y - x, \qquad \frac{dy}{dt} = \frac{10\,x^2}{16 + x^2} - y. $$ {#eq:f5-05-flower}

*First line.* The plants stand still where $y = x$.

*Second line.* The bees stand still where $y = \frac{10 x^2}{16 + x^2}$. For $x$ = 0, 1, 2, 4, 8 and 10 this gives 0, 0.6, 2, 5, 8 and 8.6.

*Crossings.* Put $y = x$ into the second line and multiply by $16 + x^2$: $x(16 + x^2) = 10 x^2$. One answer is $x = 0$. For the others divide by $x$: $x^2 - 10x + 16 = 0$, which is $(x - 2)(x - 8) = 0$. So there are three fixed points: $(0, 0)$, $(2, 2)$ and $(8, 8)$.

@fig:f5-05-flower-and-bee has both lines and some paths.

::: figure fig:f5-05-flower-and-bee {fig=f5-05-flower-and-bee width=0.8 alt="A phase plane with plants from 0 to 10 hundred to the right and bees from 0 to 10 hundred upwards. A solid straight line and a dashed bent line cross at filled circles at 0 and 0 and at 8 and 8, and at an open circle at 2 and 2. A dotted line runs through the open circle from the upper left to the lower right. Paths that start below it end at zero, and paths that start above it end at 8 and 8."}
A made-up flower and its only bee. Solid line: the plants stand still. Dashed line: the bees stand still. The dotted line is the critical line. Starts below it end at zero, and starts above it end at 800 plants and 800 bees.
:::

Follow the paths. The point at zero pulls, and so does the point at 800 plants and 800 bees. Through the middle point runs a critical line, which divides the starts that go to zero from those that go to the full island. Its technical name is **separatrix**, the line that separates.

So for two numbers the critical size of the seabirds becomes a line. And that answers the second question of the opening. With 100 plants and 300 bees both die out in the model. With 100 plants and 400 bees both live. Few plants can be made good by many bees. "How many plants do we need?" has no answer until somebody counts the bees.

::: check chk:f5-05-upright-or-level
On the solid line of the bulb, at the point $(7, 6)$, compute both rates. Is the arrow upright or level, and which way does it point?
:::

::: check chk:f5-05-island-start
The island starts with 300 plants and 100 bees. Compute both rates at once. In which direction does the state go first? Use the figure to say where it ends.
:::
