---
title: Summary
---

@fig:f5-02-summary holds the chapter in three pictures.

::: figure fig:f5-02-summary {fig=f5-02-summary width=1 alt="Three panels. Panel a: a box marked now with an arrow to a box marked next, an arrow in marked young, an arrow out marked losses, and a dashed arrow with a minus sign from now to the young. Panel b: a staircase between a curve and a diagonal leads to a filled circle. Panel c: a spiral leads away from an open circle to a closed box."}
(a) One step, with the crowd that holds the young back. (b) A fixed point with a slope of a size below 1 pulls. (c) One with a slope of a size above 1 pushes.
:::

A difference equation takes the state of this step and gives the state of the next (@def:f5-02-difference-equation). For the cranes of Aransas it is the bookkeeping of birds lost and young that arrive (@sec:cranes-counted-each-winter).

If births and losses per head stay the same, each step multiplies the count by one factor $\lambda = 1 + b - d$, and $N_t = \lambda^t N_0$ (@der:f5-02-many-steps). The cranes grew by a factor of 1.041 a year for 62 winters, while single years ran from 0.62 to 1.33 (@sec:the-same-factor-each-year).

A crowd lowers the growth per head. If it falls in a straight line, you get @eq:f5-02-crowding. With few plants it is the old rule again, and at $K$ it adds nothing (@sec:a-year-with-a-crowd).

A cobweb diagram walks on the graph: to the curve, then across to the diagonal. A fixed point lies where the curve crosses the diagonal, so that the next number is this number (@sec:walking-on-a-cobweb).

Near a fixed point each step multiplies the gap by about the slope of the curve. If the size of the slope is below 1, each start near enough goes to the fixed point (@prop:f5-02-stable-fixed-point). The full meadow has the slope $2 - \lambda$ and is stable for $1 < \lambda < 3$ (@sec:the-slope-at-a-fixed-point).

Above 3 the rule runs in cycles of two, four and eight years, and from about 3.57 it can be chaotic. Then two starts one plant apart are far apart after 11 years (@sec:two-year-cycles-and-chaos). A wild row of counts shows neither chaos nor chance for certain.

In jars of flour beetles a rule with three stages said in advance which treatments would rest, cycle or run wild. The counts agreed well with it, and one setting beyond chaos was regular again (@ev:f5-02-beetles, @sec:beetles-in-a-jar).

A step can belong to life or to the person who counts. Where births fall at all times, rates fit better (@sec:discrete-steps-across-scales). A fixed point is no dead place, and $K$ does not always pull (@sec:discrete-steps-wrong-ideas).

## New terms

| Term | Section |
| --- | --- |
| difference equation | @sec:cranes-counted-each-winter |
| fixed point | @sec:walking-on-a-cobweb |
| cobweb diagram | @sec:walking-on-a-cobweb |
| deterministic chaos | @sec:two-year-cycles-and-chaos |

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $N$ | number of individuals in a population | @sec:cranes-counted-each-winter |
| $t$ | number of steps since the first count | @sec:cranes-counted-each-winter |
| $b$ | young per head in one step | @sec:cranes-counted-each-winter |
| $d$ | losses per head in one step | @sec:cranes-counted-each-winter |
| $\lambda$ | factor of one step | @sec:the-same-factor-each-year |
| $K$ | number at which crowding stops growth | @sec:a-year-with-a-crowd |
| $f$ | rule that turns this state into the next | @sec:walking-on-a-cobweb |
| $x$ | state of a model after a step | @sec:the-slope-at-a-fixed-point |
| $m$ | number between the size of a slope and one | @sec:the-slope-at-a-fixed-point |
| $L$ | number of larvae | @sec:beetles-in-a-jar |
| $P$ | number of pupae | @sec:beetles-in-a-jar |
| $A$ | number of adults | @sec:beetles-in-a-jar |
| $c$ | strength of cannibalism in one step | @sec:beetles-in-a-jar |

## Recall

The last two questions go back to earlier chapters.

::: check chk:f5-02-recall
1. What is a difference equation, and what else do you need to run it?
2. What does $\lambda$ stand for, in terms of young and losses?
3. Write the count after $t$ steps when each step has the same factor.
4. What does the crowded rule assume about the growth per head?
5. What is a fixed point? Name both fixed points of the crowded rule.
6. The slope at a fixed point is $-1.3$. Does the point pull or push, and is the walk a staircase or a spiral?
7. By what factor does a number grow in ten doublings? (Volume F1, Growth.)
8. What is an assumption of a model, and why must it be written down? (Chapter 1, What a model is for.)
:::
