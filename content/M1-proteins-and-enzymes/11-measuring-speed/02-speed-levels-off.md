---
title: The speed levels off
---

Now line up eight flasks. Each holds the same amount of invertase, the same buffer and another amount of sugar. Measure the first rate in each. This is the second experiment of the paper [@michaelis1913].

| Sucrose in mmol/L | 7.7 | 15.4 | 30.8 | 48 | 96 | 192 | 385 | 770 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| First rate in degrees per minute | 0.0267 | 0.0350 | 0.0500 | 0.0583 | 0.0682 | 0.0750 | 0.0750 | 0.0630 |

Read it from the left. From 7.7 to \qty{30.8}{mmol/L} the sugar grows four times, and the rate less than two times. From 96 to 385 the sugar grows four times again, and the rate gains a tenth. At the far right it even falls. Section 7 comes back to that last flask.

In Volume F2 you met reactions of the first order: twice the reactant, twice the rate. This one begins almost like that and ends almost at order zero, where more reactant changes nothing. No single order describes it.

## What is it that is full?

Something in the flask reaches a limit. It is not the sugar, and it is not the water. Try the enzyme. In their fourth experiment Michaelis and Menten used half as much of the same enzyme solution.

::: example ex:m1-11-half-the-enzyme (Half the enzyme)
Compare three flasks that differ only in the enzyme.

| Sucrose in mmol/L | Full amount | Half amount | Ratio |
| --- | --- | --- | --- |
| 48 | 0.0583 | 0.0284 | 2.05 |
| 192 | 0.0750 | 0.0374 | 2.01 |
| 385 | 0.0750 | 0.0365 | 2.05 |

The rates are in degrees per minute. At \qty{385}{mmol/L} more sugar brings nothing. Twice the enzyme brings twice the rate there, as everywhere else in the table. So the enzyme sets the limit.
:::

That settles the first prediction. Doubling the enzyme doubles the first rate at any amount of sugar. Doubling the sugar does so only when there is little of it.

## Busy enzymes

The explanation that Michaelis and Menten used came from Victor Henri in Paris, ten years before. To be cut, a sucrose must first sit on the enzyme. The two form a loose *complex*. The complex lives for a moment. Then it falls apart, either into what it was before, or into enzyme and products. Write E for the free enzyme, S for the substrate, ES for the complex and P for the products:

$$ \mathrm{E} + \mathrm{S} \rightleftharpoons \mathrm{ES} \longrightarrow \mathrm{E} + \mathrm{P}. $$

An enzyme that is holding a substrate cannot take another. It is *busy*. The rate at which product appears is the number of busy enzymes times how often each one finishes. And that explains the curve (@fig:m1-11-busy-enzymes):

- *Little substrate.* Most enzymes are free and wait. Double the substrate, and nearly twice as many are busy. The rate nearly doubles.
- *Much substrate.* As soon as an enzyme lets go of its products, the next substrate is there. Nearly all enzymes are busy all the time. More substrate finds no free one. But no line forms in the flask. A substrate drifts and knocks into everything, busy enzymes and walls too.

::: figure fig:m1-11-busy-enzymes {fig=m1-11-busy-enzymes width=1 alt="A curve of rate against substrate concentration that rises steeply and then levels off under a dashed line named maximum rate. Three small windows show ten plum enzymes each, with a notch for the substrate. In the first window two of ten notches hold a blue substrate, in the second five, in the third nine."}
Why the rate levels off. Each window shows ten enzymes at one point of the curve. The rate follows the number of busy ones. The curve is calculated, and the enzymes are a drawing and not to scale.
:::

## Be an enzyme

You can feel both ends of the curve in your own hand. This game goes back to an experiment of the ecologist C. S. Holling, in which people picked up discs. Section 8 tells what it had to do with hunting animals.

::: lab lab:m1-11-hand (Your hand as an enzyme) {kind=activity kit=kitchen hazard=0 minutes=40 people=self replicates=3 control="the same number of discs picked up with open eyes, which takes away the search and leaves the handling"}
*Question.* How does the number of discs that a hand picks up in 30 seconds depend on how many lie on the table?

*Your prediction.* Draw the curve before you begin. Will 80 discs give twice as many as 40?

::: safety
Use paper discs or dry pasta pieces wider than 2 centimetres, and keep them away from small children, who could choke on them. Clear the table of cups and sharp things, because one of you works with closed eyes. Nothing from the table is eaten afterwards. The paper goes into the paper bin.
:::

*You need.* Two people, 80 paper discs of about 3 centimetres, a box, a clock, and a square of 60 by 60 centimetres marked on a table.

*Steps.*

1. Scatter 5 discs over the square. The "enzyme" closes their eyes and uses one hand.
2. For 30 seconds the enzyme taps the square with one finger. When the finger meets a disc, the hand picks it up, puts it into the box beside the square, and goes back.
3. The partner lays a new disc on the square, somewhere else, for each one that is picked up. So the number on the table stays the same, and you measure a first rate all the time.
4. Count the discs in the box. Do this three times.
5. Do the same with 10, 20, 40 and 80 discs, in a mixed order.
6. *The control.* Do 5 and 80 once more with open eyes.

*Your table.* One line for each trial: discs on the table, discs in the box, eyes open or closed. Draw the mean of each three against the number on the table.

*From the table to an answer.* At the left end the search sets the pace. At the right end it is the handling: gripping, lifting, letting go. With open eyes there is hardly any search, so the two numbers of the control should lie close together. If they do not, something else is changing.

*What could be wrong.* You learn where the discs lie, and you get faster with practice. The mixed order spreads this over all points. A tired hand does the opposite.
:::

::: check chk:m1-11-order
The rate of an enzyme reaction hardly changes when you double the substrate. Which order does the reaction have in the substrate there? What does that say about the enzyme?
:::
