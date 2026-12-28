---
title: How many
---

::: figure fig:f4-15-opening-plate {fig=f4-15-opening-plate width=1 alt="Two panels on one scale of mass in grams. Each shows the mean of a control group at 40 grams and the mean of a treated group at 42 grams, with a bar of one standard error on each side of the mean. Two dotted lines run across both panels at the two means. In the left panel, a small study with five in each group, the two bars are long and overlap, and a note reads bars overlap, effect missed. In the right panel, a large study with sixty in each group, the two bars are short and stand clear of each other, and a note reads bars clear, effect caught. The heading reads the same true effect, two sizes."}
Two studies of the same true effect, one small and one large. The masses are made up for this chapter. The treated mean sits the same fixed amount above the control mean in both, and each bar shows one standard error on each side of a mean. The small study on the left cannot tell the two groups apart, because the spread of the means is wide next to the gap. The large study on the right sees the gap. The effect did not change between the panels, only the number of animals did. This chapter asks how many you need before you run the study.
:::

Two laboratories test the same new feed on the growth of young fish. The feed truly lifts the mean mass by a small amount. One laboratory uses five fish in each group and finds nothing: its test comes back not significant, and it reports no effect. The other uses sixty fish in each group and finds a significant effect. The feed was the same and the true effect was the same. The first study missed it because it was too small, and a study that is too small to find a real effect wastes the animals, the time and the money that went into it.

The chance that a study finds a real effect, when the effect is truly there, has a name and a value you can work out before you start. This chapter builds that value, called the power of the test, and shows how it ties together four quantities: the size of the effect you want to find, the number of units you measure, the significance level you set, and the power itself. Fix any three of the four and the fourth is settled. The one you most often solve for is the number of units, which is how a study earns the right number of animals or plants before a single one is measured.

By the end you can say what power means, measure an effect in units of the spread, read a power curve, and work out how large a two-group study must be to stand a good chance of finding the effect you care about.

## Goals

After this chapter you can:

- say what the power of a test is, as the chance of finding a real effect of a given size, and tie it to the missed-effect rate you met in Chapter 10;
- measure an effect size as a true difference expressed in units of the spread, and say why a raw difference on its own does not tell you how hard it is to detect;
- name the four linked quantities, the effect size, the sample size, the significance level and the power, and say which way each one pushes the others;
- read a power curve, and say why a study with low power wastes effort because it is likely to miss even a real effect;
- work out the sample size for a simple two-group comparison from the effect size, the significance level and a target power.

## Are you ready?

Answer these five questions first. If an answer does not come, read the place named after the question again. The answers are at the start of the solutions.

::: check chk:f4-15-ready
1. What is the standard error of a mean, and how does it change as the sample grows? (Volume F4, Chapter 8.)
2. In Chapter 10 you met two kinds of mistake. What is a false alarm, and what sets its rate? (Volume F4, Chapter 10.)
3. What is the other mistake, the one where a real effect is there but the test calls it not significant? (Volume F4, Chapter 10.)
4. The t test of Chapter 11 weighs a gap between two means against something. Against what? (Volume F4, Chapter 11.)
5. The standard deviation of a group of fish is \qty{4}{g}. Two group means sit \qty{2}{g} apart. How many standard deviations apart is that? (School mathematics.)
:::

## The map of the chapter

The way through the chapter is in @fig:f4-15-chapter-map. The first two stops build the two things you must name, the power and the effect size. The third links the four quantities, the fourth draws the link as a curve, and the last turns it into the count of animals.

::: figure fig:f4-15-chapter-map {fig=f4-15-chapter-map width=0.9 alt="A path with five stops, left to right, each with a number and a small icon. One, the power of a test, two overlapping bell curves. Two, the effect size, a gap between two points above a line that stands for the spread. Three, the four quantities, four dots joined in a ring. Four, the power curve, a rising curve that levels off near the top. Five, a sample-size calculation, the fraction sixteen over delta squared. The first two stops name the power and the effect size, the third links the four quantities, and the last two read the link as a curve and as a number."}
Five stops, in the order you meet them. You build the power of a test in @sec:the-power-of-a-test, measure the effect size in @sec:the-effect-size, link the four quantities in @sec:the-four-quantities, read the power curve in @sec:the-power-curve, and work out a sample size in @sec:a-sample-size-calculation.
:::

## Predict

Write your answers to these two questions on paper before you read on, and keep the paper. A wrong guess is useful: you will know the moment when you change your mind.

1. Two studies look for the same true effect, one with ten units in each group and one with a hundred. Which is more likely to find the effect, and why?
2. You want to detect a small effect rather than a large one, with the same chance of success. Do you need more units or fewer? Write one word and a reason.

@sec:the-power-of-a-test answers the first question, and @sec:the-four-quantities answers the second.
