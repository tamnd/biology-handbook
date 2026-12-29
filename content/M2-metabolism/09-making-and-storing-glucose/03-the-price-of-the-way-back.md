---
title: The price of the way back
---

Put coins on the table, one for each ATP or GTP. Walk one glucose down to two pyruvates, and take a coin or lay one down at each step that asks for it. Then walk the two pyruvates back up. Your purse is not the same at the end as it was at the start.

## Count the coins

A GTP counts as much as an ATP. An enzyme passes the last phosphate from one to the other, and this step lies near equilibrium. All numbers are for one glucose, so each step with three carbons counts twice.

| Place on the path | Down, with glycolysis | Up, with gluconeogenesis |
| --- | --- | --- |
| glucose and glucose 6-phosphate | 1 paid | 0 |
| fructose 6-phosphate and fructose 1,6-bisphosphate | 1 paid | 0 |
| 1,3-bisphosphoglycerate and 3-phosphoglycerate | 2 earned | 2 paid |
| phosphoenolpyruvate and pyruvate | 2 earned | 4 paid |
| *Sum* | 2 earned | 6 paid |

A pair of electrons in NADH goes in twice on the way up, and comes out twice on the way down, so for NADH the books are even. For the way up from pyruvate the sum of all steps is

$$\begin{aligned} & 2\,\text{pyruvate} + 4\,\text{ATP} + 2\,\text{GTP} + 2\,\text{NADH} + 6\,\mathrm{H_2O} \\ & \quad \rightarrow \text{glucose} + 4\,\text{ADP} + 2\,\text{GDP} + 6\,\mathrm{P_i} + 2\,\text{NAD}^+ + 2\,\mathrm{H^+} \end{aligned}$$

We checked the atoms and the charge of each step and of the sum with a short program, from the formulas in Rhea at pH 7.3 [@bansal2022].

Now add the way down. Glucose and pyruvate cancel, and so does NADH. What remains is

$$4\,\text{ATP} + 4\,\mathrm{H_2O} \rightarrow 4\,\text{ADP} + 4\,\mathrm{P_i} + 4\,\mathrm{H^+}$$

One glucose goes down and comes back, and four ATP have been split with water. Nothing else has changed.

## Could it cost nothing?

Is this a fault of the cell? Could another cell go down and up for free? A few lines of algebra answer the question for every pair of paths, known or not. Free energies add: the $\Delta G$ of a route is the sum of the $\Delta G$ of its steps ([[gibbs-free-energy|free energy]], F2).

::: proposition prop:m2-09-both-ways-cost (Both ways cost)
Let one route turn A into B and use other substances on the way, and let a second route turn B back into A. If both routes have $\Delta G < 0$ at the same concentrations, the net change of the round trip, which is a reaction of the other substances only, has $\Delta G < 0$. So something else was used up.
:::

::: proof
Write the first route as A + X → B + Y, where X stands for all other substances that go in and Y for all that come out. Its free energy change is $\Delta G_1$. Write the second route as B + U → A + V, with $\Delta G_2$.

Add the two routes. A and B stand once on each side, and they cancel. What remains is X + U → Y + V.

At fixed concentrations each substance has a fixed free energy for each mole. The $\Delta G$ of a reaction is the sum for the products minus the sum for the substrates. In the sum of the two routes the terms of A and of B cancel as well, so the net reaction has

$$\Delta G = \Delta G_1 + \Delta G_2$$

Both terms on the right are below zero, so their sum is below zero.

Now suppose that nothing else was used up. Then X and U together are the same as Y and V together, each term on one side stands on the other side too, and $\Delta G = 0$. This contradicts $\Delta G < 0$. So the other substances have changed.
:::

The proof does not say *how much* must be paid. It says that the price is above zero, and that it is the sum of the two falls. A path that ran near equilibrium in both directions would cost next to nothing, and would hardly run. It assumes that the concentrations are the same for both routes. If the glucose is broken down in a muscle now and made again in the liver later, each place has its own concentrations, and a step near equilibrium can go down here and up there.

::: check chk:m2-09-free-return
A friend draws a new enzyme that turns fructose 1,6-bisphosphate and ADP into fructose 6-phosphate and ATP. With phosphofructokinase it would make a round trip that uses nothing. What does the proposition say about the two directions?
:::

## When both ways run at once

::: definition def:m2-09-substrate-cycle (Substrate cycle) {lean="none: a name for a pattern of reactions in a cell"}
A **substrate cycle** is a pair of opposite steps that run at the same time in one cell, each downhill and each with its own enzyme. The substances go round, and the net change is the splitting of ATP.
:::

Older books call it a futile cycle, "futile" meaning useless. In liver cells of rats that made glucose from alanine, Cohen and co-workers followed carbon-13 and found that for each four molecules that went on towards glucose one slipped back to pyruvate [@cohen1981].

Mostly the two directions do not run at full speed together. The cell slows one while it speeds up the other, with regulators at second places and with phosphate switches ([[allosteric-regulation|allosteric regulation]] and [[protein-phosphorylation|protein phosphorylation]], M1). One small molecule, fructose 2,6-bisphosphate, does both at once at the second detour: it speeds up phosphofructokinase and holds back fructose 1,6-bisphosphatase [@chandel2021]. Hormones set how much of it there is, and Chapter 15 tells the rest.

What does a slow leak the other way do? Two answers have been given: control and heat.

::: example ex:m2-09-small-push (A small push with a large effect)
Made-up numbers. In a cell 100 molecules go forward in a second and 90 go back, so 10 go forward net. A signal raises the first number by a tenth and lowers the second by a tenth.

$$110 - 81 = 29$$

The net flow has grown from 10 to 29, almost three times, although each enzyme changed by only a tenth. Without the way back, a tenth more would have given 11 in place of 10. The price of this fine handle was 90 ATP in a second.
:::

The heat was claimed for bumblebees. These insects fly in cool weather, and their flight muscles must be warm before they work. Do they warm them with a substrate cycle?

::: evidence ev:m2-09-bee-cycle (Does a cycle warm the bumblebee?)
*Question.* Is the round between fructose 6-phosphate and fructose 1,6-bisphosphate a heater?

*Method.* Eric Newsholme and co-workers had found that flight muscle of bumblebees holds at least 30 times as much fructose 1,6-bisphosphatase as other tissues [@newsholme1972]. Michael Clark and co-workers then measured the round in living bees, with one radioactive mark that is lost in it and one that stays [@clark1973].

*Observation.* In flight there was no round. In bees at rest none was seen at 27 °C, a little at 21 °C, and 10.4 micromoles in a minute for each gram at 5 °C.

*Result.* Take 50 to 65 kilojoules for a mole of ATP, and the round at 5 °C gives about 10 milliwatts for each gram. Burning sugar in flight, at the rate in the same paper, gives about 950. That is about a hundred times as much.

*Rules out.* That the cycle is the main heater of a bee that is ready to fly. Later work found that most bumblebee species of North America have little of the enzyme, too little for much heat [@staples2004].

*Open.* Whether it helps a small bee at rest.
:::

::: check chk:m2-09-net-flow
In a cell 40 molecules go forward and 30 go back in a second. (a) What is the net flow, and how many ATP does the round use? (b) The way back stops completely. What is the net flow now, and how many ATP are saved?
:::
