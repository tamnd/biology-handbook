---
title: Solutions
---

## Are you ready?

::: answer chk:f4-15-ready
1. The standard error of a mean is the standard deviation of the data over the root of the sample size, $s / \sqrt{n}$. It falls as the sample grows, with the root of the sample size.
2. A false alarm is calling a difference when the treatment does nothing. Its rate is the significance level $\alpha$, the line you draw before you look.
3. The missed effect, or type II error: the treatment truly does something, but the test calls the result not significant.
4. The t test weighs the gap between the two means against the standard error of that gap.
5. $\qty{2}{g} / \qty{4}{g} = 0.5$, so the means sit half a standard deviation apart.
:::

## Check yourself

::: answer chk:f4-15-power-beta
A power of 0.60 means $\beta = 1 - 0.60 = 0.40$, so the study misses the effect about four times in ten. For a study you can run only once, 0.60 is uncomfortable, because two runs in five would miss an effect that is there.
:::

::: answer chk:f4-15-standardise
The effect size is $4 / 8 = 0.5$ standard deviations, a medium effect by the rough guide.
:::

::: answer chk:f4-15-direction
The only handles on power are the effect size, the sample size and the significance level. The colleague has fixed all three: the effect size is set by the biology, the sample size cannot grow, and the level will not relax. With those three fixed, the fourth quantity, the power, is already set, so there is no lever left to raise it. The one way out is to change the effect size after all: a more careful measurement, or a paired design as in Chapter 11, cuts the spread, and the same true difference then gives a larger effect size.
:::

::: answer chk:f4-15-read-curve
At a group of 20 the power is about 0.35, and at a group of 100 it is about 0.94. The jump from 20 to 40 is larger than the jump from 100 to 120 because the curve is still steep between 20 and 40 and nearly flat past 100: once the power is already near one, extra units can add little.
:::

::: answer chk:f4-15-recompute
With $\delta = 0.33$, the rule gives $n = 16 / 0.33^2 = 16 / 0.109 = 147$ plants in each group, which you would round up to about 150.
:::

## Recall

::: answer chk:f4-15-recall
1. The power is the chance a test calls a real effect significant when an effect of a stated size is truly there. It is one minus the chance of a missed effect, $1 - \beta$.
2. Because a test has high power against a large effect and low power against a small one, so a power with no effect size attached has no fixed value.
3. The effect size is the true difference between the means in units of the spread. You divide by the spread because an effect is easy to detect only when it is large next to the noise it must stand out from.
4. The four are the effect size, the sample size, the significance level and the power. Raising the sample size raises the power; making the level stricter lowers the power.
5. An underpowered study is one with a small chance of catching the effect it looks for. A not-significant result from it is weak evidence, because the study would likely have stayed quiet whether or not the effect was real.
6. Halving the effect size you want to detect multiplies the number of units needed by four, because the sample size grows as the square of one over the effect size.
:::

## Problems

::: answer exr:f4-15-power-to-beta
1. $\beta = 1 - 0.80 = 0.20$. 2. $\beta = 1 - 0.50 = 0.50$, so a miss is as likely as a catch. 3. power $= 1 - 0.35 = 0.65$.
:::

::: solution exr:f4-15-power-to-beta
The power and $\beta$ add to one, because the test either catches a real effect or misses it. So a power of 0.80 gives $\beta = 0.20$, a power of 0.50 gives $\beta = 0.50$, which is a coin toss, and $\beta = 0.35$ gives a power of $1 - 0.35 = 0.65$.
:::

::: answer exr:f4-15-standardise
1. $6 / 12 = 0.5$. 2. $3 / 2 = 1.5$. 3. The first effect, 0.5, is harder to detect, because it is smaller next to its spread.
:::

::: solution exr:f4-15-standardise
The effect size is the difference over the standard deviation. The first is $\qty{6}{g} / \qty{12}{g} = 0.5$ and the second is $\qty{3}{mm} / \qty{2}{mm} = 1.5$. The smaller effect size, 0.5, is the harder to detect, because the gap is small next to the spread, so it needs a larger sample to show up.
:::

::: answer exr:f4-15-rule-of-16
1. $16 / 0.8^2 = 16 / 0.64 = 25$. 2. $16 / 0.4^2 = 16 / 0.16 = 100$. 3. $16 / 0.2^2 = 16 / 0.04 = 400$.
:::

::: solution exr:f4-15-rule-of-16
Put each effect size into $n = 16 / \delta^2$. For 0.8, $0.8^2 = 0.64$ and $16 / 0.64 = 25$. For 0.4, $0.4^2 = 0.16$ and $16 / 0.16 = 100$. For 0.2, $0.2^2 = 0.04$ and $16 / 0.04 = 400$. Each halving of the effect size multiplies the sample by four.
:::

::: answer exr:f4-15-why-standardise
1. Because how easy an effect is to detect depends on the spread as well as the shift, and the two treatments may act on quantities with different spreads. 2. The standard deviation of each measurement. 3. The effect size.
:::

::: solution exr:f4-15-why-standardise
A shift of 5 units on a quantity that scatters by 50 units is an effect size of 0.1, while a shift of 2 units on a quantity that scatters by 1 unit is an effect size of 2, far easier to detect in a study of the same size. So the raw shift does not settle which is easier; you need the standard deviation of each, and the quantity that settles it is the effect size, the shift in units of the spread.
:::

::: answer exr:f4-15-direction
1. The power rises. 2. The power falls. 3. The power rises.
:::

::: solution exr:f4-15-direction
A larger sample narrows the two curves, so more of the effect curve falls past the line and the power rises. A stricter level moves the line out, which hands more of the effect curve to the missed-effect side, so the power falls. A larger true effect pulls the two curves apart, so the power rises.
:::

::: answer exr:f4-15-read-curve
1. About 0.2. 2. About 64 in each group. 3. The power cannot pass one, and the standard error falls only with the root of the sample size, so each added unit sharpens the means less than the one before.
:::

::: solution exr:f4-15-read-curve
At a group of 10 the curve sits low, at a power of about 0.2, so the study would miss the effect four times in five. The curve crosses the target of 0.80 at a group of about 64. It flattens for two reasons. The spread of a mean shrinks only with the root of the sample size, so each later unit sharpens the means less. And the power is a chance, so it cannot pass one: when almost all of the effect curve is past the line, little is left to gain.
:::

::: answer exr:f4-15-plan-two-group
1. $\delta = \qty{3}{g} / \qty{6}{g} = 0.5$. 2. $n = 16 / 0.25 = 64$ in each group. 3. Total $2 \times 64 = 128$. To keep 64 after losing one in ten, start with $64 / 0.9 = 71.1$, so 72 in each group and 144 in all.
:::

::: solution exr:f4-15-plan-two-group
The effect size is the worthwhile difference over the spread, $\qty{3}{g} / \qty{6}{g} = 0.5$. The rule of sixteen gives $n = 16 / 0.5^2 = 16 / 0.25 = 64$ in each group, so 128 units in all. If one unit in ten is lost, nine in ten stay, so you need $0.9$ of the starting number to be at least 64. That gives $64 / 0.9 = 71.1$, rounded up to 72 in each group, 144 in all. Adding a tenth to 64 gives only 71, and nine tenths of 71 is 63.9, a little short.
:::

::: answer exr:f4-15-square-law
1. $256$ in each group. 2. $16$ in each group. 3. The sample size grows as the square of one over the effect size.
:::

::: solution exr:f4-15-square-law
An effect size of 0.25 is half of 0.5, and the sample grows as one over the square of the effect size, so it needs $4 \times 64 = 256$ in each group. An effect size of 1.0 is twice 0.5, so it needs $64 / 4 = 16$ in each group. The tie is that $n$ is proportional to $1 / \delta^2$.
:::

::: answer exr:f4-15-solve-for-delta
1. $\delta = \sqrt{16 / 25} = \sqrt{0.64} = 0.8$. 2. $\delta = \sqrt{16 / 100} = \sqrt{0.16} = 0.4$. 3. It should gather more units, accept a lower power, or not run the study.
:::

::: solution exr:f4-15-solve-for-delta
Rearranging $n = 16 / \delta^2$ gives $\delta = \sqrt{16 / n}$. With 25 in each group, $\delta = \sqrt{0.64} = 0.8$, so the laboratory can detect only a large effect. With 100 in each group, $\delta = \sqrt{0.16} = 0.4$, a smaller one. If the effect it cares about is smaller than 0.8, then 25 in each group leaves too little power, so it must gather more units, settle for a lower power, or decide the study is not worth running.
:::

::: answer exr:f4-15-interpret-null
1. Reading "not significant" as "no effect", which confuses absence of evidence with evidence of absence. 2. With 6 in each group the power against a modest effect is small, so no significant difference was the likely outcome whether or not the drug works. 3. The effect size with its confidence interval, and the power the trial had against the smallest effect worth finding, so a reader can see what effects are still consistent with the data.
:::

::: solution exr:f4-15-interpret-null
A trial of 6 in each group has a power of only about 0.1 against a medium effect of 0.5, so a not-significant result is the likely outcome whether or not the drug works, and it says little about which is true. Concluding that the drug does not work treats a silent underpowered study as proof of no effect, which is the confusion of absence of evidence with evidence of absence. The authors should report the estimated effect with a confidence interval, which would show a wide range of effects still consistent with their data, and state the power the trial had against the smallest effect worth finding.
:::

::: answer exr:f4-15-target-power
1. It raises the number of units needed. 2. A trial of a treatment for a serious disease, or a safety screen where missing a real harm is costly. 3. A power of 1 would need an endless supply of units, because some chance of a miss always remains.
:::

::: solution exr:f4-15-target-power
Raising the target power moves the aim further up the power curve, which takes a larger sample, so the number needed rises, by about a third: the 16 of the rule becomes about 21. The higher target is worth its cost where a miss would be serious, such as a trial for a dangerous disease or a screen for a harmful side effect. No study aims for a power of 1, because the two curves always overlap, so no finite sample removes the chance of a miss outright.
:::

::: answer exr:f4-15-pilot
1. A small pilot study, or published data on the same measurement. 2. The real power falls below the planned power, so the study is underpowered. 3. A pilot gives a cheap estimate of the spread and checks the procedure before many units are committed.
:::

::: solution exr:f4-15-pilot
You can put a number on the spread from a small pilot study of your own, or from past or published data on the same measurement. If the true spread is larger than the value you planned with, the standard error is larger, the effect size is effectively smaller, and the real power drops below the target. A small pilot is a sensible first step, because it estimates the spread and shakes out faults in the method at a low cost before the full trial.
:::

::: hint exr:f4-15-derive-square
Put $c\delta$ in place of $\delta$ in $n = 16 / \delta^2$ and pull the factor $c$ out of the square. Then set $c = 1/2$ and see what happens to $n$.
:::

::: answer exr:f4-15-derive-square
Replacing $\delta$ by $c\delta$ gives $n' = 16 / (c\delta)^2 = (16 / \delta^2) / c^2 = n / c^2$. With $c = 1/2$, $n' = n / (1/4) = 4n$, so halving the effect size multiplies the sample by four. In words, a smaller effect must stand out against the same spread, which needs a sharper mean, and the standard error falls only with the root of the sample, so the sample must grow as the square of one over the effect size.
:::

::: hint exr:f4-15-design-trial
The four to settle are the significance level, the target power, the effect size and the sample size. Fix the level at five in a hundred and the power at 0.80 by convention, get the effect size from the worthwhile difference over the spread, then solve for the sample size with the rule of sixteen.
:::

::: answer exr:f4-15-design-trial
A good answer fixes the significance level at five in a hundred and the target power at 0.80 by convention, sets the effect size from the smallest worthwhile lift in mass over the spread, and solves for the sample size. For a \qty{40}{g} lift against a \qty{80}{g} standard deviation the effect size is $40 / 80 = 0.5$, so the rule gives $n = 16 / 0.25 = 64$ chickens in each group. It reports the whole calculation in the plan, before the trial, so that the number of birds is justified in advance and cannot be chosen to suit the result.
:::

::: hint exr:f4-15-critique
Find the group sizes, then use $\delta = \sqrt{16 / n}$ to see the smallest effect the study could catch at a power of 0.80. If that effect is larger than the one the study hoped to find, the study never had a fair chance.
:::

::: answer exr:f4-15-critique
A strong critique reads off the group sizes, uses $\delta = \sqrt{16 / n}$ to find the smallest effect the study could detect at a power of 0.80, and compares it with the effect the study set out to find. If the detectable effect is the larger, the study was underpowered and its silence is no evidence of no effect. The rewrite states the effect size with a confidence interval, notes the low power, and concludes only that the study could not settle the question, not that the effect is absent.
:::

::: hint exr:f4-15-own-estimate
Make a few trial measurements to judge the spread, name the smallest difference that would matter to you, divide to get the effect size, and put it into $n = 16 / \delta^2$. Then ask whether that many units is within your reach.
:::

::: answer exr:f4-15-own-estimate
A good answer names a smallest worthwhile difference, estimates the spread from a few trial measurements, divides to get the effect size, and uses $n = 16 / \delta^2$ to find the number needed in each group. It then judges that number against what the reader could gather, and if it is out of reach, uses $\delta = \sqrt{16 / n}$ with the largest group that is feasible to state the smallest effect the study could detect instead.
:::
