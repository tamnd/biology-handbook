---
title: The same factor each year
---

One crane of the flock has a certain chance to be lost before the next winter, and a certain mean number of young. Suppose that these two numbers stay the same from year to year. What follows?

Take $N_t$ out of each term of @eq:f5-02-books:
$$ N_{t+1} = N_t - d N_t + b N_t = (1 - d + b) N_t. $$

The bracket is one number. Call it lambda:
$$ N_{t+1} = \lambda N_t, \qquad \lambda = 1 + b - d. $$ {#eq:f5-02-same-factor}

If the young replace the lost birds exactly, $b = d$ and $\lambda = 1$, and the flock stays as it is. Above 1 it grows, and below 1 it shrinks.

::: example ex:f5-02-crane-factor (The factor of five crane years)
Add up the counts of the five winters from 1996 to 2000: $160 + 182 + 183 + 188 + 180 = 893$ birds that lived through a step. They lost $73$ and gained $89$. So per head $d = 73/893 = 0.082$ and $b = 89/893 = 0.100$, and
$$ \lambda = 1 + 0.100 - 0.082 = 1.018. $$
:::

Now run the rule with a calculator. Start with 160 and multiply by 1.018 again and again.

| Winter | 1996 | 1997 | 1998 | 1999 | 2000 | 2001 | 2002 | 2003 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Rule | 160 | 162.9 | 165.8 | 168.8 | 171.8 | 174.9 | 178.1 | 181.3 |
| Count | 160 | 182 | 183 | 188 | 180 | 176 | 185 | 194 |

Up to 2001 the rule ends near the count, 174.9 against 176. That is no success, because $\lambda$ was made from these years. The next two years are a small test. The rule says 181 for 2003, and there were 194.

The rule also gives 162.9 birds, which do not exist. Read $N_t$ as the mean of many flocks with the same chances. Chapter 12, Small numbers, is about the luck of single birds.

## Many steps at once

::: derivation der:f5-02-many-steps (The count after t steps) {lean="none: a short induction that the text does in full"}
After one step the count is $\lambda N_0$, after two steps $\lambda^2 N_0$. Say that after $t$ steps it is $N_t = \lambda^t N_0$. This holds for $t = 0$, because $\lambda^0 = 1$. One more step gives
$$ N_{t+1} = \lambda N_t = \lambda \times \lambda^t N_0 = \lambda^{t+1} N_0. $$
So if it holds for one $t$, it holds for the next. It holds for 0, so it holds for each later step.
:::

This is [[geometric-increase>]]: equal steps of time, equal factors.

On a logarithmic axis such growth is a straight line. @fig:f5-02-crane-line shows all 66 winters in this way.

::: figure fig:f5-02-crane-line {fig=f5-02-crane-line width=1 alt="Winters from 1938 to 2025 on the horizontal axis and birds on a logarithmic vertical axis from 10 to 1,000. Sixty-six dots scatter about a straight line from 16 birds in 1941, marked times 1.041 each year. After 2003 the line is dashed and reaches 470 in 2025. An open square with a bar marks the later survey, 540 birds."}
The counts of 66 winters on a logarithmic axis. The solid line is the rule with the factor 1.041 from the 16 birds of 1941. The dashed part is a forecast that uses nothing after 2003. The square is the estimate for the winter of 2025, made with another method, with its interval of 95 percent. Data from [@cwsfws2005; @fwscranes2026].
:::

::: example ex:f5-02-sixty-two-winters (One factor for 62 winters)
From 1941 to 2003 the flock went from $N_0 = 16$ to $194$ birds in $t = 62$ steps. If the factor were the same in each year, then $\lambda^{62} = 194/16 = 12.1$ (rounded). Take the root:
$$ \lambda = \left(\frac{194}{16}\right)^{1/62} = 1.041. $$
The time to double is $\ln 2 / \ln 1.041 = 17$ years, rounded.
:::

The dots lie near the line for 62 years. But the factor of a single year ran from 0.62 to 1.33. So the rule describes the long run, and it does not foretell a single year.

The forecast has a test too. With 194 birds in 2003 and the factor 1.041, the rule says 470 birds for 2025, which is $194 \times 1.041^{22}$. In the winter of 2025 a survey from an aircraft gave 540, with an interval of 95 percent from 483 to 609 [@fwscranes2026]. The forecast lies a little below that interval. But the survey adds an estimate of birds that nobody saw, so part of the gap can come from the method.

The factor cannot stay fixed for ever. At 1.041 a year the flock would pass a million birds in about 190 years.

::: check chk:f5-02-which-lambda
Three flocks have $\lambda = 0.9$, $\lambda = 1$ and $\lambda = 1.1$, and each starts with 100 birds. Give the count of each after two years.
:::
