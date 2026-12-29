---
title: Summary
---

@fig:f5-03-summary holds the chapter on one page.

::: figure fig:f5-03-summary {fig=f5-03-summary width=1 alt="Two box diagrams with a graph under each. Left: a box with one arrow out marked g x, and a curve that falls toward zero, with marks at a half and a quarter after equal times. Right: a box with an arrow in marked k and an arrow out marked g x, and a curve that rises toward a dashed line marked k over g, with marks at a half and three quarters after the same times."}
The two sentences of the chapter. Left: only equal shares are lost. Right: a constant flow comes in as well. The time of halving is the same on both sides, because the loss sets it.
:::

A rule with steps becomes a rate when the step shrinks. The change per time settles at one value, the derivative (@der:f5-03-step-to-rate, @eq:f5-03-growth, @sec:from-a-step-to-a-rate).

A [rate equation]{.idx} says: the change is what comes in minus what goes out (@def:f5-03-rate-equation). "In total" is a constant term, and "for each one" is a term multiplied by the state (@fig:f5-03-boxes-and-arrows, @sec:reading-an-equation-of-change).

[Exponential decay]{.idx} is the loss of equal shares (@def:f5-03-exponential-decay). The amount is $c_0\,e^{-g t}$, and each half-life $\ln 2/g$ takes half of what is there (@eq:f5-03-decay-solution, @eq:f5-03-half-life, @sec:caffeine-fades-in-equal-shares). On logarithmic paper it gives a straight line, and a loss of equal amounts does not (@fig:f5-03-two-rules, @ev:f5-03-caffeine-scales, @sec:testing-decay-on-log-paper).

When things are made at a constant rate and lost by equal shares, the number goes to the level $k/g$ from any start (@eq:f5-03-rest, @mod:f5-03-make-lose). The distance to the level is what decays, and so the loss sets the pace (@der:f5-03-to-rest, @ev:f5-03-one-cell-cycle). The number never goes below zero (@prop:f5-03-never-negative, @sec:making-and-losing-at-once).

A warm body loses equal shares of its gap to the room (@eq:f5-03-cooling). Quail eggs follow this roughly, and you can test it with two cups (@ev:f5-03-quail-eggs, @lab:f5-03-tea-cools, @sec:tea-cools-by-its-gap).

A [dimensional check]{.idx} finds missing letters and mixed clocks, and cannot find a wrong story (@def:f5-03-dimensional-check, @sec:check-the-units-of-a-rate).

The same equation runs from minutes in a bacterium to a week on a pond (@sec:rates-of-change-across-scales).

Five wrong ideas are common, and most of them come from thinking in amounts and not in shares (@sec:rates-of-change-wrong-ideas).

## New terms

| Term | Section |
|---|---|
| rate equation | @sec:reading-an-equation-of-change |
| exponential decay | @sec:caffeine-fades-in-equal-shares |
| dimensional check | @sec:check-the-units-of-a-rate |

## Symbols

| Symbol | Meaning | Section |
|---|---|---|
| $N$ | number of plants | @sec:from-a-step-to-a-rate |
| $r$ | growth rate for each plant | @sec:from-a-step-to-a-rate |
| $t$ | time | @sec:from-a-step-to-a-rate |
| $x$ | number of things in the box | @sec:reading-an-equation-of-change |
| $k$ | rate at which things come into the box | @sec:reading-an-equation-of-change |
| $g$ | rate of loss for each one | @sec:reading-an-equation-of-change |
| $c$ | concentration of caffeine in the blood | @sec:caffeine-fades-in-equal-shares |
| $t_{1/2}$ | time in which half is gone | @sec:caffeine-fades-in-equal-shares |
| $y$ | distance of the box from its level at rest | @sec:making-and-losing-at-once |
| $\tau$ | mean stay | @sec:making-and-losing-at-once |
| $T$ | temperature | @sec:tea-cools-by-its-gap |
| $u$ | gap between a temperature and that of the room | @sec:tea-cools-by-its-gap |

## Recall

::: check chk:f5-03-recall
1. Say $dx/dt = k - g\,x$ in words.
2. Why is a rate still there when the step has shrunk to nothing?
3. Why does equal-share decay give a straight line on logarithmic paper?
4. What sets the time to come near the level at rest, $k$ or $g$?
5. Which quantity of a cup of tea decays by equal shares?
6. Name three mistakes that a check of units cannot find.
7. Which is longer, the half-life or the mean stay, and by what factor?
8. From Chapter 1: what three things must you say about a model before you use it?
9. From Chapter 2: how do you get the number after one step from the number before it?
10. From Chapter 2: why does a rule with steps suit an insect with one brood in a year?
:::
