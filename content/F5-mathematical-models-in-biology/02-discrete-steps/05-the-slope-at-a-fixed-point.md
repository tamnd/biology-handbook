---
title: The slope at a fixed point
---

A late frost kills 50 of the 1,000 plants. What happens to this gap in the years after? Run the rule for three kinds of plant, and write down only the distance from 1,000. A minus sign means too few.

| Year | $\lambda = 1.5$ | $\lambda = 2.6$ | $\lambda = 3.3$ |
| --- | --- | --- | --- |
| 0 | $-50$ | $-50$ | $-50$ |
| 1 | $-26.2$ | $+26.0$ | $+59.2$ |
| 2 | $-13.5$ | $-16.7$ | $-85.1$ |
| 3 | $-6.8$ | $+9.6$ | $+94.0$ |

In the first column the gap is about halved each year. In the second it changes its side and shrinks to about six tenths. In the third it changes its side and grows. So the rule multiplies the gap by nearly the same number each year. Which number is it?

## The curve near the crossing

Close to the crossing a smooth curve looks like a straight line. The steepness of that line is the derivative.

::: remark rem:f5-02-derivative (What you need of the derivative)
The derivative $f'(x)$ is the slope of the graph of $f$ at $x$. If you move from $x$ by a small $h$, then $f$ changes by about $f'(x)\, h$. Exactly said: the quotient $\frac{f(x+h) - f(x)}{h}$ comes as close to $f'(x)$ as you like when $h$ is small enough. The derivative of $cx$ is $c$. The derivative of $c x^2$ is $2 c x$.
:::

Now let $x^*$ be a fixed point and let the start be off by $h$. After one step the state is $f(x^* + h)$. That is about $f(x^*) + f'(x^*)\, h$, and $f(x^*) = x^*$. So the number that multiplies the gap is the slope of the curve at the fixed point.

Find it for the meadow.

::: derivation der:f5-02-slope-at-k (The slope of the crowded rule) {lean="none: two derivatives of a polynomial, done in full in the text"}
Multiply out the rule of @eq:f5-02-crowding, and take the derivative term by term:
$$ f(N) = \lambda N - \frac{(\lambda - 1)}{K} N^2, \qquad f'(N) = \lambda - \frac{2(\lambda - 1)}{K} N. $$
At the empty meadow, $N = 0$, the slope is $f'(0) = \lambda$. At the full meadow, $N = K$, the $K$ cancels, and $f'(K) = \lambda - 2(\lambda - 1) = 2 - \lambda$.
:::

Compare this with the table. For $\lambda = 1.5$ the slope is $0.5$: the gap is halved. For $\lambda = 2.6$ it is $-0.6$: other side, six tenths. For $\lambda = 3.3$ it is $-1.3$: other side, and larger. The first column has the quotients 0.525, 0.513 and 0.507, nearer to 0.5 as the gap shrinks.

What counts for pulling or pushing is the size of the slope with its sign left out, written $\lvert f'(x^*) \rvert$. @fig:f5-02-four-slopes puts the cases side by side.

::: figure fig:f5-02-four-slopes {fig=f5-02-four-slopes width=1 alt="Four small graphs with a dashed diagonal and a line through a fixed point in the middle. Panel a, slope 0.5: a staircase climbs to a filled circle. Panel b, slope 1.5: a staircase leads away from an open circle. Panel c, slope minus 0.6: a spiral closes on a filled circle. Panel d, slope minus 1.3: a spiral opens from an open circle."}
The rule near a fixed point, drawn as a straight line. (a) and (c): the size of the slope is below 1. (b) and (d): it is above 1. A slope above zero gives a staircase, and one below zero gives a spiral.
:::

## The rule of the slope

::: proposition prop:f5-02-stable-fixed-point (A fixed point with a small slope pulls)
Let $x^*$ be a fixed point of the map $f$, and let $f$ have a derivative at $x^*$ with $\lvert f'(x^*) \rvert < 1$. Then each start $x_0$ that is near enough to $x^*$ gives a row $x_{t+1} = f(x_t)$ that goes to $x^*$.
:::

::: proof
Choose a number $m$ with $\lvert f'(x^*) \rvert < m < 1$. For a size of 0.6 you could take $m = 0.7$.

*One step.* The quotient $\frac{f(x) - f(x^*)}{x - x^*}$ comes as close to $f'(x^*)$ as you like when $x$ is near $x^*$. So there is a distance $\delta$ such that the size of the quotient is at most $m$ for each $x \neq x^*$ that is closer to $x^*$ than $\delta$. Multiply by $\lvert x - x^* \rvert$, and use $f(x^*) = x^*$:
$$ \lvert f(x) - x^* \rvert \le m\, \lvert x - x^* \rvert. $$

*Many steps.* Start at $x_0$ closer to $x^*$ than $\delta$. The step makes the distance smaller, because $m < 1$. So $x_1$ is closer than $\delta$ too, and the same holds for each later step. After $t$ steps
$$ \lvert x_t - x^* \rvert \le m^t\, \lvert x_0 - x^* \rvert. $$
The powers of a number below 1 go to zero. So the distance goes to zero, and $x_t$ goes to $x^*$.
:::

Such a fixed point is called stable. When the size of the slope is above 1, the same argument runs the other way: near the fixed point each step makes the distance larger. That fixed point is unstable. When the size is exactly 1, the slope does not decide.

"Near enough" does not say how near, and the statement says nothing of a start far away.

::: example ex:f5-02-stable-range (For which plants does the full meadow pull?)
The slope at $K$ is $2 - \lambda$. The proposition needs $-1 < 2 - \lambda < 1$. The right part gives $\lambda > 1$, and the left part gives $\lambda < 3$. So the full meadow is stable for $1 < \lambda < 3$. The slope at 0 is $\lambda$, so for each $\lambda$ above 1 the empty meadow is unstable: a few seeds are enough to leave it. The result does not contain $K$.
:::

So growth that is too fast can shake a population that slower growth would let rest. The crowd of this year is answered a year later, all at once. If the answer is too strong, it overshoots.

::: check chk:f5-02-stable-or-not
The rule $N_{t+1} = 0.8 N_t + 30$ has the fixed point 150. What is the slope there? Is it stable, and is the walk a staircase or a spiral?
:::

::: check chk:f5-02-gap-after-frost
A plant with $\lambda = 2.2$ stands at $K = 1000$. A frost kills 10 plants. Use the slope to estimate the gap after one year and after two years.
:::
