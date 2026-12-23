---
title: Counting a family
---

The expected number is a long-run average over a huge count. Real crosses often give small families: a pod of seven peas, a litter of six, the four children of one couple. In a small family the counts jump about a great deal. Two parents who are both hybrids expect a quarter of their children to show the recessive form. Yet a family of four such children may have none, one, two, three or all four of that form. Before you can judge whether a count is odd, you must know how much a small count is supposed to jump. The law that says so is the binomial distribution.

Set up the family carefully. There are $n$ offspring. Each one, on its own, shows a given form with the same chance $p$, and the offspring are independent of one another, as separate seeds are. Count how many of the $n$ show that form; call it $k$. The question is the chance of each value of $k$, from 0 up to $n$. The product rule gives the chance of one particular family, and the sum rule gathers the families that share the same $k$.

Take the chance that all $n$ offspring show the form. Each shows it with chance $p$, the offspring are independent, so by the product rule the chance of all of them is $p^n$. The chance that none shows it is $(1-p)^n$ in the same way. For a value of $k$ in between, each such family has chance $p^k (1-p)^{n-k}$. But there are several different families with exactly $k$ of the form, one for each choice of which $k$ of the $n$ offspring show it. The number of those choices is the binomial coefficient $\binom{n}{k}$. Adding them by the sum rule gives the law.

::: definition def:binomial-distribution (The binomial distribution)
The **binomial distribution** gives the chance of counting exactly $k$ successes in $n$ independent tries, when each try succeeds with the same chance $p$:
$$ P(k) = \binom{n}{k}\, p^{k} (1-p)^{n-k}, \qquad \binom{n}{k} = \frac{n!}{k!\,(n-k)!}. $$
Here $\binom{n}{k}$ is the number of ways to choose which $k$ of the $n$ tries succeed. The chances $P(0), P(1), \dots, P(n)$ add to 1. The mean count is $np$.
:::

The mean count $np$ is the expected number of @sec:expected-numbers, seen again for a family of fixed size: in a family of $n$, you expect $np$ of the form on average. The distribution adds what the mean hides, which is how widely a real family strays from $np$. @fig:g1-03-binomial draws the distribution for eight offspring of a three-to-one cross, where $p = 1/4$. The single most likely count is two, the mean is $8 \times 1/4 = 2$, yet counts of one and three are almost as common, and even zero or four happen often. The spread, not the single peak, is the point.

::: figure fig:g1-03-binomial {fig=g1-03-binomial width=0.85 alt="A bar chart of the binomial distribution for eight offspring, each wrinkled with chance one quarter. The horizontal axis is the number of wrinkled offspring, from 0 to 8. The bars rise to a peak at 2, which reaches about 0.31, with 1 and 3 almost as tall at about 0.27 and 0.21, then fall away: 0 at about 0.10, 4 at about 0.09, 5 at about 0.02, and 6, 7 and 8 too small to see. A dashed line marks the mean at 2. A note reads the mean is 2, but a real family of eight is often far from 2."}
The binomial distribution for $n = 8$ and $p = 1/4$, a family of eight from a three-to-one cross. The mean is two wrinkled offspring, but a count of one or three is nearly as likely, and zero or four is common. A small family tells you little on its own; this spread is why.
:::

::: example ex:g1-03-all-round (A pod with no wrinkled seed)
A selfed hybrid bears a pod of five seeds. What is the chance that all five are round, when the chance of round is $p = 3/4$?

All five round is the case $k = 5$ of five tries, so by the product rule, or by the binomial law with $\binom{5}{5} = 1$,
$$ \left(\tfrac{3}{4}\right)^{5} = \frac{243}{1024} = 0.24. $$
So about one pod of five in four has no wrinkled seed at all, even though wrinkled seeds are common over the whole plant. A grower who opened one such pod and saw no wrinkled seed would have no reason to doubt the three-to-one ratio.
:::

::: example ex:g1-03-one-wrinkled (Exactly one wrinkled seed in four)
A pod holds four seeds from a selfed hybrid, where wrinkled has chance $p = 1/4$. What is the chance of exactly one wrinkled seed?

Here $n = 4$ and $k = 1$, and $\binom{4}{1} = 4$ ways to pick which seed is the wrinkled one:
$$ \binom{4}{1}\left(\tfrac{1}{4}\right)^{1}\left(\tfrac{3}{4}\right)^{3} = 4 \times \tfrac{1}{4} \times \tfrac{27}{64} = \frac{27}{64} = 0.42. $$
So about 42 pods in a hundred hold exactly one wrinkled seed, more than any other single count, yet still fewer than half. The expected number here is $np = 4 \times 1/4 = 1$, and one is indeed the most likely count, but it is far from certain.
:::

The lesson carries into the rest of the chapter. A ratio is a statement about the long run. Any one small family is a poor test of it, because the binomial spread is wide when $n$ is small. To test a ratio you want a large count, where the spread, measured as a share of the total, shrinks. The chi-square test of the next section is for exactly that: a single large count, weighed against the ratio it should obey.

::: check chk:g1-03-why-spread
Two parents are both hybrids, so a quarter of their children are expected to show the recessive form. In a family of four, why is it wrong to expect to see exactly one such child? Use the binomial distribution in your answer.
:::

::: check chk:g1-03-mean-np
A family has six offspring from a three-to-one cross. What is the mean number of the recessive form, and how do you get it from $n$ and $p$?
:::

::: check chk:g1-03-large-n
Why is a large count a better test of a ratio than a small family, even though both obey the same binomial law? Think about the spread as a share of the total.
:::
