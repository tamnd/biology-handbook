---
title: A loop that draws itself
---

Push a child on a swing and let go. The swing goes to and fro, and each time a little less far, because the air and the ropes take from it. A heart is not like this. It beats before you run up the stairs and beats faster on them, and then it comes back to its own beat and its own strength.

Something in the heart puts the size of the beat right. The computed flies of the last section have this too. Start the model with 100 flies or with 5,000, and after some turns nobody can tell the two runs apart, except for the hour of the peak.

## The state goes round

To see it, draw the state and leave the time out. Two numbers describe the state, so it is a point in a [[phase-plane]], and a run is a path of that point. A swing that repeats is a closed loop. The question is what a path does that starts beside the loop.

Take the plainest rule that one can write for it. Two numbers fix the point: its distance $A$ from the middle, and the angle $\theta$ (theta) to which it has turned. The angle grows evenly. The distance grows by the logistic rule, which you know from the growth of a population:
$$ \frac{d\theta}{dt} = \omega, \qquad \frac{dA}{dt} = r A \left( 1 - \frac{A}{A_0} \right). $$ {#eq:f5-08-clock-rule}

The first says that the turning has one speed. The second says that a swing below the size $A_0$ grows, and a swing above it shrinks. No animal obeys this rule to the letter. It is a model of the property and not of a mechanism. Panel (a) of @fig:f5-08-limit-cycle has its paths.

::: example ex:f5-08-back-to-size (How fast a swing comes back)
A rhythm has a period of a day, and $r = \qty{1.5}{d^{-1}}$ (made-up numbers). A disturbance leaves it with half its size, so $A = 0.5 A_0$. Read the free share as in a population: the distance grows at the rate $1.5 \times 0.5 = 0.75$ per day at that moment. Near the full size the gap closes by the factor $e^{-1.5} = 0.22$ in each turn. After three days a small gap is down to $0.22 \times 0.22 \times 0.22 = 0.011$ of what it was, about one percent.
:::

::: figure fig:f5-08-limit-cycle {fig=f5-08-limit-cycle width=1 alt="Two planes. In panel a one path starts near an open circle in the middle and winds outwards, another starts far outside and winds inwards, and both end on one thick closed loop. In panel b three closed loops lie one inside another round a point, and none leads to another."}
(a) One loop for all starts. The paths from inside and from outside end on the same thick loop. The open circle is a state of rest that pushes. (b) A loop for each start. A push moves the state to another loop, and it stays there.
:::

::: definition def:f5-08-limit-cycle (Limit cycle) {lean="none: a term for a kind of path of a system; the statements about it are in Math 3.0"}
A **limit cycle** is a closed loop of states that has no other closed loop close by. It is stable if each path that starts near enough to it comes ever nearer to it.
:::

When this chapter says that a rhythm is a limit cycle, a stable one is meant. The word limit is meant as in mathematics: the paths come as near as you like.

Panel (b) shows loops of the other kind. There each start has its own loop, and a push leaves its mark for ever. Chapter 9, Two species, meets them in the oldest equations of hunter and prey.

## Three marks to look for

A stable limit cycle can be told from other swings by what you can measure.

| Kind of swing | Its size | After a push |
| --- | --- | --- |
| Limit cycle | its own, the same for all starts | goes back to its size, perhaps earlier or later than before |
| A loop for each start | that of the start | stays at a new size |
| A swing that dies away | smaller each turn | dies away again |
| Driven from outside | set by the driver | falls back in step with the driver |

The time of the peak is another matter. A push along the loop is not repaired, because no point on the loop is better than another. That is why a clock can be set: a push at the right time moves the hands, and the clock keeps its way of running.

The state in the middle is there too. In @eq:f5-08-late-logistic it is $N = K$, and in the cage it is about 2,050 flies. It is a [[fixed-point]], and with a long delay it pushes. A population can rest there in theory. Any small gap, and one more egg is enough, starts it on the way to the loop.

Test the idea at an edge. Let the delay become shorter. In the model of the flies the loop shrinks round its middle, and at 7.4 days it is gone, and the middle pulls. So a rhythm can die through a parameter that changes a little, though nothing broke. And it can begin in the same way.

What of a system with a single number and no delay, such as @eq:f5-08-late-logistic with $\tau = 0$? On a line there is no way round: to come back, the state would have to pass the same point in the other direction, and the rule gives each point one direction only. A loop needs a second number. A delay gives it, for the state is then the whole last stretch of the past.

The proofs live elsewhere. Math 3.0, Volume N4, has the theorem of Poincaré and Bendixson. It says when a path that is caught in a part of the plane, with no fixed point there, must run to a closed loop.

::: check chk:f5-08-which-loop
A culture of cells shows a rhythm in its light. You add cold water for a moment, and the size of the swing falls to a third. Four turns later it has its old size, but the peaks come six hours later than in the culture beside it. Which rows of the table fit, and which do not?
:::

::: check chk:f5-08-one-number
Can $\frac{dN}{dt} = f(N)$, with one number $N$ and no delay, have a swing that repeats? Give the reason in one sentence.
:::
