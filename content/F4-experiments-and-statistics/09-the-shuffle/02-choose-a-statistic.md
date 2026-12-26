---
title: Choose a statistic
---

To compare every deal of the labels, you need one number that stands for how far apart the two groups are. A deal gives you two groups of three roots; the number must boil that down to a single value, the same way for every deal, so that the deals can be lined up and counted. A number worked out from the data to stand for one feature of it is a test statistic. The whole test turns on the one you pick, so pick it to match the question.

::: definition def:f4-09-test-statistic (Test statistic)
A test statistic is a single number worked out from the data to stand for the feature a test is about. For a two-group comparison the difference of the group means is a natural choice: it is in the units of the measurement, it is positive when one group leads and negative when the other does, and it is worked out the same way for the real data and for every shuffle of the labels.
:::

The question is whether the treated roots are longer than the control roots. The plainest number for that is the difference of the group means: the treated mean take away the control mean. It is in the units of the measurement, millimetres here, so you can read it as a length. It is positive when the treated group leads and negative when the control group leads. And it is the number the eye already reaches for when it looks at @fig:f4-09-the-statistic, where the two group means sit as two levels and the statistic is the gap between them.

::: figure fig:f4-09-the-statistic {fig=f4-09-the-statistic width=0.85 alt="One panel of the six root lengths on a scale from ten to twenty-eight millimetres. The three control roots, 11, 14 and 17, are open circles low on the scale; the three treated roots, 20, 23 and 26, are filled circles high on the scale. A short horizontal line runs across the control group at its mean of fourteen and another across the treated group at its mean of twenty-three. A bracket on the right spans the two mean lines and is labelled difference of means, nine millimetres. The statistic is the distance between the two levels."}
The test statistic for the measured data. The control mean sits at fourteen millimetres and the treated mean at twenty-three. The difference of the means is the distance between the two levels, nine millimetres, and the treated group leads, so the statistic is positive.
:::

Work it out for the data you measured. The control roots are 11, 14 and 17 millimetres, which add to 42, so the control mean is 14 millimetres. The treated roots are 20, 23 and 26, which add to 69, so the treated mean is 23 millimetres. The difference of the means is 23 take away 14, which is 9 millimetres. This one number, 9 millimetres, is the result of the experiment boiled down to the thing you want to test. Call it the observed statistic, to set it apart from the values the shuffles will give.

::: check chk:f4-09-compute-stat
A second tray gives control roots of 10, 12 and 14 millimetres and treated roots of 15, 18 and 21 millimetres. Work out the difference of the group means, treated take away control, and say whether the statistic is positive or negative.
:::

The difference of means is not the only statistic you could pick. You could use the difference of the medians, which a far value cannot drag, or you could divide the difference of means by a measure of spread to get a number with no units, the kind that Chapter 11 will build into the t statistic. The permutation test works with any of them, because it never asks what curve the statistic follows. It only lists the statistic over the shuffles and counts. That freedom is part of why the test is worth learning first: you choose the number that fits the question, and the machinery does not care which you chose.

One point of care sets up the next section. The observed statistic, 9 millimetres, means nothing on its own. A gap of 9 millimetres might be wide or narrow; you cannot tell until you know what gaps the split throws up by chance. A tall person is tall only against the heights of other people, and a gap of 9 millimetres is wide only against the gaps of the other deals. So the statistic is half the job. The other half is the list of values it takes under every shuffle of the labels, and that list is what the next section builds.
