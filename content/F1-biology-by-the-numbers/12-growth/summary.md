---
title: Summary
---

- Growth by doubling has one short rule: after $n$ doublings a starting number $N_0$ becomes $N = N_0 \, 2^n$ (@sec:what-doubling-means). The [[doubling-time]] is the time one doubling takes, about 20 minutes for *E. coli* in rich food, which is three doublings an hour and 72 in a day.
- Doubling is far faster than it feels, because each step adds as much as everything before it. One fact bridges doublings and powers of ten: $2^{10} \approx 10^3$, so every ten doublings multiply a number by about a thousand (@sec:what-doubling-means).
- A single bacterium doubling without a check would reach the mass of the Earth in about 132 doublings, since $\qty{6e24}{kg} / \qty{1e-15}{kg} = 6 \times 10^{39} \approx 2^{132}$ (@est:f1-12-earth-doublings). At 20 minutes a doubling that is about 44 hours, under two days (@est:f1-12-earth-time).
- It never happens, because food, waste and room set a ceiling. A one-litre flask of rich food holds about $10^{12} \approx 2^{40}$ cells, so a single cell runs out after about 40 doublings, not 132 (@est:f1-12-flask). Real growth follows the S-shaped logistic curve: a free rise, a bend, and a flat top at the carrying capacity (@sec:why-it-never-happens).
- The doubling time and the growth rate are two names for one thing, linked by $t_d = \ln 2 / r$ with $\ln 2 \approx 0.69$ (@sec:doubling-time-and-rate). *E. coli* at a 20-minute doubling time has a rate of about 2.1 per hour, growing by about twice itself each hour.
- Doubling trips the mind in steady ways (@sec:growth-wrong-ideas): it feels slow but is fast, it never lasts, it is a shape and not a speed, it cares little where it starts, and it hides until the end, as the half-full pond shows on its twenty-ninth day.

@fig:f1-12-summary puts the chapter on one picture.

::: figure fig:f1-12-summary {fig=f1-12-summary width=0.8 alt="Four panels in a row joined by arrows, each a worked step from the chapter. The first panel, the rule, reads number equals start times two to the n. The second, the question, shows a bacterium and a globe and reads one cell to the mass of the Earth. The third, the sum, reads 132 doublings, about 44 hours. The fourth, the limit, shows an S-shaped curve levelling at a dashed line and reads a flask stops at about 40 doublings, carrying capacity. The picture shows one rule, doubling, carried from a question through a runaway sum to the limit that always stops it."}
The chapter in one picture. One rule, a number multiplied by $2^n$ after $n$ doublings, carried across four steps: the question of one cell to the mass of the Earth; the sum, 132 doublings or about 44 hours; and the limit, where a real flask stops at about 40 doublings and the curve levels at its carrying capacity. Cover the answers and work each from the step before.
:::

## New terms

This chapter gives the concept doubling-time its home, in @sec:what-doubling-means: the time a growing quantity needs to double. It links exponential-growth with a forward marker to its home in Volume L2, which comes later in reading order, and names logistic-growth there too, so it homes only the one term of its own. The results to carry away are the rule $N = N_0 \, 2^n$, the 132 doublings from a cell to the Earth, and the limit that always stops the rise.

## Symbols

| Symbol | Meaning | Unit | Section |
| --- | --- | --- | --- |
| $N$ | a number or amount of a growing thing | none | @sec:what-doubling-means |
| $N_0$ | the starting number | none | @sec:what-doubling-means |
| $n$ | a number of doublings | none | @sec:what-doubling-means |
| $t_d$ | a doubling time | s | @sec:what-doubling-means |
| $r$ | a growth rate | s^{-1} | @sec:doubling-time-and-rate |

## Recall

Close the book and answer on paper. The last question goes back to the half-full pond.

::: check chk:f1-12-recall
1. After $n$ doublings, by what factor is a starting number multiplied?
2. What is the doubling time of *E. coli* in rich food, in minutes, doublings an hour and doublings a day?
3. About how many doublings take a single bacterium to the mass of the Earth, and from what two masses do you get the figure?
4. How long is that at a 20-minute doubling time?
5. Name the three limits that stop such growth in the real world.
6. About how many doublings does a one-litre flask of rich food carry a single cell, and why?
7. Write the formula linking the doubling time and the growth rate.
8. What is the growth rate of *E. coli* in rich food, in per hour?
9. In one line each, say how exponential growth and logistic growth differ.
10. A pond weed doubles its cover each day and fills the pond on day 30. On what day was it half covered, and why?
:::
