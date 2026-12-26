---
title: A worked comparison
---

Take a real two-group question and carry it through by hand. You grow seedlings in two trays. Ten get a nutrient added to the water, ten get plain water as the control, and after two weeks you measure the root length of each in millimetres. You draw the twenty points as two columns first, as Chapter 6 taught, and the treated column sits higher with no split and no far value in either group. The spreads look a little wider in the treated group, so you will keep the two spreads apart and use Welch's form. From the raw numbers you work out, the way Chapter 7 set out, the mean and the standard deviation of each group:

- treated: $n_1 = 10$ roots, mean $\bar{x}_1 = 12.5$ mm, standard deviation $s_1 = 2.0$ mm;
- control: $n_2 = 10$ roots, mean $\bar{x}_2 = 10.1$ mm, standard deviation $s_2 = 1.2$ mm.

First the signal, the gap between the means:

$$ \bar{x}_1 - \bar{x}_2 = 12.5 - 10.1 = 2.4 \text{ mm}. $$

Then the noise. Work out the variance of each mean, $s_1^2 / n_1 = 4.0 / 10 = 0.40$ and $s_2^2 / n_2 = 1.44 / 10 = 0.144$, add them to get the variance of the gap, $0.40 + 0.144 = 0.544$, and take the square root for the standard error of the gap:

$$ \sqrt{0.544} = 0.74 \text{ mm}. $$

Now the t statistic, the signal over the noise:

$$ t = \frac{2.4}{0.74} = 3.3. $$

The gap is a little over three times its own noise. To read this, you need the degrees of freedom. Welch's adjusted count for these numbers works out to about 15, a touch below the pooled count of $10 + 10 - 2 = 18$ because the two spreads differ. Against the t curve for 15 degrees of freedom, a value of 3.3 lies far out in the tail. Chance, with no true difference between the trays, would give a gap this large or larger about 5 times in 1000. That is the p value, near 0.005, and it is small enough to say the nutrient had an effect that luck does not explain.

It is worth saying the result the other way, as a range rather than a verdict. The gap is 2.4 mm, and its standard error is 0.74 mm. A confidence interval of the kind in Chapter 8 takes the gap and reaches out on each side by about twice the standard error, giving roughly 0.8 mm to 4.0 mm as the range of gaps the data are consistent with. The interval does not include zero, which is the same message as the small p value, but it carries more: it says the true effect is unlikely to be smaller than about 0.8 mm or larger than about 4.0 mm. A test tells you whether; an interval tells you how much, and how surely.

::: example ex:f4-11-reading-a-small-t (A gap you cannot trust)
A second study compares two feeds for mice and finds a gap of 1.5 grams in mean weight gain, with a standard error of the gap of 1.4 grams. The t statistic is 1.5 over 1.4, near 1.1, so the gap is about the size of its own noise. Against the t curve this is an ordinary value, the sort chance gives often, with a p value near 0.3. The study has not shown the feeds differ. It has also not shown they are the same: a true difference could well be there, hidden under a noise too large to see it through. The cure is not a different test but more data or tighter measurement, which would shrink the noise and let a real gap show.
:::

::: check chk:f4-11-read-interval
The comparison gives a gap of 2.4 millimetres with a 95 per cent confidence interval of about 0.8 to 4.0 millimetres. State one thing the interval tells you that the bare verdict "the difference is real" leaves out.
:::

The t test and the permutation test of Chapter 9 answer the same question and, on data like these, give the same answer. The permutation test shuffles the twenty labels between the two groups thousands of times, works out the gap for each shuffle, and counts how often the shuffled gap reaches 2.4 mm or more. That share is a p value found by direct count, resting on no curve at all. The t test reaches almost the same p value by a short formula, because the t curve is the shape the shuffled gaps take when the groups are bell-like. Where the groups are bell-like and of fair size, use whichever is to hand. Where they are small, lopsided or hold a far value, lean on the permutation test, which makes no demand on the shape, and let the t test be the quick check.
