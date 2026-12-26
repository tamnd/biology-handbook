---
title: Exercises
---

One star means a short problem, and three stars mean a small project. For each one, ask: what does the null distribution look like, how extreme is the real result against it, and which deals are you counting?

::: exercise exr:f4-09-difference {level=1 kind=data}
A tray gives control roots of 8, 10 and 12 millimetres and treated roots of 14, 16 and 18 millimetres.

1. Work out the control mean and the treated mean.
2. Give the difference of the group means, treated take away control.
3. Say in units what the difference stands for.
:::

::: exercise exr:f4-09-count-deals {level=1 kind=data}
You split a pooled set of units into a treated group and a control group of the same size.

1. Six units, three treated and three control: how many ways can the labels fall?
2. Eight units, four treated and four control: how many ways?
3. In one sentence, say what the growing count means for listing every deal by hand.
:::

::: exercise exr:f4-09-what-is-free {level=1 kind=context}
Under the claim that the treatment did nothing, say for each of these whether a shuffle of the labels can change it or whether it stays fixed, and give a reason.

1. The list of measured values, taken as a pooled set.
2. Which units carry the treated tag.
3. The difference of the group means.
:::

::: exercise exr:f4-09-read-tail {level=1 kind=computation}
A permutation test over twenty deals gives this tally of the difference of means: one deal at minus 6, two at minus 4, three at minus 2, three at 0, three at plus 2, two at plus 4, one at plus 6, and the rest spread as a mirror pattern. The real result is plus 6 millimetres.

1. Count the deals that give plus 6 or more, and give the one-sided p value.
2. Count the deals that give 6 or more in either direction, and give the two-sided p value.
:::

::: exercise exr:f4-09-small-null {level=2 kind=data}
A small study has four root lengths: 4, 6, 8 and 14 millimetres. Two are tagged treated and two control, and the treated pair you measured was 8 and 14.

1. There are six ways to choose the treated pair. List them and work out the difference of means, treated take away control, for each.
2. Write the null distribution of the difference as a tally.
3. The real result is the treated pair 8 and 14. Give the one-sided and the two-sided p value.
:::

::: exercise exr:f4-09-one-two-sided {level=2 kind=context}
For each study, say whether a one-sided or a two-sided count fits the question, and why.

1. A new drug is meant to lower blood pressure; you test whether it lowers it.
2. A gene is deleted and you test whether it changes the number of bristles, up or down.
3. A fertiliser is sold as a growth booster; a grower tests whether it lengthens roots.
:::

::: exercise exr:f4-09-shuffles-precision {level=2 kind=computation}
A permutation test on a large sample is run with random shuffles. With ten thousand shuffles the estimate of the p value wobbles by about two in a thousand from run to run.

1. You want to cut the wobble to about two in ten thousand. Roughly how many shuffles should you draw, and why?
2. Explain why a sample small enough to list every deal gives a p value with no wobble at all.
:::

::: exercise exr:f4-09-why-floor {level=2 kind=context}
The chapter shows that three roots against three roots cannot give a one-sided p value below one in twenty, which is 0.05.

1. How many deals are there for two units against two units, and what is the smallest one-sided p value that split can give?
2. How many deals are there for four units against four units, and what is the smallest one-sided p value?
3. Say in one sentence what this tells you about the evidence a small experiment can carry.
:::

::: exercise exr:f4-09-full-by-hand {level=3 kind=data}
A study of six seedlings gives root lengths 5, 8, 11, 14, 17 and 20 millimetres. The treated group you measured was 11, 17 and 20, and the control group was 5, 8 and 14.

1. Work out the observed difference of means, treated take away control.
2. List the twenty deals and work out the difference of means for each, then write the null distribution as a tally and draw it as a histogram.
3. Mark the observed result on the histogram and give the one-sided and the two-sided p value.
4. Write two or three sentences on what the result says about the treatment, and whether the sample is large enough to carry a firm claim.
:::

::: exercise exr:f4-09-your-own {level=3 kind=context}
Take a small two-group comparison of your own: the time for a drop of water to run down a clean pane against a greased pane, the reach of your left hand against your right across ten tries, or any pair of small groups you can measure.

1. State the question and say whether a one-sided or a two-sided count fits it, before you collect the data.
2. Measure the two groups, work out the difference of means, and build the null distribution by shuffling the labels, listing every deal if the groups are small enough.
3. Give the p value and write a short honest paragraph on what it does and does not let you claim, naming the size of the sample.
:::
