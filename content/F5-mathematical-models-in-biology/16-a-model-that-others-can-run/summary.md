---
title: Summary
---

@fig:f5-16-summary puts the chapter on one page.

::: figure fig:f5-16-summary {fig=f5-16-summary width=1 alt="Left, an author at a table with a small sunflower. In the middle a parcel with seven lines: question and drawing; rule; state variables, start; parameters, units; method and step; check values; licence and version. Right, a stranger at a table with a computer that shows an S-curve. An arrow leads from the author through the parcel to the stranger, and a second arrow named questions leads back."}
What travels from an author to a stranger. If one line of the parcel is empty, the stranger must guess.
:::

Of 455 published models 233 ran as printed and 169 not at all, most often because a number was missing (@ev:f5-16-455-models). To repeat a model means that the same rules and numbers give the same picture. The model may still be wrong (@sec:half-of-the-models-would-not-run).

A curve of 1919 comes out to 0.13 centimetres, because the paper prints one equation, three constants with units and twelve heights (@tbl:f5-16-rebuild). The last of the five steps looks for the first point where two curves part (@mech:f5-16-rebuild). A constant for a common logarithm must be multiplied by 2.303 before it goes into a rate of change (@eq:f5-16-natural-rate).

A number is ready to travel when it has a value, a unit, a meaning and a source. A check value lets a stranger find a mistake without you (@def:f5-16-check-value). Choose it where the curve is steep, and not where all versions meet (@tbl:f5-16-faults).

The same rule can give different numbers on two machines. The step may be too long, a rate may be $0/0$ at one point, or files may come in another order (@ev:f5-16-four-computers). Take half the step and see whether the result moves (@sec:the-same-rule-on-another-machine).

SBML is a language for model files that belongs to no program, and a model archive such as BioModels keeps them under lasting names (@def:f5-16-model-archive). A file prevents slips of typing, but no wrong number (@sec:a-model-that-a-machine-can-read).

Without a licence nobody may change your model or pass it on. An open licence says yes in advance (@def:f5-16-open-licence), and a version number says which state was used (@sec:who-may-use-the-model).

The sunflower can be told in two stories, one with size as the brake and one with a clock, and both give the same curve (@eq:f5-16-same-brake). A pause in the growth would tell them apart. The hand-over sheet has seven lines (@tbl:f5-16-sheet), and the hardest one depends on what you model (@sec:a-hand-over-across-scales).

## New terms

| Term | Section |
| --- | --- |
| check value | @sec:a-check-value-for-strangers |
| model archive | @sec:a-model-that-a-machine-can-read |
| open licence | @sec:who-may-use-the-model |

## Symbols

| Symbol | Meaning | Unit | Section |
| --- | --- | --- | --- |
| $h$ | mean height of the plants above the ink mark | cm | @sec:rebuild-a-sunflower-of-1919 |
| $H$ | final mean height of the curve | cm | @sec:rebuild-a-sunflower-of-1919 |
| $t$ | time since the plants were marked | day | @sec:rebuild-a-sunflower-of-1919 |
| $t_{1/2}$ | day on which half of the final height is reached | day | @sec:rebuild-a-sunflower-of-1919 |
| $K$ | constant of the paper, for the common logarithm | 1/day | @sec:rebuild-a-sunflower-of-1919 |
| $r$ | growth of a small plant for each centimetre of its height | 1/day | @sec:rebuild-a-sunflower-of-1919 |

## Recall

Close the book and answer on paper. The last three questions go back to earlier parts of the book.

::: check chk:f5-16-recall
1. How many of the 455 models ran as printed, and how many not at all?
2. Name the three reasons that were found most often.
3. What does it mean to repeat a model, and what does it not mean?
4. How do you get the rate $r$ from a constant $K$ for the common logarithm, and why?
5. Why is a value from the end of an S-curve a bad check value?
6. How do you find out that a step is too long, when you have no closed formula?
7. Say the seven lines of the hand-over sheet by heart.
8. Chapter 10, Epidemics: why does an outbreak end before everybody has been ill?
9. Chapter 4, Limits to growth: what do the two factors in $rN(1 - N/K)$ say in words?
10. Volume F1, Honest digits: a ruler shows millimetres, and a calculator turns your leaf into 4.2173 cm. How many digits do you write?
:::
