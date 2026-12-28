---
title: Summary
---

- The p value is the chance, worked out on the assumption that the treatment does nothing, of a result at least as far from no effect as the one you saw (@def:f4-10-p-value). In the shuffle of Chapter 9 it is the share of shuffled gaps that reach at least as far from zero as the real gap, the tail of the null distribution (@sec:what-the-p-value-is). A small p value says the data sit badly with no effect; a large one gives no reason to rule out no effect.
- A p value is not the chance the treatment does nothing, not the chance the result was luck, and not a measure of how large the effect is (@sec:what-it-is-not). The first two errors swap the chance of the data given no effect for the chance of no effect given the data, a conditional read backwards. So you report the size of the effect and its interval beside the p value, never the p value on its own.
- The significance level, written $\alpha$, is the largest p value you agree to call surprising, set before you look at the data (@def:f4-10-significance-level). A result is statistically significant when $p \le \alpha$, which means only that it crossed the line, not that the effect is large, important or proven. The line of 0.05 is a convention of Fisher's, not a law of nature, and must be fixed in advance so the data cannot pick the line that suits them (@sec:the-line-you-draw).
- A test can make two mistakes. A type I error is a false alarm, calling a dead treatment significant, and its rate is at most $\alpha$ (@def:f4-10-type-i-error, @prop:f4-10-false-alarms). A type II error is a missed effect, calling a live treatment not significant, and its rate depends on the effect, the spread and the sample size (@def:f4-10-type-ii-error). Moving the line trades one against the other; only more data lowers both at once (@sec:two-kinds-of-mistake).
- When the idea tested is rarely real, a surprising share of significant results are false, even with the line held at 0.05, because the many dead ideas give more false alarms than the few real ones give true hits (@sec:the-base-rate). This base rate is what the p value cannot see, so a lone significant result from a low base rate needs a repeat before you trust it.

@fig:f4-10-summary puts the chapter on one picture.

::: figure fig:f4-10-summary {fig=f4-10-summary width=0.9 alt="A single picture of the chapter. At the centre a mound-shaped null distribution with both tails shaded, labelled the p value is the tail share if the treatment does nothing. A vertical line cuts off each tail, labelled the line alpha you draw before you look. To one side a small two-by-two grid marks the two mistakes, a false alarm and a missed effect. Below, a short tree splits a box of tests into true hits and false alarms, labelled a rare effect means many significant results are false. A banner across the top reads what the p value is, and is not."}
The chapter in one picture. Cover the labels and say what the shaded tail is, what the vertical line is and when you draw it, which box of the grid is a false alarm and which a missed effect, and why the tree can end with more false alarms than true hits.
:::

## New terms

| New term | Section |
| --- | --- |
| p value | @sec:what-the-p-value-is |
| significance level | @sec:the-line-you-draw |
| type I error | @sec:two-kinds-of-mistake |
| type II error | @sec:two-kinds-of-mistake |

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $p$ | the probability, with no real effect, of data at least as far from no effect as the data seen | @sec:what-the-p-value-is |
| $\alpha$ | the significance level, the largest p value treated as surprising | @sec:the-line-you-draw |

## Recall

Close the book and answer on paper. The last question goes forward in this volume.

::: check chk:f4-10-recall
1. State in one sentence what a p value is, naming the assumption it is worked out under.
2. Name three things a p value is not.
3. What is the significance level, and why must you set it before you look at the data?
4. Name the two kinds of mistake a test can make, and say in which state of the world each one happens.
5. Why can a significant result be false even when the line held at 0.05?
6. Why do you report the size of the effect and its interval beside the p value? (This chapter, looking ahead to the two-group test of Chapter 11.)
:::
