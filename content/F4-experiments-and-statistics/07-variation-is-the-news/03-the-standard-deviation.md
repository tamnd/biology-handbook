---
title: The standard deviation
---

The variance is in the wrong units. Take its square root and you come back to the units of the data. That root is the **standard deviation**, written $s$. For the five leaves,

$$ s = \sqrt{s^2} = \sqrt{\qty{2.5}{cm^2}} = \qty{1.58}{cm}. $$

Now the number speaks the same language as the leaves. It says that a typical leaf sits about \qty{1.6}{cm} from the mean of \qty{10}{cm}, so most leaves fall roughly between \qty{8.4}{cm} and \qty{11.6}{cm}. You can picture that at once, which you could not do with the variance of \qty{2.5}{cm^2}. The standard deviation is the measure of spread you report, because it is in the units of the thing you measured and because, as the last two steps showed, it listens to every measurement rather than to the two at the ends.

::: definition def:f4-07-standard-deviation (The standard deviation)
The **standard deviation** of a sample is the square root of the variance:
$$ s = \sqrt{\frac{1}{n - 1} \sum (x - \bar{x})^2}. $$
It is in the same units as the measurements and says, as a single number, how far a typical measurement sits from the mean.
:::

The standard deviation has a plain picture on a histogram. Draw the histogram of a set of measurements, mark the mean, and step out one standard deviation to each side. For the many shapes of spread that pile up in a single mound around the middle, the common shape of so much biological data, about two-thirds of the measurements fall within one standard deviation of the mean, and almost all within two. @fig:f4-07-histogram-sd shows this. The standard deviation is, then, the natural ruler of the histogram: one step of $s$ from the mean reaches out to where the bulk of the data ends and the tail begins.

::: figure fig:f4-07-histogram-sd {fig=f4-07-histogram-sd width=0.85 alt="A histogram of measurements in the shape of a single mound, higher in the middle and lower at both ends. A solid vertical line marks the mean at the centre. Two dashed vertical lines stand one standard deviation to the left and one to the right of the mean, and the region between them is lightly shaded and labelled about two thirds of the measurements. Two further dashed lines stand two standard deviations out on each side, labelled almost all within two standard deviations. A short double-headed arrow from the mean to the first dashed line on the right is labelled one standard deviation, s."}
The standard deviation as the ruler of the histogram. One step of $s$ from the mean reaches the edge of the central bulk, and for a single mound of data about two thirds of the measurements fall within that step on either side.
:::

A worked case fixes the idea. Suppose you measure the resting heart rate of a class and get a mean of 72 beats a minute with a standard deviation of 8 beats a minute. Then a student with a rate of 80 beats a minute sits one standard deviation above the mean, which is common, and a rate of 88 sits two standard deviations above, which is rare but not strange. A rate of 112 beats a minute sits five standard deviations out, far beyond the ordinary spread, and you would look for a reason: the student had just run up the stairs, or the measurement was wrong. The standard deviation turns a raw number into a judgement of how unusual it is, by giving you the scale of the ordinary scatter.

::: check chk:f4-07-read-histogram
A sample of birds has a mean wing length of \qty{60}{mm} and a standard deviation of \qty{4}{mm}, and the lengths pile up in a single mound. Between which two lengths would you expect about two thirds of the birds to fall, and would a wing of \qty{72}{mm} be ordinary or unusual?
:::

One warning belongs here, because it is a common slip. The standard deviation is a property of the spread of the individual measurements. It is not the error in the mean, and it does not say how sure you are of the mean. Those are the job of the standard error [[standard-error>]], which you meet in the next chapter and which is a different number worked out from this one. A report that says the mean leaf length was \qty{10}{cm} with a standard deviation of \qty{1.6}{cm} is telling you how the leaves scatter, not how well the mean is pinned down. Keep the two apart, and when you read a figure with error bars, always ask which of the two the bars show, because the figure means different things in the two cases.

::: misconception mis:f4-07-sd-is-error
A reader often takes the standard deviation to mean how far the reported mean might be from the truth. It does not. The standard deviation describes how far the individual measurements scatter around the mean, and that scatter is a fact about the living things themselves. How far the mean might sit from the truth is the standard error, a smaller number that shrinks as the sample grows (@sec:spread-does-not-shrink). The two are easy to confuse because one is worked out from the other, but they answer different questions, and a figure that labels its error bars with neither name cannot be read.
:::
