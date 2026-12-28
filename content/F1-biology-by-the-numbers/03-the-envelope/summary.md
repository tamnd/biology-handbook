---
title: Summary
---

- A [[fermi-estimate]] reaches an unmeasured quantity by splitting it into factors you can each guess and multiplying them (@def:f1-03-fermi-estimate). It aims at the [[order-of-magnitude]], not the digits. Fermi's own question, the piano tuners of Chicago, lands near three dozen from nothing but a chain of rough factors (@est:f1-03-piano-tuners).
- A good split names factors you have a feel for, and the units must chain to the units of the answer (@sec:split-into-factors). The leaves on a tree split into leaves per twig, twigs per branch, branches per limb and limbs per tree, and the twigs, branches and limbs all cancel.
- You can set an honest low and high for a factor far more easily than a single point (@sec:a-low-and-a-high). Judge the bracket by ratio, not by difference: a factor of a few wide is honest, and a bracket like 48 to 52 is false confidence (@chk:f1-03-ratio-not-difference).
- The [[geometric-mean]] of a low $a$ and a high $b$ is $\sqrt{a \times b}$, the value the same factor above the low as below the high (@def:f1-03-geometric-mean). It is the true middle of a bracket and the midpoint on a logarithmic scale, a fact Volume Z proves in Lean (@rem:f1-03-log-midpoint). For a bracket of 20 to 80 it gives 40, not the average 50 (@est:f1-03-geometric-mean).
- The full method multiplies the factors' geometric means for the best estimate, and all the lows and all the highs for the [[honest-range]] of the answer (@est:f1-03-leaves). A large tree carries about $1 \times 10^{5}$ leaves, honestly between about $6 \times 10^{3}$ and $2 \times 10^{6}$.
- Check an estimate from a second direction, through a split that shares no factor (@sec:check-from-a-second-direction). Counting the leaves by covering the crown's area with one leaf gives about $6 \times 10^{4}$, which agrees with the branch count to a factor of less than two (@est:f1-03-leaf-area).
- One estimate carries across scales, from the grains in a jar to the trees on the Earth, as long as you refit the factors to the new size (@sec:estimates-across-scales). Score an estimate by the ratio of estimate to a real count; a ratio between one third and three is a success.

@fig:f1-03-summary puts the method on one picture.

::: figure fig:f1-03-summary {fig=f1-03-summary width=0.9 alt="The envelope method shown as a chain of four steps across the page. Step one, split: one box labelled leaves on a tree branches into four smaller boxes, leaves per twig, twigs per branch, branches per limb, limbs per tree. Step two, bracket: each small box gets a low and a high value, such as 20 and 80. Step three, geometric mean: each bracket collapses to its geometric mean, the square root of low times high, giving 40, 20, 20, 6. Step four, multiply: the four means multiply to about ten to the fifth leaves, written with a range from six thousand to one and a half million below it. A curved arrow labelled check from a second direction loops back from the answer to a small sketch of a tree with leaves on the ground under it."}
The envelope on one picture. Split the quantity into factors, bracket each with a low and a high, take the geometric mean of each bracket, and multiply. The product is the estimate; the lows and highs multiplied give its range. A second route checks the answer.
:::

## New terms

| New term | Section |
| --- | --- |
| Fermi estimate | @sec:the-piano-tuners-of-chicago |
| geometric mean | @sec:the-geometric-mean |

## Symbols

| Symbol | Meaning | Unit | Section |
| --- | --- | --- | --- |
| $N$ | a count reached by an estimate, such as the leaves on a tree | 1 | @sec:the-piano-tuners-of-chicago |
| $a$, $b$ | the low and the high of a bracket | 1 | @sec:the-geometric-mean |
| $A$ | an area, such as the surface of a tree's crown | $\unit{m^2}$ | @sec:check-from-a-second-direction |

## Recall

Close the book and answer on paper. The last two questions go back to the previous chapters.

::: check chk:f1-03-recall
1. What is a Fermi estimate, and what does it aim to get right?
2. Why is it easier to set a low and a high for a factor than to name a single value?
3. What is the geometric mean of a low $a$ and a high $b$, in a formula?
4. Why take the geometric mean of a bracket rather than the ordinary average?
5. In the full method, how do you get the best estimate and how do you get its range?
6. What does it mean to check an estimate from a second direction, and when do the two routes agree?
7. How do you score a Fermi estimate against a real count?
8. Why does a four-factor estimate carry a range of a factor of ten or more each way?
9. How many orders of magnitude separate 100 from 100000? (Volume F1, Chapter 1.)
10. What is an honest range, and what is the honest range of the cells in a body? (Volume F1, Chapter 2.)
:::
