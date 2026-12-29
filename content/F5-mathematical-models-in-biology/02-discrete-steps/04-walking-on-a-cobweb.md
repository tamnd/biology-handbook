---
title: Walking on a cobweb
---

A garden spider goes from thread to thread, and the web closes round a centre. You can walk on the graph of a rule in the same way, with a pencil and no calculator, and see where a population goes. @fig:f5-02-cobweb-attracts shows such a walk.

Take the curve of the meadow with $\lambda = 1.5$. The horizontal axis is the number this year, the vertical axis is the number next year. The diagonal holds the points where both numbers are equal.

::: definition def:f5-02-cobweb-diagram (Cobweb diagram) {lean="none: a way of drawing, with no statement to prove"}
A **cobweb diagram** is the graph of a rule $N_{t+1} = f(N_t)$ together with the diagonal. The steps of a population are drawn on it as a line, which goes up or down to the curve and then across to the diagonal.
:::

::: mechanism mech:f5-02-cobweb (How to walk on a cobweb)
1. Mark the first number on the horizontal axis, here 289. Go straight up to the curve. The height of the point is the number of the next year, 392.
2. Go straight across to the diagonal. Both numbers are equal there, so you stand above 392: next year has become this year.
3. Do the same again: up to the curve, across to the diagonal. This gives 511, then 636.
4. Go on until you see where the walk leads. Here the steps shrink and end where the curve crosses the diagonal.

::: figure fig:f5-02-cobweb-attracts {fig=f5-02-cobweb-attracts width=1 alt="Four copies of one graph with a diagonal and a curve that crosses it at 1,000 plants. Panel a: one vertical line at 289 rises to the curve at 392. Panel b: a horizontal line goes on to the diagonal. Panel c: a staircase with two more years, to 636. Panel d: the staircase ends with small steps at a filled circle at 1,000."}
A cobweb in four pictures, for $\lambda = 1.5$. Thin dashed line: next year equals this year. The walk begins at 289 plants. In (d) it ends at the filled circle, a fixed point that pulls.
:::
:::

## Where the walk stands still

The curve meets the diagonal at two places, at 0 and at 1,000. There next year has the number of this year.

::: definition def:f5-02-fixed-point (Fixed point) {lean="none: a definition that the proposition of the next section uses as a hypothesis"}
A **fixed point** of a rule $N_{t+1} = f(N_t)$ is a number $N^*$ that the rule sends to itself: $f(N^*) = N^*$.
:::

To find the fixed points of @eq:f5-02-crowding, put the same number on both sides:
$$ N^* = N^* + (\lambda - 1)\, N^* \left(1 - \frac{N^*}{K}\right). $$
Take $N^*$ away from both sides. What is left is the number of plants added, and it must be zero. A product is zero when one of its factors is zero, and for $\lambda$ above 1 the first factor is not. So either $N^* = 0$, the empty meadow, or $1 - N^*/K = 0$, which gives $N^* = K$, the full one. There are no others.

A fixed point is not a place where nothing happens. On the full meadow all 1,000 plants die each year and 1,000 others come up. Only the number rests. And a population need not get there: the walk from 289 went away from one fixed point and towards the other.

## A web that opens

Now change one number. Another kind of plant, on the same meadow with $K = 1000$, has $\lambda = 3.3$. The curve rises steeply, has a top and falls on the right. Now a year with many plants is followed by a year with few.

Start at 950, close to the fixed point. The first step goes to 1,059, past the fixed point. The second goes to 915, further off than the start. The web opens, as @fig:f5-02-cobweb-repels shows.

::: figure fig:f5-02-cobweb-repels {fig=f5-02-cobweb-repels width=1 alt="Four copies of one graph with a diagonal and a curve that falls and crosses it at 1,000 plants. Panel a: a line at 950 goes up to the curve at 1,059. Panels b and c: a spiral opens. Panel d: the walk goes round one rectangle with corners at 688 and 1,182, with an open circle in the middle."}
The same meadow with $\lambda = 3.3$. The walk starts at 950 plants, near the fixed point at 1,000. Each round takes it further away, until it runs on one closed box between 688 and 1,182 plants. The open circle is a fixed point that pushes. The axes begin at 600.
:::

The fixed point is still there: from exactly 1,000 plants come 1,000. But 999 plants do not stay near it. A pencil can stand on its point in the same sense, and you do not meet pencils that do.

::: check chk:f5-02-find-the-fixed-points
A rule for a colony of birds is $N_{t+1} = 0.8 N_t + 30$: of each ten birds eight come back, and 30 birds arrive from another place each year. Find the fixed point, and say in words what balances there.
:::
