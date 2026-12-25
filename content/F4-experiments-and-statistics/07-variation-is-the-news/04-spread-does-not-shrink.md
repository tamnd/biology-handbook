---
title: Spread does not shrink
---

Here is the idea that beginners most often get wrong. Measure ten sparrows and work out the standard deviation of their wing lengths. Now measure a thousand sparrows of the same kind in the same wood. What happens to the standard deviation? It does not get smaller. It settles down to a steady value, the true spread of wing length in that population of sparrows, and that value is whatever it is. A thousand sparrows pin it down more exactly than ten, but they do not make the sparrows any more alike. The spread belongs to the birds, not to the size of your sample.

This is worth dwelling on, because a different number does shrink with the sample, and the two are easy to mix up. The standard deviation of the individuals holds steady. What shrinks is the uncertainty in the mean. When you average ten sparrows, the mean you get could land a fair way from the true average wing length, because ten birds are a small and lucky draw. When you average a thousand, the mean lands close to the truth, because a large draw cannot be far off for long. So gathering more data makes the mean more certain while leaving the spread of the individuals untouched. @fig:f4-07-spread-stays shows both facts in one picture: three samples, of ten, a hundred and a thousand birds, keep about the same width, while the mark for the mean steadies over the true value.

::: figure fig:f4-07-spread-stays {fig=f4-07-spread-stays width=0.85 alt="Three histograms stacked, for samples of ten, a hundred and a thousand birds. All three have about the same width from left to right, showing the same spread of wing length, and this is labelled the spread stays the same. The bars grow smoother and more even from the top histogram to the bottom one as the sample grows. A single vertical line of the true mean runs down through all three, and a small marker for each sample mean sits closer to that line as the sample grows, labelled the mean settles on the truth."}
Three samples of the same birds, growing from ten to a thousand. The width of each histogram stays about the same, because the spread of the individuals belongs to the population. The mark for the mean, though, settles onto the true value as the sample grows. More data steadies the mean, not the spread.
:::

You can see why from the two jobs a sample does. A sample is a window on a population, and a larger window gives a sharper view of two separate things. It gives a sharper view of the spread: with ten birds your standard deviation might come out at \qty{2.6}{mm} or \qty{3.4}{mm} by luck of the draw, while with a thousand it will sit close to the true \qty{3}{mm} every time. The estimate of the spread steadies, but the spread it is estimating does not change. And it gives a sharper view of the mean, in a stronger sense: not only does the estimate of the mean steady, the mean itself can be pinned as tightly as you like by measuring more, because errors in a large average cancel. That second fact is the standard error, and it is the whole of the next chapter [[standard-error>]].

::: check chk:f4-07-which-shrinks
You measure the tail length of twenty lizards and then of two thousand lizards of the same kind. For each of the two numbers below, say whether it gets much smaller, stays about the same, or cannot be told without the data: the standard deviation of the tail lengths, and how far your sample mean is likely to sit from the true mean tail length.
:::

The practical upshot is a rule for reading and writing reports. When a paper says the mean was so much, give or take so much, you must know which spread the give or take is. If it is the standard deviation, it tells you how the individuals scatter, and a larger study would report about the same give or take. If it is the standard error, it tells you how well the mean is pinned, and a larger study would report a smaller one. The two carry opposite messages about what more data would do, so a figure or a table that does not say which one it shows cannot be read at all. This is why the next chapter ends with a plain rule: every error bar must say what it is.

::: check chk:f4-07-report-reads
A report gives a mean leaf length of \qty{10}{cm} and a give or take of \qty{1.6}{cm}, but does not say whether the \qty{1.6}{cm} is a standard deviation or a standard error. Why does it matter which one it is, and what would a much larger study do to each of the two?
:::
