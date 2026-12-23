---
title: When does a count fit a ratio?
---

Return to the grower of the opening predictions. A three-to-one cross gave 100 offspring, and the grower counted 85 of one kind and 15 of the other, where the ratio predicts 75 and 25. Is that gap the ordinary jitter of a count, or is it too large, so the three-to-one ratio is wrong? @sec:counting-a-family showed that a count strays from its expected number by chance, and roughly how far. The test in this section turns that idea into a single number and a verdict. It is the chi-square test, which you met at school (Volume S25) and which this chapter puts to work on crosses.

Before any number, state plainly the claim you are testing. In this test the claim is always the same shape: that the offspring follow the ratio, and every gap between the count and the expected numbers is the work of chance. This claim has a name, taken from statistics.

::: definition def:null-hypothesis (The null hypothesis)
The **null hypothesis** is the claim that the test puts on trial: that the offspring follow the stated ratio, and that the differences between the counted and the expected numbers are due to chance. The test does not try to prove this claim. It asks only whether the count gives enough reason to reject it.
:::

The null hypothesis is a careful choice of words. It does not say the ratio is true; it says the data give no reason to doubt it. A test can reject the null hypothesis, when the count strays too far for chance, or it can fail to reject it, when the count stays near enough. It can never prove the null hypothesis true, because many ratios might fit the same count. This one-sided logic runs through the whole of statistical testing, and @sec:chance-and-evidence-wrong-ideas returns to the mistakes it invites.

Now build the number. For each class you have a counted number, the observed count $O$, and an expected number $E$ from @sec:expected-numbers. Their difference $O - E$ is the gap for that class. You want to add the gaps over all classes into one measure of how far the whole count is from the ratio. Three simple steps make a good measure. Square each gap, so that a gap above and a gap below the expected number both count as a miss and do not cancel. Divide each squared gap by the expected number of its class, so that a gap of five seeds counts for more in a class of ten than in a class of a thousand. Then add over the classes. The result is the chi-square number.

::: definition def:goodness-of-fit (The chi-square goodness-of-fit number)
The chi-square number measures the **goodness of fit** between a count and a ratio. With observed counts $O$ and expected numbers $E$ over the classes,
$$ \chi^{2} = \sum \frac{(O - E)^{2}}{E}, $$
the sum running over every class. A chi-square near zero means the count sits close to the ratio; a large chi-square means it sits far from it. The measure weighs each gap against the size of its class, through the division by $E$.
:::

Read the formula slowly, because every piece earns its place. The squaring removes the sign, so that gaps in opposite directions add rather than cancel. The division by $E$ is a fair scaling. It asks not how many seeds the gap is, but how large the gap is next to the number expected there. So a class with few offspring and a class with many are weighed on the same footing. And the sum gathers every class into one number, so a count that is a little off in several classes and a count that is far off in one can both be judged.

::: example ex:g1-03-chisq-monohybrid (The chi-square number for Mendel's round and wrinkled seeds)
Mendel counted 5,474 round and 1,850 wrinkled seeds, and the three-to-one ratio predicts 5,493 and 1,831 (@sec:expected-numbers) [@mendel1866]. How far is the count from the ratio?

The gaps are $5{,}474 - 5{,}493 = -19$ for round and $1{,}850 - 1{,}831 = 19$ for wrinkled. Square each, divide by the expected number of its class, and add:
$$ \frac{(-19)^{2}}{5{,}493} + \frac{(19)^{2}}{1{,}831} = \frac{361}{5{,}493} + \frac{361}{1{,}831} = 0.066 + 0.197 = 0.26. $$
The chi-square number is 0.26, which is small. The count sits close to three to one. Whether 0.26 is small enough to let the ratio stand is the work of @sec:degrees-of-freedom-and-a-critical-value, which gives the number to compare it with.
:::

Return to the grower's 85 and 15. The expected numbers are 75 and 25, so the gaps are $+10$ and $-10$, and the chi-square number is $(10)^2/75 + (10)^2/25 = 1.33 + 4.0 = 5.33$. Hold that figure. It is much larger than Mendel's 0.26, which already hints that this count fits three to one far less well. But a chi-square number means nothing on its own. A large count will pile up a large chi-square from many small honest gaps, and a small count a small one, so you cannot read the raw number as good or bad. You need to compare it with what chance would give, and for that you need two more things: the degrees of freedom, and a critical value. They are the next section.

::: check chk:g1-03-null-words
State the null hypothesis for a test of a three-to-one cross in one sentence. Why does the test never set out to prove this claim true?
:::

::: check chk:g1-03-why-square
In the chi-square formula, why is each gap $O - E$ squared before it is added, and why is each squared gap divided by $E$?
:::

::: check chk:g1-03-grower-number
For the grower's count of 85 and 15 against an expected 75 and 25, work the chi-square number through yourself and check that you get 5.33. Is this larger or smaller than Mendel's 0.26, and what does that suggest?
:::
