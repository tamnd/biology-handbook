---
title: Solutions
---

## Are you ready?

::: answer chk:f4-08-ready
1. The standard deviation is a typical distance of a single measurement from the mean, so it says how far, on the whole, the individuals scatter.
2. The mean gives the centre of the leaf lengths, the one number that stands for the sample. It leaves out the spread, so two samples with the same mean can scatter by different amounts.
3. The square root of 100 is 10, and the square root of 4 is 2.
4. A larger sample averages out the highs and lows, so its mean sits closer to the true mean and the odd individual counts for less.
5. One unit. Ten readings of one leaf are ten measurements of a single unit, not ten units.
:::

## Check yourself

::: answer chk:f4-08-which-shrinks
(a) About the same in both samples. The standard deviation is the spread of the saplings, and a larger sample does not make the saplings vary less. (b) Smaller in the larger sample. The spread of the mean falls as the sample grows, so the mean of 500 sits closer to the true mean than the mean of 20.
:::

::: answer chk:f4-08-compute-se
The root of 100 is 10, so the standard error is $\qty{1.5}{mm} / 10 = \qty{0.15}{mm}$. To halve it you need four times the sample, so 400 beetles.
:::

::: answer chk:f4-08-build-it
The root of 36 is 6, so the standard error is $\qty{3.0}{mm} / 6 = \qty{0.5}{mm}$. The interval reaches $2.0 \times \qty{0.5}{mm} = \qty{1.0}{mm}$ either side, so the 95 percent confidence interval for the mean runs from \qty{11.0}{mm} to \qty{13.0}{mm}. Report it as a mean of \qty{12.0}{mm}, 95 percent confidence interval \qty{11.0}{mm} to \qty{13.0}{mm}.
:::

::: answer chk:f4-08-right-reading
The true mean is a fixed number, so it does not have a 95 percent chance of anything: it is either in the interval or not. The correct reading is that the interval was built by a method that catches the true mean 95 times in 100, and this is the range it gave for this sample.
:::

::: answer chk:f4-08-which-bar
The bar could be the standard deviation of the data, the standard error of the mean, or a confidence interval. You cannot read the figure because the three have different lengths for the same data, so a \qty{5}{g} bar could mean a wide spread with a tight mean or a narrow spread, depending on which it is.
:::

::: answer chk:f4-08-recall
1. The spread of the data is the standard deviation, a fact about the individuals that a larger sample does not shrink. The spread of the mean is the standard error, which does shrink as the sample grows.
2. The standard deviation divided by the square root of the sample size.
3. Because the square root is in the bottom of the formula, so to halve the standard error you must quadruple the sample.
4. The range built from the mean and the standard error that holds the true mean a stated share of the time over many samples.
5. The 95 percent is the share of such intervals that catch the true mean over many samples, not a chance for the one interval you hold.
6. Say in the caption what the bar is: standard deviation, standard error, or a confidence interval with its level.
7. The number of independent units, the biological replicates, not the number of readings.
:::

## Problems

::: answer exr:f4-08-spread-or-mean
1. Standard deviation. 2. Standard error. 3. Standard error.
:::

::: solution exr:f4-08-spread-or-mean
The variation among individual beetles is the standard deviation, and it does not change with sample size. How far the mean sits from the truth is the standard error, and it falls as the sample grows, so measuring more beetles shrinks it.
:::

::: answer exr:f4-08-compute-se
1. \qty{1}{mg}. 2. 256 seeds. 3. \qty{23}{mg} to \qty{27}{mg}.
:::

::: solution exr:f4-08-compute-se
The root of 64 is 8, so the standard error is $\qty{8}{mg} / 8 = \qty{1}{mg}$. To halve it you need four times the sample, so $4 \times 64 = 256$ seeds. The interval reaches $2.0 \times \qty{1}{mg} = \qty{2}{mg}$ either side of \qty{25}{mg}, so it runs from \qty{23}{mg} to \qty{27}{mg}.
:::

::: answer exr:f4-08-root-n
1. \qty{20}{g}. 2. \qty{2}{g}. 3. 16 times.
:::

::: solution exr:f4-08-root-n
1. The standard error is $s / \sqrt{n}$, so $s = \mathrm{SE} \times \sqrt{n} = \qty{4}{g} \times 5 = \qty{20}{g}$. 2. From 100, the root is 10, so the standard error is $\qty{20}{g} / 10 = \qty{2}{g}$. 3. Cutting the standard error to a quarter means multiplying the root by four, so the sample grows by $4^2 = 16$ times.
:::

::: answer exr:f4-08-read-interval
1. The interval was built by a method that catches the true mean 95 times in 100. 2. The true mean is fixed, so it has no chance of being in one interval. 3. The interval is about the true mean, not about where a future sample mean will land.
:::

::: solution exr:f4-08-read-interval
1. A 95 percent confidence interval of \qty{28}{cm^2} to \qty{32}{cm^2} means the recipe that made it catches the true mean in 95 of every 100 samples, and this is the range it gave here. 2. The true mean is a fixed number, either inside the range or not, so no chance attaches to the single interval. 3. The interval bounds the true mean, not the next sample mean, which would scatter more widely because a single future mean has its own standard error around the truth.
:::

::: answer exr:f4-08-widen-narrow
1. A larger spread in the data, through $s$; a smaller sample, through $\sqrt{n}$; a higher confidence level, through the multiplier. 2. None of the three can be changed after the data are in without cheating; the sample size and the level are set before, and the spread is a fact of the data. 3. Dropping to a 90 percent interval is honest only if the level is stated and chosen for a reason, not picked after the fact to make the result look tighter.
:::

::: solution exr:f4-08-widen-narrow
1. The width grows with the standard deviation, shrinks with the root of the sample size, and grows with the confidence level, since a surer net is a wider one. 2. The spread is fixed by the data, and the sample size and the level should be fixed before the data come in, so none can be tuned afterwards in good faith. 3. Choosing a lower level after seeing the data, to narrow the interval, hides uncertainty and is a form of the same trick as picking the best measure after the fact. Stating a level chosen in advance, for a stated reason, is fine.
:::

::: answer exr:f4-08-name-the-bar
1. The standard deviation, the standard error, or a confidence interval. 2. The bar is \qty{4}{} long; you cannot judge the result because that length means different things for each kind. 3. Mean of n plants, whiskers show the 95 percent confidence interval.
:::

::: solution exr:f4-08-name-the-bar
1. The three kinds are the spread of the data, the wobble of the mean, and the range for the true mean. 2. The bar reaches from 50 to 54, so it is \qty{4}{} long, but a \qty{4}{} standard deviation, a \qty{4}{} standard error and a \qty{4}{} confidence interval say different things about how sure the result is. 3. A caption such as bars show the mean of eight plants, with whiskers at the 95 percent confidence interval names the dot, the bar and its level, so the figure can be read.
:::

::: answer exr:f4-08-pseudo-se
1. Three units, the mice; they used 300, the readings. 2. Dividing by the root of 300 instead of the root of 3 makes it far too small. 3. Take the mean of the 100 readings for each mouse, then the standard error of those three mouse means.
:::

::: solution exr:f4-08-pseudo-se
1. The independent units are the 3 mice, not the 300 readings, which are repeat measurements of the same units. 2. Using 300 puts a root of about 17 in the bottom instead of a root of about 1.7, so the standard error comes out about ten times too small, and the mean looks far surer than it is. This is the pseudoreplication of Chapter 4. 3. Summarise each mouse by the mean of its 100 readings, which gives three numbers, then work out the standard deviation of those three and divide by the root of 3.
:::

::: hint exr:f4-08-two-studies
Work out each standard error first, as the standard deviation over the root of the sample size, then reach two standard errors either side for the interval. To judge whether the studies disagree, see whether each interval holds the other study's mean, or whether the two intervals overlap.
:::

::: answer exr:f4-08-two-studies
Study A: standard error 0.2 percent, interval 1.6 percent to 2.4 percent. Study B: standard error 0.04 percent, interval 2.02 percent to 2.18 percent. The intervals overlap and each holds a value near the other mean, so the studies do not disagree about the true mean. The equal standard deviations say the leaves are equally varied in both; the smaller standard error of Study B says it knows its mean far better.
:::

::: solution exr:f4-08-two-studies
1. For Study A the root of 16 is 4, so the standard error is $0.8 / 4 = 0.2$ percent and the interval is $2.0 \pm 0.4$, from 1.6 percent to 2.4 percent. For Study B the root of 400 is 20, so the standard error is $0.8 / 20 = 0.04$ percent and the interval is $2.1 \pm 0.08$, from 2.02 percent to 2.18 percent. 2. Study A's wide interval easily holds 2.1 percent, and the two ranges overlap, so the 0.1 percent gap is well within what chance in the small sample could produce: the studies do not disagree. 3. The reader is wrong to read the equal standard deviations as different. Both standard deviations are 0.8 percent, so the leaves vary the same amount in both; what differs is the standard error, which is smaller for Study B because it measured far more leaves.
:::

::: hint exr:f4-08-design-interval
Turn the interval you want into the standard error you need: the half-width is the multiplier times the standard error. Then turn the standard error you need into a sample size through the formula, using the pilot standard deviation as your best guess of the true spread.
:::

::: answer exr:f4-08-design-interval
1. The standard error needed is \qty{0.5}{cm}, which calls for a sample of 100 plants. 2. You assume the pilot standard deviation of \qty{5}{cm} is close to the true spread; a larger true spread would need a larger sample. 3. If time or access stops you reaching 100, report the interval you got, with its true width, rather than claiming the width you aimed for.
:::

::: solution exr:f4-08-design-interval
1. A half-width of \qty{1}{cm} at a multiplier of 2.0 means a standard error of \qty{0.5}{cm}. Setting $\qty{5}{cm} / \sqrt{n} = \qty{0.5}{cm}$ gives $\sqrt{n} = 10$, so $n = 100$ plants. 2. The plan rests on the pilot spread of \qty{5}{cm} standing for the true spread; if the grass varies more than the pilot showed, the standard error will be larger and the interval wider than planned, so you would need more plants. 3. A field might not hold 100 plants of the kind, or time might run short; then you report the mean with the interval you reached and state its width plainly, rather than pretend to the width you wanted.
:::
