---
title: A sample-size calculation
---

Now put the pieces together and work out a number. The task is the common one: a comparison of two groups, a control and a treatment, with the significance level and the target power fixed by convention and the effect size set by the biology. You solve the one relation for the sample size, the number in each group.

For the usual choices, a significance level of five in a hundred, two-sided, and a target power of 0.80, the full relation collapses to a short rule that is good enough for planning. The number you need in each group is about sixteen divided by the square of the effect size.

::: definition def:f4-15-rule-of-sixteen (A rule for the two-group sample size)
For a two-group comparison at the five in a hundred level, two-sided, with a target power of 0.80, the number of units needed in each group is about
$$ n = \frac{16}{\delta^2}, $$
where $\delta$ is the effect size, the difference worth detecting in units of the spread. The 16 stands in for the significance level and the target power together; a higher target power, or a stricter level, would raise it. The rule assumes roughly normal measurements and two groups of equal size [@lehr1992; @cohen1988].
:::

The rule says in one line what the power curve said in a picture: the sample size grows as the square of one over the effect size, so halving the effect you want to catch costs four times the units. Small effects are expensive. That is why naming the smallest effect worth finding, and no smaller, is the first and most important step of planning.

::: example ex:f4-15-the-calculation (How many fish for the feed trial?)
Plan the fish feed trial. The smallest lift in mean mass worth the cost of the feed is \qty{2}{g}, and past records put the standard deviation of fish mass at \qty{4}{g}, so the effect size worth detecting is $\delta = 0.5$. At the five in a hundred level with a target power of 0.80, the rule gives
$$ n = \frac{16}{\delta^2} = \frac{16}{0.25} = 64 $$
fish in each group, so 128 fish in all. This is the group of about sixty-four that the power curve of the last section crossed the target at. If some fish are likely to die or be lost before the end, you raise the count to allow for it. For a one in ten loss you divide by the share that stays, $64 / 0.9 = 71.1$, and round up to 72 in each group.
:::

The steps are worth stating on their own, because they are the same for any two-group study. First, fix the significance level, almost always five in a hundred. Second, choose a target power, commonly 0.80, higher when a miss would be costly. Third, name the smallest difference worth detecting and the spread you expect, from past data or a pilot study, and divide to get the effect size. Fourth, put the effect size into the rule, or into software or a table, to get the number in each group. Fifth, round up and add a margin for units lost along the way.

::: example ex:f4-15-smaller-effect (The price of a smaller effect)
Suppose the trial must catch a lift of only \qty{1}{g} against the same \qty{4}{g} spread, so $\delta = 0.25$. The rule now gives
$$ n = \frac{16}{\delta^2} = \frac{16}{0.0625} = 256 $$
fish in each group, four times as many as for the \qty{2}{g} effect. Cutting the effect worth detecting in half multiplied the cost by four, the square law at work. A study that cannot gather 256 fish in each group must either accept that it can detect only larger effects, or not run.
:::

A word on what the rule leaves out. It is built for two equal groups of roughly normal measurements compared with a t test. Other designs, such as a comparison of proportions from Chapter 12, a paired study from Chapter 11, or the many groups of Chapter 13, have their own formulas, and software or the tables of Cohen handle them [@cohen1988]. The spread you put in is itself a guess, so a pilot study or a published value makes the plan honest. For all that, the one idea holds across every design: decide the effect worth finding and the power you need before the study, and let them set its size.

::: check chk:f4-15-recompute
A plant trial compares a control and a treatment and sets the smallest worthwhile effect at a third of a standard deviation, so $\delta$ is about 0.33. Using the rule of sixteen, work out roughly how many plants are needed in each group for a power of 0.80 at the five in a hundred level.
:::

This closes the chapter. You can now say what power is, measure an effect against its spread, see the four quantities lock together, read the power curve, and work out how large a two-group study must be. The next chapter turns to the honest report, where you say what you planned, including this sample size, before you looked at the data.
