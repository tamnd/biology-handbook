---
title: Two kinds of mistake
---

Once you decide with a line, you can be wrong in two ways, and they are not the same. You can raise a false alarm: call a result significant when the treatment did nothing, so you chase an effect that is not there. Or you can miss a real effect: call a result not significant when the treatment does work, so you drop something that would have helped. A test cannot rule out both at once. The line you draw trades one against the other, and knowing which mistake you are guarding against is half of using a test well.

Lay the truth against your decision and the two mistakes fall out of the grid. The truth is one of two states you cannot see: the treatment does nothing, or it does something. Your decision is one of two calls you make from the p value: significant, or not significant. Four boxes follow, two right and two wrong. @fig:f4-10-truth-decision names each box.

::: figure fig:f4-10-truth-decision {fig=f4-10-truth-decision width=0.9 alt="A two-by-two table. The two columns are the unseen truth: no real effect on the left, a real effect on the right. The two rows are your decision from the p value: call it significant in the top row, call it not significant in the bottom row. The top-left box, no real effect but called significant, is shaded and labelled type one error, a false alarm. The bottom-right box, a real effect but called not significant, is shaded and labelled type two error, a missed effect. The top-right box, a real effect called significant, reads correct, a hit. The bottom-left box, no effect called not significant, reads correct. A note under the table reads a tighter line cuts false alarms but misses more real effects."}
The truth against your decision. The two shaded boxes are the two mistakes: a false alarm when you call a dead treatment significant, and a missed effect when you call a live treatment not significant. A tighter line makes false alarms rarer and missed effects more common; a looser line does the reverse.
:::

The false alarm has a name and a known ceiling.

::: definition def:f4-10-type-i-error (Type I error)
A **type I error** is a false alarm: you call a result significant when the treatment does nothing. The significance level $\alpha$ you chose is the ceiling on its rate. With $\alpha = 0.05$, if the treatment does nothing, at most about 1 test in 20 will cross the line by chance and raise a false alarm. The level is both the line you draw and the highest rate of this mistake you accept.
:::

For the permutation test of Chapter 9 you can prove that the line holds. The proof needs no named shape for the data. It needs only that the labels are arbitrary when the treatment does nothing.

::: proposition prop:f4-10-false-alarms (The false alarms of a permutation test)
Let the treatment do nothing, so that a shuffle of the labels does not change the chances of the measurements. Work out the permutation p value from all shuffles, and call a result significant when its p value is at most $\alpha$. Then the chance of a false alarm is at most $\alpha$.
:::

::: proof
Fix the pooled measurements and let $N$ be the number of shuffles. Give each shuffle a rank: the number of shuffles whose statistic is at least as large as its own. The p value of a shuffle is its rank divided by $N$. Look at the shuffles with a rank of at most $\alpha N$, and take one with the smallest statistic among them. Its rank counts all of them, ties included, so there are at most $\alpha N$ of them. So at most a share $\alpha$ of the shuffles fall on the significant side of the line. The treatment does nothing, so your real result is as likely to be any one of the shuffles as any other. So its chance to be on that side is at most $\alpha$, whatever the pooled measurements were.
:::

::: lean prop:f4-10-false-alarms
:::

The words "at most" matter in a small study. Three roots against three give 20 deals, so a two-sided p value there cannot fall below 2 in 20, or 0.10. At the line of 0.05 that test raises no false alarm, but it can find no effect either.

The missed effect has a name too, and a rate you can shape but not read off a single number.

::: definition def:f4-10-type-ii-error (Type II error)
A **type II error** is a missed effect: you call a result not significant when the treatment does work. Its rate depends on how large the real effect is, how much the measurements vary, and how many units you measured. The chance of catching a real effect instead of missing it, the opposite of a type II error, is called the power of the test. A small study of a small effect has low power and misses real effects often.
:::

The two rates pull against each other through the line. Move the line tighter, to $\alpha = 0.01$, and false alarms grow rarer, because chance crosses the tighter line less often. But the same tighter line is harder for a real effect to cross too, so missed effects grow more common and power falls. Move the line looser and the trade runs the other way. You cannot make both mistakes rare by moving the line; you can only shift weight from one to the other. The one honest way to cut both at once is to gather more data, which sharpens the whole test and pushes real effects clear of the line without raising the false-alarm rate.

::: example ex:f4-10-which-mistake (Which mistake costs more?)
A screen tests a thousand compounds to find the few that slow a cancer cell, and every hit will go on to a second, harder test. Here a false alarm is cheap, because the second test will drop it, but a missed effect is dear, because a real drug thrown out now is gone for good. So you set a loose line to keep power high and let some false alarms through. Now picture the last trial before a drug reaches patients. A false alarm here sends a useless drug into use, which is dear, so you set a tight line and accept that a weak real effect might be missed. Same test, opposite lines, because the costs of the two mistakes swapped.
:::

This is why a report gives more than a single p value. A result that is not significant does not say the treatment does nothing; it may say the study was too small to catch a real effect, a missed effect rather than a true blank. To tell the two apart you look at the size of the effect and its interval. A narrow interval around a small effect says the treatment does little. A wide interval that runs from a large effect down to zero says the study could not tell, and the right reading is not proven either way, not proven absent. Chapter 15 returns to this when it asks how many units you need to give a test enough power.

::: check chk:f4-10-name-mistakes
A test calls a result significant. Two states of the world could lie behind that call: name the one that makes the call correct and the one that makes it a type I error. Then do the same for a result called not significant.
:::

::: check chk:f4-10-tighten
A laboratory moves its line from $\alpha = 0.05$ to $\alpha = 0.01$. Say what happens to the rate of false alarms and to the rate of missed effects, and name the one change that would lower both at once.
:::
