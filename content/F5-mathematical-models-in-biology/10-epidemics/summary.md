---
title: Summary
---

@fig:f5-10-summary holds the chapter in one picture.

::: figure fig:f5-10-summary {fig=f5-10-summary width=1 alt="Left: boxes S, I and R in a row with two arrows. Right: the outbreak curve, with the threshold at its peak and a remainder of susceptible people at its end. Three lines below: grows above N over R nought; peak at N over R nought; ends with 1 minus z left."}
One outbreak, from the threshold to the people who are left.
:::

- **Three boxes.** The SIR model sorts people by one question and moves them by two flows, $\beta S I/N$ and $\gamma I$. The sum of the boxes stays $N$ (@mod:f5-10-sir).
- **The threshold.** The number of ill people grows when $S$ is above $N/R_0$ and falls when it is below, with $R_0 = \beta/\gamma$ (@def:f5-10-threshold). $R_0$ says how many, $\beta - \gamma$ says how fast.
- **The peak.** The turn comes when $S$ passes the threshold. Infections go on after it (@mech:f5-10-rise-and-fall).
- **The final size.** The share infected solves $z = 1 - e^{-R_0 z}$. There is an outbreak exactly when $R_0$ is above 1, and some susceptible people are left (@prop:f5-10-final-size). The disease runs out of ill people first.
- **A test.** For the school of 1978 the model fits the boys in bed and misses the number of boys who were ill, 747 against 512. In bed is not the same as infectious, and some boys may have been immune (@sec:a-good-fit-and-a-wrong-forecast).
- **Vaccination.** An outbreak cannot grow when more than $1 - 1/R_0$ are immune. Below that share, immunity still protects people who do not have it (@sec:vaccination-in-the-model).
- **Left out.** Births, seasons, chance, uneven mixing and changed behaviour. Births and seasons bring the two-year waves of measles (@sec:what-three-boxes-leave-out).
- **Wrong ideas and scales.** An end does not need a weaker germ, and $R_0$ belongs to a germ and a way of life together (@sec:epidemics-wrong-ideas, @sec:epidemics-across-scales).

## New terms

| Term | Section |
| --- | --- |
| SIR model | @sec:three-boxes-of-people |
| epidemic threshold | @sec:when-an-outbreak-can-grow |
| final size | @sec:the-final-size-of-an-outbreak |

## Recall

::: check chk:f5-10-recall
1. Write the three equations of the model and say each in words.
2. What is the threshold, and how do you find it from the equation for $I$?
3. What is true of each ill person at the peak?
4. Why can the box $S$ not empty in the model?
5. How do you find $z$ for a given $R_0$ with a pocket calculator?
6. Which two numbers of the school of 1978 cannot both be right in the simple model?
7. Which share must be immune for $R_0 = 5$?
8. From Volume F1: a number doubles every three days. By what factor does it grow in 30 days?
9. From Chapter 1: what is a model assumption, and why can a missing arrow be one?
10. From Chapter 3: a thing decays with the rate \qty{0.5}{d^{-1}}. What is left after two days, as a share?
:::
