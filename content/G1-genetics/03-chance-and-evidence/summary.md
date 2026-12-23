---
title: Summary
---

::: figure fig:g1-03-summary {fig=g1-03-summary width=0.95 alt="Two panels on the one idea of this chapter. The left panel, headed a count is never exact, shows a short bar for a counted class sitting a little above a dashed line marked expected, with a two-headed arrow between them labelled chance jitter. The right panel, headed turn the gap into a number, shows the chi-square formula sum of O minus E squared over E feeding an arrow into a chi-square curve; a vertical line cuts the tail at the critical value, and a tick below the line reads fit, a cross above it reads reject. A line of text below both panels reads: a count fits a ratio when its chi-square stays below the critical value for its degrees of freedom."}
:::

A theory predicts a ratio, but a real count never lands on it exactly. Chance moves each count. The whole work of this chapter is to decide when a gap between a count and a ratio is ordinary jitter, and when it is too large to blame on chance (@sec:when-does-a-count-fit).

Two rules of chance build the probability a cross needs (@def:product-rule, @def:sum-rule). The [product rule]{.idx} multiplies the chances of independent events that must all happen; the [sum rule]{.idx} adds the chances of exclusive events, either of which will do. Together they rebuild the three-to-one ratio from the single one-in-two draws that make each seed, and reach across independent genes to give the 9 : 3 : 3 : 1 pattern (@sec:two-rules-of-chance). The idea of a probability itself comes from Math 3.0, Volume S21.

A ratio becomes testable once you turn it into expected numbers (@def:expected-number). The expected number of a class is the total times the fraction the ratio gives that class, $E = N \times p$. It is almost never a whole number, because it is a long-run average, not a count you must see (@sec:expected-numbers).

A small family is a poor test of a ratio, because the binomial distribution spreads its count widely (@def:binomial-distribution). The chance of $k$ of a form in a family of $n$ is $\binom{n}{k} p^{k}(1-p)^{n-k}$, with mean $np$. The spread, measured as a share of the total, shrinks as the count grows, which is why a large count tests a ratio with more force (@sec:counting-a-family).

The chi-square test weighs a whole count against a ratio (@def:null-hypothesis, @def:goodness-of-fit). State the null hypothesis, that the offspring follow the ratio and every gap is chance. Compute $\chi^{2} = \sum (O - E)^{2}/E$, and find the degrees of freedom, one fewer than the number of classes (@def:degrees-of-freedom). Then compare the chi-square with the critical value that chance exceeds only once in twenty. Mendel's round and wrinkled seeds give a chi-square of 0.26 on one degree of freedom, far below 3.84, so the count fits. His four-class cross gives 0.47 on three degrees of freedom, far below 7.81, so that count fits too (@sec:when-does-a-count-fit, @sec:degrees-of-freedom-and-a-critical-value). A count that passes is not proved; it is only not rejected.

A fit can be too good as well as too poor (@sec:fishers-claim). A true ratio gives a chi-square near its degrees of freedom, not near zero, so honest counts should scatter around a ratio, not converge on it. In 1936 Fisher showed that Mendel's counts, taken together, hug their ratios more tightly than chance allows, a fit as close as this arising about 7 times in 100,000 [@fisher1936]. The statistical fact is agreed; its cause, whether bias in scoring doubtful plants, a helper who knew the figures, or selective reporting, is still debated, because the original records are lost [@franklin2008]. Mendel's ratios were right. The lasting lesson is that good evidence fits a theory but should not fit too well.

Chance acts at every scale of a cross, and a count means different things at each. One seed carries no ratio, and a small family only a noisy hint. A large experiment makes a testable claim, and a body of experiments checks the counting itself (@sec:chance-and-evidence-across-scales). Watch too for the errors the test invites: expecting an exact ratio, reading rejection as proof, or reading the chi-square number as the chance that the ratio is true (@sec:chance-and-evidence-wrong-ideas).

## New terms

| Term | Section |
| --- | --- |
| product rule | @sec:two-rules-of-chance |
| sum rule | @sec:two-rules-of-chance |
| expected number | @sec:expected-numbers |
| binomial distribution | @sec:counting-a-family |
| null hypothesis | @sec:when-does-a-count-fit |
| goodness of fit | @sec:when-does-a-count-fit |
| degrees of freedom | @sec:degrees-of-freedom-and-a-critical-value |

## Recall

::: check chk:g1-03-recall
1. State the product rule and the sum rule, and say which one you use for an outcome that needs two independent things to happen together.
2. A cross is expected to give a 9 : 3 : 3 : 1 ratio among 320 offspring. Work out the four expected numbers.
3. Why is an expected number such as 34.75 left as a fraction rather than rounded to a whole count?
4. Write the binomial chance of exactly $k$ of a form in a family of $n$, and give the mean count.
5. State in one sentence the null hypothesis for a test of a three-to-one cross.
6. Write the chi-square formula, and say in words what the squaring and the division by $E$ each do.
7. How do you find the degrees of freedom of a goodness-of-fit test, and what are they for a four-class cross?
8. A chi-square of 9.1 is found on three degrees of freedom. Using the critical value 7.81, give the verdict.
9. Where does the three-to-one ratio of a monohybrid cross come from? (Chapter 2, Th27.)
10. Which cell division gives each sex cell one member of each pair of factors, and in which volume did you meet it? (Volume C1.)
:::
