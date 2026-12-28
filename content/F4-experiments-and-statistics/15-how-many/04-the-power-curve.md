---
title: The power curve
---

Hold the effect size and the significance level still, and the one relation of the last section becomes a plain curve: the power against the sample size. It is the most useful single picture in the planning of a study, because it shows how the chance of success climbs as you add units, and where adding more stops being worth the cost.

@fig:f4-15-power-curve draws the curve for the fish feed, where the effect size is the $\delta$ of 0.5 you worked out and the level is the usual five in a hundred. Read it from the left. With only a few fish in each group the power sits low, not far above the false alarm rate, so the study would miss the real effect most of the time. As the group grows the power climbs steeply, because each extra unit narrows the two curves and pulls more of the effect curve past the line. Then the climb eases: past a point the curve flattens toward one, so the last units bought add little. The curve crosses the common target of 0.80 at a group of about sixty-four fish, which the next section works out from the numbers.

::: figure fig:f4-15-power-curve {fig=f4-15-power-curve width=0.9 alt="A curve on axes. The horizontal axis is the number of units in each group, from zero to one hundred and thirty. The vertical axis is the power, from zero to one. The curve starts low at small groups, climbs steeply from the start, then bends over and flattens as it nears one on the right. A dashed horizontal line marks a power of 0.80, and a dashed vertical line drops from where the curve meets it to a group of 64, with a point at the crossing. A note reads effect size 0.5."}
The power of a two-group test against the number in each group, for an effect size of 0.5 at the five in a hundred level. The curve climbs fast at first, then flattens. It reaches the target power of 0.80 at a group of about 64. Below that the study falls short of its target, and below a group of about 30 it is more likely than not to miss the effect, even though the effect is real.
:::

The shape of the curve carries the warning of the chapter. A study with too few units sits in the low part on the left, where the power is small. Such a study is underpowered, which means it has a poor chance of finding the effect even when the effect is truly there. The effort spent on an underpowered study is largely wasted: the animals, the weeks and the money go in, and the study comes out unable to answer its own question. A not-significant result from an underpowered study tells you almost nothing, because the study would probably have stayed quiet whether or not the effect was real.

::: example ex:f4-15-underpowered (A study too small to decide)
Suppose the fish study runs with five fish in each group against the $\delta$ of 0.5. Reading the curve at a group of five, the power is only about 0.1, so even though the feed truly works, the study finds the effect about one time in ten. Nine times in ten it reports no significant difference. That not-significant result is not evidence that the feed fails; it is the expected outcome of a study that never had the power to find the effect. The right move is to work out the sample size before running the study, not to run a small one and puzzle over its silence.
:::

There is a second, quieter cost. Among the few underpowered studies that do reach significance, the effect they report is often larger than the truth, because only an unusually wide gap could clear the bar in a small and noisy study. So a literature built from underpowered studies holds both too many misses and, among its hits, effects that are too big. Planning for adequate power guards against both.

::: check chk:f4-15-read-curve
Using @fig:f4-15-power-curve, read off roughly the power at a group of 20 and at a group of 100. Say in one sentence why the jump in power from 20 to 40 is larger than the jump from 100 to 120.
:::

The power curve shows the answer without giving the number. To get the number, the group of about sixty-four, you solve the one relation for the sample size, which is the last step of the chapter.
