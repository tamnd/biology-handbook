---
title: When an outbreak can grow
---

Run the same school again, with one change. The illness has been there before, two years ago, and 600 of the 1,000 people are safe from it. Ten people come back from a holiday with it. On the first day $0.5 \times 390 \times 10/1000 = 1.95$ people fall ill, and 2.5 get well. So the next day there are fewer ill people, and the day after fewer still. When it is over, 29 more people have been ill. No outbreak comes.

Nothing about the germ has changed. What has? Look at one ill person.

## One person's account

An ill person makes $\beta S/N$ new cases each day, and is ill for $1/\gamma$ days on average, here four. So over the whole illness this person makes

$$ \beta \frac{S}{N} \times \frac{1}{\gamma} = \frac{\beta}{\gamma} \cdot \frac{S}{N} $$

new cases. If that is more than one, each ill person leaves more than one behind, and the number of ill people grows. If it is less than one, it shrinks.

The first factor is the number of cases that one case makes when nearly everybody can still catch the disease. It is the [[basic-reproduction-number>]], $R_0 = \beta/\gamma$. You say "R nought". It has nothing to do with the box $R$. In our school it is $0.5/0.25 = 2$, with no unit, because the days cancel. The number has a long history, which began with the counting of births and not with germs [@heesterbeek2002].

::: derivation der:f5-10-threshold (The threshold from the equation) {lean="none: a sign rule for one equation of a model; the statement for Lean is prop:f5-10-final-size"}
Take $I$ out of the two terms of the middle equation:

$$ \frac{\mathrm{d}I}{\mathrm{d}t} = \Bigl( \beta \frac{S}{N} - \gamma \Bigr) I. $$

$I$ is above 0 as long as anybody is ill. So the sign of the change is the sign of the bracket. The bracket is above 0 when $\beta S/N > \gamma$. Multiply both sides by $N$ and divide by $\beta$, both above 0:

$$ S > \frac{\gamma}{\beta} N = \frac{N}{R_0}. $$

*Units.* $R_0$ has none, so $N/R_0$ counts people, as it must. *Special case.* If $R_0$ is 1 or less, $N/R_0$ is at least $N$, and $S$ can never be above it: no outbreak grows.
:::

::: definition def:f5-10-threshold (Epidemic threshold) {lean="none: a definition; the inequality is derived in the block above"}
The **epidemic threshold** of the model is the number of susceptible people $N/R_0$. Above it the number of ill people grows; below it the number falls.
:::

For the school the threshold is $1000/2 = 500$. With 990 susceptible people an outbreak grows. With 390 it dies away. Read @fig:f5-10-threshold as an account with a gain and a loss.

::: figure fig:f5-10-threshold {fig=f5-10-threshold width=1 alt="Panel a: number ill against days. From 1,000 people with 990 susceptible the solid curve rises from 10 to a peak of 158 on day 17.5 and falls. With 390 susceptible the dashed curve falls from 10 from the first day. Panel b: rates for each ill person per day against the number of susceptible people from 0 to 1,000. New cases rise as a straight line from 0 to 0.5. Recoveries are a level line at 0.25. The lines cross at 500, the threshold. Left of it is named shrinks and right of it grows."}
The same germ in the same school. (a) With 990 susceptible people there is an outbreak, with 390 there is none. (b) The account of one ill person per day. New cases depend on $S$ and recovery does not, so the lines cross at one place: the threshold.
:::

This is the discovery of 1927. William Ogilvy Kermack was a chemist in Edinburgh. On 2 June 1924 an explosion in the laboratory threw caustic alkali into Kermack's eyes and left them blind [@mactutorkermack]. From then on others read the journals to them, and Kermack turned to theory. Anderson Gray McKendrick, the head of the laboratory, was a doctor who had done research in India for years and had directed the Pasteur Institute at Kasauli [@mactutormckendrick]. Together they asked whether an outbreak needs a crowd of a certain density. Their answer fills one line: "No epidemic can occur if the population density is below this threshold value." [@mactutorepidemics]

## How fast does it start?

At the start $S$ is close to $N$, so the bracket is close to $\beta - \gamma$. Then $I$ grows by the same share each day. That is [[exponential-growth>]], and it has a [[doubling-time]].

::: example ex:f5-10-doubling (The first days of the school)
The rate at the start is $\beta - \gamma = \qty{0.5}{d^{-1}} - \qty{0.25}{d^{-1}} = \qty{0.25}{d^{-1}}$. The doubling time is

$$ \frac{\ln 2}{\beta - \gamma} = \frac{0.693}{\qty{0.25}{d^{-1}}} = \qty{2.8}{d}. $$

*Check.* From day 0 to day 5 the table grows by a factor of 2.9, and the formula gives $e^{0.25 \times 5} = 3.5$. The table is slower, because its steps are coarse and $S$ has begun to shrink.
:::

So $R_0$ is not a speed. Halve both $\beta$ and $\gamma$, and $R_0$ is still 2, but every doubling takes twice as long. $R_0$ says *how many*, and the rate $\beta - \gamma$ says *how fast*.

::: check chk:f5-10-which-grows
In a village of 600 people a disease has $\beta = \qty{0.3}{d^{-1}}$ and $\gamma = \qty{0.1}{d^{-1}}$. What is the threshold? Does the number of ill people grow when 250 people are susceptible? When 150 are?
:::

::: check chk:f5-10-two-ways
Name two things that can change in a school, without any change in the germ, that would take $R_0$ below 1. Say which rate each of them changes.
:::
