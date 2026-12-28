---
title: The effect and its interval
---

Suppose the plan held, the test was fair, and it came out significant. You still have not said the thing a reader most wants to know. A p value answers one narrow question: would chance on its own, with no real effect, rarely reach as far as your data? It does not say how large the effect is, and it does not say how sure you are of its size. A drug can lower heart rate by half a beat a minute and still give a tiny p value in a large enough study. Half a beat is significant and useless. The p value cannot tell the two apart, because size is not the question it answers [@wasserstein2016].

So an honest report gives two more things beside the p value, both met earlier in this volume. The first is the effect size: how large the difference is, in the units of the thing you measured. The drug lowered heart rate by 8 beats a minute. The crop yielded 12 grams more per plant. This is the number that tells a reader whether the effect matters, and it is the number a p value hides. To plan a study, Chapter 15 divided this difference by the spread. In a report, give it first in the units you measured, because those are the units a reader can judge. The second is the confidence interval of Chapter 8, the range the true effect could sit in, given the spread and the sample size. The drug lowered heart rate by 8 beats a minute, with a 95 percent interval from 2 to 14.

@fig:f4-16-effect-interval shows why the interval carries what the p value drops. Read each effect against the line of no effect. An interval that sits well to one side of the line, and is short, says the effect is there and names its size with little doubt. A short interval hugging the line says the effect is there but small, which a significant p value by itself would have dressed up as a hit. A wide interval that runs from a large effect back across the line says the study could not tell, and the right reading is not shown either way, which is not the same as shown to be absent. This is the missed effect of Chapter 10, and the interval is how you see it, where the p value only says not significant and falls silent.

::: figure fig:f4-16-effect-interval {fig=f4-16-effect-interval width=0.9 alt="Two panels compare a bare p value with an effect and its interval. The left panel, headed the p value by itself, shows one upright mark across a horizontal line, labelled p equals 0.03 and crossed the line, with a question mark above it and the words how big, how sure. The right panel, headed the effect and its interval, plots three results as points with horizontal bars against a vertical dotted line at no effect. The first, a small effect close to the line with a narrow bar that does not touch it, is marked significant but small. The second, a large effect far from the line with a narrow bar, is marked significant and large. The third, a large effect whose wide bar stretches from well past the line back across it, is marked not significant but could be large. Above them stand the words how big and how sure."}
A bare p value against an effect with its interval. On the left the p value tells you only that the result crossed the line. On the right each effect is a point with a confidence interval, read against the line of no effect. The first effect is clear but small, the second is clear and large, and the third could be large but the study was too small to tell. The p value on its own cannot separate these three.
:::

::: example ex:f4-16-two-studies (Same p value, different worth)
Two studies test the same drug and each reports a p value of 0.03, so each crossed the line. The first measured 1,000 patients and found the drug lowers blood pressure by 1 millimetre of mercury, with a 95 percent interval from 0.1 to 1.9. The second measured 40 patients and found a drop of 12 millimetres of mercury, with an interval from 1 to 23. The p values match, yet the reports say opposite things. The first says, with some certainty, that the effect is almost too small to matter. The second says the effect may be large but the study was too small to pin it down. A reader who saw only p equals 0.03 for each would miss all of this.
:::

This is why the volume has told you, from Chapter 8 on, to give the effect and its interval first and the test second, and why every error bar must say in its caption what it is. A p value is a gate, not a measure. It tells you whether the data sit badly enough with no effect to be worth a second look. The effect size and its interval are the measure, and they are what another team needs to judge your result, to compare it with their own, and to pool it with other results later. Report the p value if you like, but never on its own, and never as though it were the size of the thing you found [@cohen1994].

::: check chk:f4-16-what-p-hides
A report says a treatment had a statistically significant effect, with no other number. Name two things a reader still cannot tell, and say which one number would supply each.
:::

::: check chk:f4-16-read-intervals
Two treatments each come out significant. The first has an effect of 3 units with an interval from 2.5 to 3.5. The second has an effect of 3 units with an interval from 0.1 to 5.9. Both intervals miss zero, so both are significant. Say what the difference between the two intervals tells you, and which result you would trust more to act on.
:::
