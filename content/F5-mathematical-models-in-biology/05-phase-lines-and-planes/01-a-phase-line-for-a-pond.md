---
title: A phase line for a pond
---

Think of a garden pond with snails, made up so that the numbers stay plain. While there are few snails, each adds half a snail a month to the pond. Snails graze on the green film on the stones, and there is film for 800 of them. The more snails there are, the less each one adds, and at 800 the births only replace the deaths.

In boxes and arrows: one rounded box with the number of snails, one arrow in for births and one arrow out for deaths. A dashed arrow with a minus sign runs from the number back to the births, because a crowd holds the young back. Chapter 4, Limits to growth, writes this story as the [[logistic-equation]]:
$$ \frac{dN}{dt} = r\,N \left(1 - \frac{N}{K}\right). $$ {#eq:f5-05-pond}

Here $N$ is the number of snails and $t$ the time in months. The growth rate per head is $r = 0.5$ per month, and $K = 800$ is the number that the pond can hold. In words: the change per month is the growth of all snails, times the share of the film that is still free. The letters stand for plain numbers in this chapter, and the words beside them give the unit.

Chapter 4 solves this equation. We only ask it six questions.

## Ask for the change, not for the solution

A [[rate-equation]] does not tell you the number of snails next year. It tells you the change now, if you say how many there are now. So choose a few numbers and compute the change of each.

| Snails $N$ | Free share $1 - N/800$ | Change $dN/dt$, snails per month |
| --- | --- | --- |
| 0 | 1 | $0$ |
| 200 | 0.75 | $0.5 \times 200 \times 0.75 = 75$ |
| 400 | 0.50 | $0.5 \times 400 \times 0.50 = 100$ |
| 600 | 0.25 | $0.5 \times 600 \times 0.25 = 75$ |
| 800 | 0 | $0$ |
| 1,000 | $-0.25$ | $0.5 \times 1000 \times (-0.25) = -125$ |

Cover the last column and fill it in yourself once. Then plot it, with $N$ to the right and the change upwards. Time is not on this graph. It shows how fast the number changes, for each number that there could be.

## Turn the graph into arrows

Now read only the sign. Where the curve lies above zero, the number of snails grows, so draw an arrow to the right. Where it lies below zero, the number falls, so draw an arrow to the left. Where the curve is zero, nothing changes, so draw a circle. @fig:f5-05-phase-line does this in three pictures.

::: figure fig:f5-05-phase-line {fig=f5-05-phase-line width=1 alt="Three panels above the same axis from 0 to 1,000 snails. Panel a: six dots at 0, 75, 100, 75, 0 and minus 125 snails per month, on an arch. Panel b: the arch lies above zero between 0 and 800, where a plus sign stands, and below zero beyond 800, where a minus sign stands. Panel c: a level line with an open circle at 0, arrows to the right up to a filled circle at 800, and an arrow to the left from 1,000."}
From an equation to a phase line, for the made-up pond. (a) The six answers of the table. (b) Only the sign counts. (c) The arrows show which way the number of snails moves in time.
:::

::: definition def:f5-05-phase-line (Phase line) {lean="none: a name for a drawing"}
A **phase line** is an axis with each possible value of one state variable. A circle marks each value at which the rate of change is zero, and arrows show in which direction the state moves in time.
:::

"Phase" is an old word for the state of a thing, as in the phases of the moon. The [[state-variable]] is the number that the model follows, here the number of snails.

A circle marks a [[fixed-point]]: a state that the rule does not change. Chapter 2, Discrete steps, met fixed points for rules with steps, and here the condition is $dN/dt = 0$. The arrows on both sides of 800 point to it. Such a point is called *stable*, and we fill the circle. The arrow beside 0 points away from it. Such a point is called *unstable*, and we leave the circle open.

What does the line tell you? From 5 snails the number climbs to 800. From 1,000 it falls to 800. It climbs fastest in between, where the arch is highest, at 400. You know the end of each story, and you solved nothing.

::: example ex:f5-05-read-the-pond (Two starts on one line)
*Start at 100 snails.* The change is $0.5 \times 100 \times (1 - 100/800) = 43.75$, about 44 snails per month. It is above zero, so the number grows. It goes on to 800.

*Start at 0.* The change is 0. An empty pond stays empty, because snails come from snails.
:::

## A line has no way back

There is something that the pond cannot do: swing up and down round 800.

::: proposition prop:f5-05-no-turn (One number, one direction) {lean="none: a short argument in the text; the theorem on unique solutions behind it is in Mathematics 3.0, Volume N4"}
Let the rate of change of $N$ be a continuous function of $N$ and of nothing else. Then a solution that has left a value $N_1$ and moved up never comes back to $N_1$, and the same holds for a move down.
:::

*Why.* Suppose the number went up through a value and later came down through the same value. On the way up the rate there cannot be below zero, and on the way down it cannot be above zero. But the rate belongs to the value, not to the day. So it is zero there, for this value and for each value near it that the number passed twice. Where the rate is zero for a whole stretch of values, nothing moves. So there was no way up.

The argument has conditions, and they are useful. If a pond does swing up and down, then one of them is broken. Perhaps the rate depends on the season, or on the number of last month, or on a second number such as the amount of green film. Chapter 8, Rhythms, begins there.

A phase line leaves something out as well: the clock. It shows where the state goes, not when it arrives.

::: check chk:f5-05-warden
On a field 30 egrets arrive each hour, and each egret on the field leaves at the rate 0.2 per hour, so $\frac{dN}{dt} = 30 - 0.2\,N$. Compute the change at 100, 150 and 200 birds. Draw the phase line. Is there a stable fixed point?
:::

::: check chk:f5-05-which-way
A phase line has fixed points at 0, 20 and 90, and the arrows between them point left, then right, then left beyond 90. Which points are stable? Where does a start at 19 go?
:::
