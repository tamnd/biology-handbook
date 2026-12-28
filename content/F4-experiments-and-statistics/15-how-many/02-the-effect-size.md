---
title: The effect size
---

The last section said that power is always power against an effect of a stated size. So before you can work out power, you must say how large an effect you are hunting. A raw difference on its own will not do. A feed that lifts mean fish mass by \qty{2}{g} is easy to catch if fish of one group scatter by half a gram, and hard to catch if they scatter by ten grams, because the scatter is the noise against which the difference must stand out. The size that matters for power is the difference measured against the spread.

Picture two pairs of groups. In the first pair the two means sit \qty{2}{g} apart and the fish within a group scatter by about \qty{1}{g}; the gap is twice the spread, and it stands out at a glance. In the second pair the same \qty{2}{g} gap sits among fish that scatter by about \qty{8}{g}; now the gap is a quarter of the spread and is lost in the noise. The raw gap is the same \qty{2}{g} in both. What changed is the gap in units of the spread, and that is the quantity power depends on.

::: definition def:f4-15-effect-size (The effect size)
The **effect size** of a comparison is the true difference between the group means expressed in units of the spread of the measurements,
$$ \delta = \frac{\text{difference between the group means}}{\text{standard deviation of the measurements}}. $$
It is a pure number with no units, because the units of the difference cancel the units of the spread. A $\delta$ of 1 means the two means sit one standard deviation apart; a $\delta$ of 0.2 means they sit a fifth of a standard deviation apart, buried in the spread. The standard deviation is the one within a group, not the spread of all the measurements taken as one set, because the gap between the groups would widen that.
:::

Because the effect size carries no units, it lets you compare the reach of studies that measured different things. A study of fish mass in grams and a study of root length in millimetres can both report a $\delta$ of 0.5, and that shared number says the two effects are equally hard to detect against their own noise. It is the same trick that made the F statistic of Chapter 13 a pure ratio and the t statistic of Chapter 11 a signal over noise: dividing by a measure of the spread turns a difference in raw units into a difference you can judge.

::: example ex:f4-15-work-out-d (The effect size of the fish feed)
The control fish have a mean mass of \qty{40}{g} and the feed is expected to lift the mean to \qty{42}{g}, a difference of \qty{2}{g}. The fish of one group scatter with a standard deviation of \qty{4}{g}. The effect size is
$$ \delta = \frac{\qty{2}{g}}{\qty{4}{g}} = 0.5, $$
so the feed moves the mean by half a standard deviation. That is a middling effect: large enough to matter for a fish farm, small enough that a careless study would miss it.
:::

How large an effect should you set out to detect? The honest answer comes from the biology, not from a table. You choose the smallest difference that would change what you do: the smallest lift in yield worth the cost of the feed, the smallest fall in blood pressure worth a side effect. That smallest worthwhile difference, divided by the spread you expect, is the effect size to plan for. As a rough guide, many fields call a $\delta$ near 0.2 small, near 0.5 medium and near 0.8 large [@cohen1988], but these are conventions and not laws, and a small effect can matter more than a large one when the stakes are high.

::: check chk:f4-15-standardise
A drug lowers mean resting heart rate by 4 beats a minute, and resting heart rate in the group scatters with a standard deviation of 8 beats a minute. Work out the effect size. Is it small, medium or large by the rough guide above?
:::

You now have the two things power needs: a target, the effect size, and the notion of power itself. The next section adds the level and the sample size and shows that the four lock together, so that fixing any three fixes the fourth.
