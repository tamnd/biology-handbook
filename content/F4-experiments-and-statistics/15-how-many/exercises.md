---
title: Exercises
---

One star means a short problem, and three stars mean a small project. For each one, ask: which of the four quantities am I given, which am I solving for, and what effect size is in play?

::: exercise exr:f4-15-power-to-beta {level=1 kind=computation}
The power of a test is the chance of catching a real effect, and $\beta$ is the chance of missing it.

1. A study has a power of 0.80 against its target effect. What is $\beta$?
2. A study has a power of 0.50. What is $\beta$, and what does that say about its chance of a miss?
3. A study has $\beta = 0.35$. What is its power?
:::

::: exercise exr:f4-15-standardise {level=1 kind=computation}
The effect size is the difference between the means divided by the standard deviation.

1. A difference of \qty{6}{g} against a standard deviation of \qty{12}{g}. Give the effect size.
2. A difference of \qty{3}{mm} against a standard deviation of \qty{2}{mm}. Give the effect size.
3. Which of the two effects is harder to detect, and why?
:::

::: exercise exr:f4-15-rule-of-16 {level=1 kind=computation}
For a two-group comparison at the five in a hundred level with a target power of 0.80, the number in each group is about $n = 16 / \delta^2$.

1. Work out $n$ for an effect size of 0.8.
2. Work out $n$ for an effect size of 0.4.
3. Work out $n$ for an effect size of 0.2.
:::

::: exercise exr:f4-15-why-standardise {level=1 kind=context}
A colleague says a treatment that shifts a mean by 5 units is always easier to detect than one that shifts it by 2 units, in studies of the same size.

1. Say why this is not always true.
2. Say what else you would need to know about each study before you could say which effect is easier to detect.
3. Name the quantity that settles the question.
:::

::: exercise exr:f4-15-direction {level=1 kind=context}
The power of a test moves with the effect size, the sample size and the significance level.

1. The sample size is doubled, the rest held still. Does the power rise or fall?
2. The significance level is made stricter, from five in a hundred to one in a hundred, the rest held still. Does the power rise or fall?
3. The true effect turns out to be larger than planned. Does the power rise or fall?
:::

::: exercise exr:f4-15-read-curve {level=1 kind=data}
Use the power curve of @fig:f4-15-power-curve, drawn for an effect size of 0.5 at the five in a hundred level.

1. Read off roughly the power at a group of 10.
2. Read off roughly the group size needed for a power of 0.80.
3. Say why the curve flattens as the group grows.
:::

::: exercise exr:f4-15-plan-two-group {level=2 kind=computation}
You plan a two-group trial at the five in a hundred level with a target power of 0.80. The smallest worthwhile difference is \qty{3}{g} and the spread is a standard deviation of \qty{6}{g}.

1. Work out the effect size.
2. Use the rule of sixteen to find the number needed in each group.
3. Give the total number of units. Then suppose that one unit in ten will be lost before the end: work out how many to start with in each group, and give the new total.
:::

::: exercise exr:f4-15-square-law {level=2 kind=computation}
The sample size for a two-group comparison grows as the square of one over the effect size.

1. An effect size of 0.5 needs 64 in each group. How many does an effect size of 0.25 need?
2. How many does an effect size of 1.0 need?
3. State in one sentence the rule that ties the sample size to the effect size.
:::

::: exercise exr:f4-15-solve-for-delta {level=2 kind=computation}
A laboratory can afford only 25 units in each group and will run at the five in a hundred level with a target power of 0.80. Rearranging the rule of sixteen, the smallest effect size it can detect is $\delta = \sqrt{16 / n}$.

1. Work out the smallest effect size the laboratory can detect with 25 in each group.
2. Work out the smallest effect size with 100 in each group.
3. Say what the laboratory should do if the effect it cares about is smaller than the value from part 1.
:::

::: exercise exr:f4-15-interpret-null {level=2 kind=context}
A paper reports a trial of a drug on 6 patients in each group that found no significant difference, and concludes the drug does not work.

1. Name the mistake in the conclusion.
2. Explain why a not-significant result from so small a trial is weak evidence of no effect.
3. Say what the authors should have reported alongside the p value to let a reader judge the result.
:::

::: exercise exr:f4-15-target-power {level=2 kind=context}
A common target power is 0.80, but some studies aim for 0.90 or higher.

1. Say what raising the target power from 0.80 to 0.90 does to the number of units needed, in direction.
2. Give a kind of study where a miss is costly enough to justify the higher target and the extra units.
3. Say why no study aims for a power of 1.
:::

::: exercise exr:f4-15-pilot {level=2 kind=context}
The rule of sixteen needs the spread of the measurements, which you do not know before the study.

1. Name two sources you could use to put a number on the spread before the study.
2. Say what happens to the real power if the true spread turns out to be larger than the value you planned with.
3. Say why a small pilot study is a sensible first step before a large trial.
:::

::: exercise exr:f4-15-derive-square {level=3 kind=derivation}
Show why the sample size for a two-group comparison grows as the square of one over the effect size.

1. Starting from $n = 16 / \delta^2$, write how $n$ changes when $\delta$ is multiplied by a factor $c$.
2. Show that halving the effect size multiplies the needed sample by four.
3. Explain in words, using the standard error that falls with the root of the sample, why detecting a smaller effect needs a sharper mean and so more units.
:::

::: exercise exr:f4-15-design-trial {level=3 kind=context}
You are to design a trial of a new feed against a control on the growth of chickens, with the aim of detecting the smallest lift in mean mass worth the cost of the feed.

1. List the four quantities you must settle before the trial, and say how you fix each.
2. Work through the sample size for a worthwhile difference of \qty{40}{g} against a standard deviation of \qty{80}{g}.
3. Say how you would report the power calculation in the plan, and why reporting it before the trial matters.
:::

::: exercise exr:f4-15-critique {level=3 kind=context}
Find a report, a textbook passage or a paper that concludes no effect from a small study without any mention of power.

1. Work out, or estimate from the numbers given, the effect size the study could have detected at a power of 0.80.
2. Say whether the study had a fair chance of finding the effect it looked for.
3. Describe how you would rewrite the conclusion to be honest about what the study could and could not show.
:::

::: exercise exr:f4-15-own-estimate {level=3 kind=estimation}
Pick a two-group comparison you could run yourself: the time for water to drain from two funnel shapes, the height of plants under two light levels, or the mass of seeds from two plots.

1. Name the smallest difference between the groups that would matter to you, and estimate the spread within a group from a few trial measurements.
2. Work out the effect size and use the rule of sixteen to find the number needed in each group.
3. Say whether that number is one you could gather, and if not, what the smallest effect you could detect with the units you can gather would be.
:::
