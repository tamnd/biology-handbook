---
title: What the interval means
---

The 95 in a 95 percent confidence interval is a promise about the method, not about the one interval in front of you. This is the part that careful people get wrong, so read it twice. The promise is this: if you were to repeat the whole study many times, drawing a fresh sample each time and building an interval each time, then 95 of every 100 such intervals would hold the true mean. The 95 percent is the long-run hit rate of the recipe, called its coverage.

@fig:f4-08-hundred-intervals draws the idea. It shows a hundred intervals, each from its own sample of the same population, stacked up the page, with the true mean as a vertical line. Most of the intervals cross the line, which means they caught the true mean. A few, drawn darker, miss the line entirely: their sample happened to fall high or low, so the interval they built sits off to one side. Over the hundred, about five miss, which is what 95 percent coverage means. You cannot tell, from one interval by itself, whether it is one of the lucky 95 or one of the stray 5.

::: figure fig:f4-08-hundred-intervals {fig=f4-08-hundred-intervals width=0.85 alt="A column of many short horizontal intervals, one above the other, each a confidence interval from its own sample. A single vertical line runs down the whole column, marking the true mean. Most intervals cross the vertical line and are drawn in the normal ink colour. A few intervals, scattered through the column, sit entirely to the left or right of the line and do not cross it, and these are drawn in the accent colour and marked with a small cross. A note at the foot reads about five in a hundred miss the true mean, and you cannot tell from one interval which kind you hold."}
A hundred 95 percent confidence intervals, each from its own sample of one population. The vertical line is the true mean. About ninety-five of the intervals cross it, and about five, marked, miss it. The 95 percent is the share of intervals that catch the true mean over many samples, not a probability about any one interval.
:::

This is why the wrong reading is so easy and so wrong. It is tempting to look at your one interval, \qty{5.8}{cm} to \qty{6.6}{cm}, and say there is a 95 percent chance the true mean is between \qty{5.8}{cm} and \qty{6.6}{cm}. But the true mean is a fixed number. It is either in your interval or it is not, and no chance is left once the sample is drawn. The 95 percent lived in the step before you drew the sample, when the recipe had a 95 percent chance of producing an interval that would catch the mean. Once the sample is in hand, the dice are thrown, and your interval either caught the mean or it did not.

::: misconception mis:f4-08-ci-probability (A 95 percent interval has a 95 percent chance of holding the true mean)
A reader sees a 95 percent confidence interval of \qty{5.8}{cm} to \qty{6.6}{cm} and thinks it means a 95 percent chance the true mean lies between \qty{5.8}{cm} and \qty{6.6}{cm}. The true mean is a fixed number, not a thing with a chance, so this reading is wrong. The 95 percent is the hit rate of the method over many samples, not a probability about the one interval you hold (@sec:what-the-interval-means). The right reading is that the interval was built by a recipe that catches the true mean 95 times in 100.
:::

A computer makes the long-run reading solid. Draw many samples from a known normal population, build a 95 percent confidence interval from each, and count how often the interval holds the true mean you set. The share comes out near 95 percent, and it does so for every sample size, small or large, as long as the population is normal. Watch what changes and what does not: for a large sample the intervals are narrow and for a small sample they are wide, yet the share that catch the true mean stays near 95 percent either way. The coverage is a property of the recipe, not of the sample size, which is the point the picture makes and the count confirms.

So what may you say about your one interval? Say this: the interval was built by a method that is right 95 times in 100, and this is the range it gives. A reader who trusts the method trusts the interval the way they would trust a weather forecast that is right 95 days in 100. That is a strong and useful thing to say. It is not the same as a chance attached to the single interval, and the difference is worth keeping straight, because it decides how much weight a result can bear.

::: check chk:f4-08-right-reading
A study reports a mean fruit mass of \qty{150}{g} with a 95 percent confidence interval of \qty{140}{g} to \qty{160}{g}. A friend says this means there is a 95 percent chance the true mean is between \qty{140}{g} and \qty{160}{g}. State what is wrong with the friend's reading, and give a reading that is correct.
:::
