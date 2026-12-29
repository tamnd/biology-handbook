---
title: The slope where change stops
---

A heron comes to the pond and takes 40 of the 800 snails. Will the pond recover, and how long does it take? The phase line answers the first question: the arrow at 760 points back to 800. For the second you must look closely at the curve near the fixed point.

Compute the change for a few numbers near 800. Write the gap $u = N - 800$ beside it. A minus sign means too few.

| Snails $N$ | Gap $u$ | Change per month | Change divided by gap |
| --- | --- | --- | --- |
| 760 | $-40$ | $+19.0$ | $-0.475$ |
| 780 | $-20$ | $+9.75$ | $-0.488$ |
| 820 | $+20$ | $-10.25$ | $-0.512$ |
| 840 | $+40$ | $-21.0$ | $-0.525$ |

The last column is almost the same number in each line, and it comes nearer to $-0.5$ as the gap gets smaller. So near 800 the change is about $-0.5$ times the gap.

You know such a rule from Chapter 3, Rates of change: the change is a fixed share of what is there. That is [[exponential-decay]]. Here it is the gap that decays, and not the snails.

## The number is a slope

Where does the $-0.5$ come from? Look at the curve in @fig:f5-05-slope-test. Close to the point where it crosses zero, a smooth curve looks like a straight line. The steepness of that line is the derivative of the curve.

::: remark rem:f5-05-derivative (What you need of the derivative)
The derivative $f'(N)$ is the slope of the graph of $f$ at $N$. When you move from $N$ by a small $u$, then $f$ changes by about $f'(N)\,u$. The smaller $u$ is, the smaller the error compared with $u$. The derivative of $c N$ is $c$, and the derivative of $c N^2$ is $2 c N$.
:::

::: figure fig:f5-05-slope-test {fig=f5-05-slope-test width=1 alt="Two panels. Panel a: the arch of the pond with a short straight line laid on it at 0, rising, beside an open circle, and one at 800, falling, beside a filled circle. Panel b: two curves of the gap against time in months from 0 to 8. One starts at minus 40 and shrinks towards zero. One starts at 5 and grows to 37 in four months."}
(a) The slope of the rate curve at its two fixed points. (b) What happens to a small gap. At 800 a gap of 40 snails shrinks. At 0 a gap of 5 snails grows. The lines of (b) follow the straight-line rule.
:::

Write $f(N)$ for the rate of change, so that $\frac{dN}{dt} = f(N)$, and let $N^*$ be a fixed point. That means $f(N^*) = 0$. Let the state be off by a small gap $u$.

::: derivation der:f5-05-small-gap (What a small gap does) {lean="none: a calculation with the straight line that touches the curve; Mathematics 3.0, Volume N4, proves when the curve follows it"}
*Step 1.* The state is $N = N^* + u$. The fixed point stands still, so the gap changes as fast as the state does: $\frac{du}{dt} = \frac{dN}{dt} = f(N^* + u)$.

*Step 2.* For a small gap, $f(N^* + u)$ is about $f(N^*) + f'(N^*)\,u$. The first term is zero.

*Step 3.* Write $s$ for the slope $f'(N^*)$. Then
$$ \frac{du}{dt} = s\,u, \qquad \text{so} \qquad u(t) = u_0\, e^{s t}, $$ {#eq:f5-05-gap}
where $u_0$ is the gap at the start.
:::

If $s$ is below zero, the gap shrinks and the point is stable. If $s$ is above zero, the gap grows and the point is unstable. If $s$ is zero, the straight line says nothing, and you must look at the arrows on both sides.

For the pond, multiply out: $f(N) = r N - \frac{r}{K} N^2$. The derivative is $f'(N) = r - \frac{2 r}{K} N$. At the empty pond it is $r$. At the full pond it is $r - 2 r = -r$. So the empty pond is unstable and the full pond is stable, for each $r$ above zero.

::: example ex:f5-05-after-the-heron (How long the pond needs)
The slope at 800 is $-0.5$ per month. The gap is $-40$ snails after the heron. After two months it is about $-40 \times e^{-0.5 \times 2} = -14.7$, so there are about 785 snails. The time $1/0.5 = 2$ months is the time scale of the return: in each such time the gap falls to about 37 percent.
:::

## Steps and rates have different tests

Chapter 2, Discrete steps, has a test that looks like this one and is not the same. Hold them side by side.

| | Rule with steps, $N_{t+1} = f(N_t)$ | Rule with rates, $dN/dt = f(N)$ |
| --- | --- | --- |
| Fixed point | $f(N^*) = N^*$ | $f(N^*) = 0$ |
| Stable when | the slope lies between $-1$ and $1$ | the slope is below $0$ |
| Can it overshoot? | yes, when the slope is below $0$ | no |

A rule with steps answers a year later, so it can jump over the target. A rule with rates looks all the time: when the number comes close to 800, the change is already small.

::: check chk:f5-05-slope-of-egrets
Take the egrets again, $\frac{dN}{dt} = 30 - 0.2\,N$. What is the slope of the rate? Is 150 stable, and in what time does a gap of 50 birds fall to about 18?
:::
