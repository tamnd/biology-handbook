---
title: The power of a test
---

Go back to the two laboratories of the opening. Both set their test at the same significance level, so both run the same guard against a false alarm. Yet one found the real effect and one missed it. The difference was not the level and not the effect; it was the number of fish. A test with few units has a poor chance of catching a real effect, and a test with many units has a good one. That chance is a property of the study, and you can work it out before you collect a single number.

Chapter 10 laid out the two mistakes a test can make, and they are worth holding side by side here. When the treatment does nothing, the test can still cry difference: that is the false alarm, and its rate is the significance level you set, the $\alpha$ you draw as a line before you look. When the treatment does something, the test can still stay quiet: that is the missed effect. Its rate has its own name, $\beta$, the chance that a real effect of a given size slips through uncalled. The first mistake you control by choosing $\alpha$. The second you control mostly by the size of the study.

The power of a test is the other side of the missed effect. If the chance of missing a real effect is $\beta$, then the chance of catching it is $1 - \beta$.

::: definition def:f4-15-power (The power of a test)
The **statistical power** of a test is the chance that it calls a real effect significant, when an effect of a stated size is truly there. If $\beta$ is the chance of a missed effect, the power is $1 - \beta$. A power of 0.80 means that a study run many times over, on a true effect of that size, would reach significance in about eight runs of ten and miss it in two.
:::

Power is not one number for a test; it is a number for a test faced with an effect of a stated size, run at a stated level, with a stated number of units. Change any of those and the power changes. This is why a power with no effect size attached means nothing. A test has high power against a large effect and low power against a small one, in the same way that a net with a fixed mesh catches large fish easily and small fish rarely.

@fig:f4-15-two-errors draws the two mistakes and the power on one picture. It sets two bell curves over the same scale, the gap between the two group means that a study would find: one for the world where the treatment does nothing, centred on no effect, and one for the world where the effect is truly there, centred on the effect. The significance level cuts a line through the no-effect curve, and the area of that curve beyond the line is $\alpha$, the false alarm. The same line falls across the effect curve. The part of the effect curve on the quiet side of the line is $\beta$, the missed effect, and the part on the far side is the power, $1 - \beta$. The picture draws one line to stay plain. A two-sided test puts half of $\alpha$ in each tail, with a second line far to the left, which a real effect to the right almost never crosses. The two curves overlap, which is the whole trouble: a single result cannot say for certain which world it came from.

::: figure fig:f4-15-two-errors {fig=f4-15-two-errors width=0.9 alt="Two overlapping bell curves over one horizontal scale with no numbers, the gap between the two group means. The left curve is labelled no effect and the right curve is labelled a real effect. A vertical line, labelled the line you draw, stands between the two centres. The small right tail of the no-effect curve beyond the line is shaded and labelled alpha, false alarm. The part of the effect curve to the left of the line is shaded grey and labelled beta, missed. The larger part of the effect curve to the right of the line is shaded in the accent and labelled power, one minus beta. A note reads move the line right and alpha shrinks but beta grows."}
The two worlds and the one line. The left curve is no effect, the right curve a real effect. The cutoff set by $\alpha$ splits each curve. The false alarm $\alpha$ is the no-effect curve beyond the line; the missed effect $\beta$ is the effect curve short of the line; the power $1 - \beta$ is the effect curve beyond the line. Anything that pulls the two curves apart or makes them narrower moves more of the effect curve past the line and raises the power.
:::

The picture shows the three handles on power. The curves move apart when the effect is larger, so a larger effect is easier to catch. The curves grow narrower when the sample is larger, because the spread of a mean is the standard error of Chapter 8, which falls with the root of the sample size, so more units sharpen both curves and shrink their overlap. The line moves in with them, because it stands a fixed number of standard errors from no effect. The line also moves when you change $\alpha$: a stricter level pushes the line to the right, which cuts the false alarm but hands more of the effect curve to the missed-effect side, lowering the power. These three, the effect, the sample size and the level, are three of the four quantities the chapter ties together.

::: example ex:f4-15-power-meaning (What a power of 0.80 buys)
A trial is planned so that, if the feed truly lifts mean mass by the amount the biologists care about, the test has a power of 0.80. Read that as a promise about the long run: were the same trial repeated on that true effect, about 80 in 100 runs would come back significant and about 20 in 100 would miss the effect and report nothing. A power of 0.80 is a common target, because it balances a fair chance of success against the cost of the units needed to push it higher.
:::

::: check chk:f4-15-power-beta
A study has a power of 0.60 against the effect it was built to detect. What is $\beta$, the chance it misses that effect? Say in one sentence whether 0.60 is a comfortable power for a study you had one chance to run.
:::

So power is the chance of success of a study against a named effect. To pin it down you must first say how large an effect you are hunting, and say it in a way that carries across studies that measured different things. That measure is the effect size, and it is the next section.
