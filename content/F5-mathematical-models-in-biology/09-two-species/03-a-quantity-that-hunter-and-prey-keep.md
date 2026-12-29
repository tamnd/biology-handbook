---
title: A quantity that hunter and prey keep
---

A child on a swing is fast at the bottom and slow at the top. Speed and height both change all the time. But a certain sum of the two stays the same, as long as nobody pushes and nothing rubs. Physics calls that sum the energy. If you know it, you know how high the swing can go, and you need not follow it second by second.

Hares and lynx swing too. Do the two equations also keep something? They do, and a pocket calculator can show it. Take the run from 100 hares and 20 lynx, and at each time work out

$$ V = 0.01 x - 0.5 \ln x + 0.04 y - 0.8 \ln y. $$

| Year | Hares $x$ | Lynx $y$ | $V$ |
| --- | --- | --- | --- |
| 0 | 100.0 | 20.0 | $-2.90$ |
| 2 | 46.3 | 35.0 | $-2.90$ |
| 4 | 21.0 | 23.2 | $-2.90$ |
| 6 | 25.4 | 13.2 | $-2.90$ |
| 8 | 52.1 | 10.0 | $-2.90$ |
| 10 | 97.7 | 16.8 | $-2.90$ |

The hares fall to a fifth and rise again, the lynx more than triple and fall back, and the last column does not move. (The states come from our own small-step run of the equations.)

::: definition def:f5-09-conserved-quantity (Conserved quantity) {lean="none: a name for a kind of function; the proposition after it has the statement"}
A **conserved quantity** of a model is a number worked out from the state that keeps its value along each run. Different runs can have different values.
:::

## Where the formula comes from

First a reminder. The derivative of $\ln x$ is $1/x$. If $x$ changes with time, the chain rule gives

$$ \frac{d}{dt} \ln x = \frac{1}{x} \frac{dx}{dt}. $$ {#eq:f5-09-log}

In words: the rate of change of the logarithm is the growth per head. That is why logarithms come in here at all.

::: derivation der:f5-09-guess-v (How to find the quantity)
Divide each equation by its own number. The growth per head of the prey is $a - by$, and that of the hunters is $dx - c$. The first has only $y$ in it, and the second only $x$.

So the growth per head of the prey, multiplied by the growth per head of the hunters, can be written in two ways:

$$ (dx - c) \cdot \frac{1}{x} \frac{dx}{dt} \; = \; (dx - c)(a - by) \; = \; (a - by) \cdot \frac{1}{y} \frac{dy}{dt}. $$

Bring both ends to one side:

$$ \left( d - \frac{c}{x} \right) \frac{dx}{dt} + \left( b - \frac{a}{y} \right) \frac{dy}{dt} = 0. $$

The first bracket is the derivative of $dx - c \ln x$, and the second that of $by - a \ln y$. So the left side is the rate of change of the sum of both. A thing whose rate of change is zero stays as it is.
:::

::: proposition prop:f5-09-conserved (Hunter and prey keep a quantity)
Let $a$, $b$, $c$ and $d$ be above zero. Along each solution of @eq:f5-09-prey and @eq:f5-09-hunter with $x$ and $y$ above zero, the quantity
$$ V = d x - c \ln x + b y - a \ln y $$ {#eq:f5-09-v}
does not change.

::: proof
Both numbers are above zero, so the logarithms exist. By the chain rule and @eq:f5-09-log,
$$ \frac{dV}{dt} = \left( d - \frac{c}{x} \right) \frac{dx}{dt} + \left( b - \frac{a}{y} \right) \frac{dy}{dt}. $$
Put in $dx/dt = x(a - by)$ and $dy/dt = y(dx - c)$. The $x$ cancels in the first product and the $y$ in the second:
$$ \frac{dV}{dt} = (dx - c)(a - by) + (by - a)(dx - c) = 0, $$
because $by - a$ is $-(a - by)$. A quantity with the rate zero at each time is constant.
:::
:::

The units agree too. In $dx$ and $c$ the unit is one over a year, and so it is in $by$ and $a$. Each of the four terms of $V$ is a rate.

## Why the loops close

Look at the part with the prey, $dx - c \ln x$. For small $x$ the logarithm makes it large. For large $x$ the first term does. Between the two it has one lowest place, where its slope $d - c/x$ is zero: at $x = c/d$. The part with the hunters has its lowest place at $y = a/b$. So $V$ over the phase plane is a bowl, with its one lowest point at rest, where our example has $V = -3.05$.

A run keeps its height in the bowl. All points of one height make a ring round the bottom, and the run goes round on it. On the ring there is no place where both rates are zero, so the run cannot stop. It comes back to its start and then does the same again. @fig:f5-09-rings shows some of these rings. (Math 3.0, Volume N4, has the proof that each loop closes.)

::: figure fig:f5-09-rings {fig=f5-09-rings width=1 alt="Panel a: four closed rings round the resting point at 50 hares and 20 lynx, the outer one from about 9 to 150 hares, with arrows that turn anticlockwise. Panel b: the ring from 100 hares as a dashed line, and the points of the hand table, which leave the ring and spiral outwards."}
(a) Rings of equal $V$. Each start has its own ring for ever. (b) The points of the hand method with steps of half a year leave the ring. The equations do not do that; the long step does.
:::

This has two uses.

**It shows what the model says about a push.** Suppose that a hard winter kills half the hares. The state now sits on another ring, and it stays there. Nothing leads it back to the old one. Such a cycle is called neutral. Compare the [[limit-cycle]] of Chapter 8, Rhythms, a loop that pulls the runs near it back to itself.

**It checks a program.** Work out $V$ for the hand table of the last section. It starts at $-2.90$, and after two years it is $-2.78$, after twelve years $-1.97$. Panel (b) of @fig:f5-09-rings shows that the hand points spiral out. A person who trusted them would report that hares and lynx swing ever more wildly. That is a fault of the long step.

## How long is one turn?

::: derivation der:f5-09-period (The period of a small loop)
Let $u = x - x^*$ and $w = y - y^*$ be small distances from rest. From $dx/dt = -b x (y - y^*)$ and $dy/dt = d y (x - x^*)$, with $x$ near $x^* = c/d$ and $y$ near $y^* = a/b$:

$$ \frac{du}{dt} \approx -\frac{bc}{d} w, \qquad \frac{dw}{dt} \approx \frac{ad}{b} u. $$

Take the rate of change once more, and put the second into the first: $\frac{d^2 u}{dt^2} \approx -a c u$. This is the equation of a swing. Its solutions are sines and cosines of $\sqrt{ac}\, t$, and these repeat after

$$ T = \frac{2 \pi}{\sqrt{a c}}. $$ {#eq:f5-09-period}
:::

::: example ex:f5-09-period (Ten years, because we chose it so)
With $a$ at 0.8 and $c$ at 0.5 per year, one turn takes $2\pi/\sqrt{0.4} = 9.9$ years. We picked the two numbers so that it comes out near ten. So this ten is no success of the model. Larger loops take longer: 10.4 years from 100 hares and 11.2 from 150.
:::

A test would be to measure $a$ and $c$ in some other way, and then to look at the clock. @sec:a-hunter-that-gets-full has such a case.

::: check chk:f5-09-same-ring
Somebody claims that a run of the example goes through 100 hares and 20 lynx, and later through 50 hares and 15 lynx. Use $V$ to say whether that can be.
:::

::: check chk:f5-09-which-period
In a flask the prey grow at 0.9 per day and the hunters die at 0.4 per day. What period does @eq:f5-09-period give?
:::
