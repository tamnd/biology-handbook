---
title: A count is not a measurement
---

Sow a tray of seeds and wait. Some come up and some do not. You have no scale to read and no mean to take. What you have is two tallies: the number that germinated and the number that did not. Say 150 of 200 seeds came up. The natural summary is not a mean but a share, the part of the whole that fell in one group. Here the share that germinated is 150 out of 200, which is 0.75, or 75 of every 100 seeds. This share, a count divided by the total it came from, is the summary that fits a count.

::: definition def:f4-12-proportion (A proportion)
A **proportion** is a count in one group divided by the total count across all groups, so it is a share between 0 and 1. For a sample of $n$ units, the sample proportion $\hat{p}$ is the count in the group of interest divided by $n$. It is the count summary that answers "what fraction?", as a mean answers "how much on average?".
:::

A proportion is a guess at a truth you cannot see. The 0.75 of this tray is not the germination rate of the seed lot. It is one sample of 200 from it, and a second tray of 200 from the same lot would give a slightly different share. The proportion carries uncertainty, in the same way the sample mean of Chapter 8 did, and for the same reason: you measured a sample, not the whole. So a proportion on its own is half the report. The other half is how far the sample proportion is likely to sit from the truth.

That spread has a formula, the standard error of a proportion. It plays the part that the standard error of the mean played for measurements, and it is read the same way: it is the likely distance between the sample proportion and the true one.

::: definition def:f4-12-proportion-se (The standard error of a proportion)
For a sample of $n$ independent units with sample proportion $\hat{p}$, the standard error of the proportion is
$$ \mathrm{SE} = \sqrt{\frac{\hat{p}\,(1 - \hat{p})}{n}}. $$
It measures how far the sample proportion is likely to sit from the true proportion. Like the standard error of a mean, it falls as the sample grows, because $n$ is in the bottom.
:::

Read the formula for its shape. The top, $\hat{p}\,(1 - \hat{p})$, is largest when $\hat{p}$ is near one half, where the group is split evenly and a count is at its most uncertain, and it shrinks towards zero as the share nears 0 or 1, where almost every unit falls the same way and there is little left to vary. The bottom, $n$, grows with the sample, so a larger sample gives a tighter hold on the share, and the fall goes with the square root of $n$, as it did for the mean. A share from 20 units is a loose guess; the same share from 2000 units is a firm one.

::: example ex:f4-12-germination (The germination rate and its spread)
Of $n = 200$ seeds, 150 germinated, so the sample proportion is $\hat{p} = 150 / 200 = 0.75$. The standard error is
$$ \mathrm{SE} = \sqrt{\frac{0.75 \times 0.25}{200}} = \sqrt{0.0009375} = 0.031. $$
A rough 95 percent interval reaches about two standard errors each way, $0.75 \pm 2 \times 0.031$, from 0.69 to 0.81. So the true germination rate of the lot is likely between about 69 and 81 of every 100 seeds. Report the share with its interval, never the share on its own.
:::

::: check chk:f4-12-proportion
A survey finds that 36 of 400 beetles carry a dark wing mark. Work out the sample proportion that carry the mark, and its standard error. Then give a rough 95 percent interval, two standard errors each way.
:::

A proportion and its standard error summarise one count, as a mean and its standard error summarised one set of measurements. The rest of the chapter asks the harder question. When you have a tally in several groups, how do you test whether it matches a share you expected, or whether two groupings go together? For that you stop comparing to a single truth and start comparing the counts you saw against the counts you would expect. The next section builds that comparison.
