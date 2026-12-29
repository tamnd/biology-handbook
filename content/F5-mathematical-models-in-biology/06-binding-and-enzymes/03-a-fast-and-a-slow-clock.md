---
title: A fast and a slow clock
---

A row of lavender stands in the sun, full of bees. A bee lands, drinks for a few seconds and flies on. Count the bees on the row every ten seconds, and the number hardly changes. But by evening the nectar runs low, and fewer bees stay. Two clocks run in that row. The bees come and go in seconds, and the nectar goes down in hours. For the bees, the nectar of the next minute is as good as constant. For the nectar, the bees are always already at their level.

An [[enzyme>]] is such a row of flowers. The molecules that it works on come and go fast, and their store goes down slowly.

## Three steps, three equations

The enzyme E meets the molecule S, its substrate. They form a pair C. The pair falls apart again, or it goes on to the product P and the free enzyme:

$$ \mathrm{E} + \mathrm{S} \rightleftharpoons \mathrm{C} \longrightarrow \mathrm{E} + \mathrm{P}. $$

The first two steps are the binding of @sec:binding-comes-to-rest with the rate constants $k_1$ and $k_{-1}$. New is one more way out of the pair, with $k_2$. Letters in italics are concentrations, and $E_0$ is all enzyme, free or in pairs. The free enzyme is $E = E_0 - C$. Each flow stands once where it leaves and once where it arrives:

$$ \frac{\mathrm{d}S}{\mathrm{d}t} = -k_1 E S + k_{-1} C, \qquad \frac{\mathrm{d}C}{\mathrm{d}t} = k_1 E S - (k_{-1} + k_2)\,C, \qquad \frac{\mathrm{d}P}{\mathrm{d}t} = k_2 C. $$ {#eq:f5-06-three}

Add the three right sides. All terms cancel, so $S + C + P$ keeps its first value $S_0$. No molecule is lost.

There is no formula in plain functions of time that solves @eq:f5-06-three. So let a computer take small steps. @fig:f5-06-enzyme-strip shows the result for an enzyme with made-up numbers: $E_0 = \qty{0.2}{µmol/L}$, $S_0 = \qty{30}{µmol/L}$, $k_1 = 2$ for each µmol/L and second, $k_{-1} = \qty{50}{1/s}$ and $k_2 = \qty{10}{1/s}$.

::: mechanism mech:f5-06-one-flask (One flask, from the first moment to the last)
1. **Mixing.** All of the enzyme is free. The store of S is full.
2. **The enzyme fills.** Within 50 thousandths of a second half of the enzyme is in pairs. The store has hardly changed: it has lost less than 1 part in 200.
3. **The long slide.** After 18 seconds half of the store is used. Only one third of the enzyme is in pairs, because a free enzyme waits longer for the next S.
4. **The end.** After one minute the store holds 1.4 of its 30. Of a hundred enzyme molecules, five are busy.

::: figure fig:f5-06-enzyme-strip {fig=f5-06-enzyme-strip width=1 alt="Four flasks with ten enzymes and dots of substrate, and under each two bars for substrate and busy enzyme. 1: many dots, no enzyme busy, time 0. 2: nearly as many dots, five busy, 0.05 seconds. 3: half of the dots, three busy, 18 seconds. 4: one dot, none busy, 60 seconds."}
The flask at four moments (drawing; the bars are computed, the counts are rounded, and the product is not drawn).
:::
:::

## Two clocks that you can compute

*The fast clock.* Hold $S$ still for a moment. Put $E = E_0 - C$ into the middle equation:

$$ \frac{\mathrm{d}C}{\mathrm{d}t} = k_1 E_0 S - (k_1 S + k_{-1} + k_2)\,C. $$

It is the binding equation again, with $k_{-1} + k_2$ in the place of $k_\mathrm{off}$. So the gap to the level shrinks at the rate $k_1 S + k_{-1} + k_2$. With our numbers that is $2 \times 30 + 50 + 10 = 120$ per second, and half of the gap closes in $0.693/120 = 0.0058$ seconds.

*The slow clock.* The store holds \qty{30}{µmol/L}. The enzyme makes at most $k_2 E_0 = 10 \times 0.2 = 2$ µmol/L of product in a second. So the store lasts at least 15 seconds, more than two thousand times as long.

::: definition def:f5-06-qss (Quasi-steady state) {lean="none: the name of an approximation; the size of its error needs a theorem on two time scales"}
A fast part of a model is in a **quasi-steady state** when it always stands close to a certain level. That is the level at which its own flows in and out would balance if the slow parts were held still. The level moves, but only as fast as the slow parts move.
:::

"Quasi" means "as if". The pairs are not at rest: their number falls from 0.1 to nearly zero in the minute. But look at the sizes. Ten seconds after the start, pairs are formed at \qty{4.9}{µmol/L} in a second and lost at the same rate, within one part in 2,000. The small difference is the slow fall of $C$. So we may set the flows equal, although $\mathrm{d}C/\mathrm{d}t$ is not zero.

## The path in the plane

Draw the state of the flask as one point, with $S$ to the right and $C$ upwards, as in the [[phase-plane]] of Chapter 5, Phase lines and planes. The line on which the flows of $C$ balance is the [[nullcline]] of $C$. @fig:f5-06-phase-path shows what happens. The point starts at the lower right. It shoots up to the line, almost straight, because $S$ has no time to change. Then it creeps to the left along the line until the store is empty.

::: figure fig:f5-06-phase-path {fig=f5-06-phase-path width=1 alt="Pairs against substrate, 0 to 30. a: a dashed curve bends up to 0.1. The solid path goes straight up from the lower right to it and then lies on it down to zero. b: much enzyme, the dashed curve reaches 15. The solid path runs to the upper left, crosses it near substrate 17 and pairs 11, and stays above it."}
The flask as a point in a plane, computed with made-up numbers. Solid: the full model. Dashed: the line on which the flows of the pairs balance. (a) Little enzyme, \qty{0.2}{µmol/L}. The path jumps to the line and then follows it. (b) As much enzyme as substrate, \qty{30}{µmol/L}. The path does not lie on the line.
:::

In panel (a) one curve is enough to know the state: tell me $S$, and I tell you $C$. Three equations have become one. Panel (b) is a warning, and we come back to it.

::: check chk:f5-06-name-clocks
In a glass of lemonade each bubble grows and rises in seconds, and the drink goes flat in an hour. What is the fast part of a model of this glass, and what is the slow part? Which of them may you put in a quasi-steady state?
:::
