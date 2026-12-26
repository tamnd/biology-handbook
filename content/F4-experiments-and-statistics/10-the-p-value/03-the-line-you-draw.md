---
title: The line you draw
---

The p value is a number on a sliding scale. At some point you have to act: keep the drug or drop it, run the larger trial or stop. A decision needs a line. You pick a p value small enough that you are willing to call the result surprising, and you agree in advance to treat a result below that line as a signal and a result above it as none. That line is the significance level, and it carries one letter, the Greek alpha.

::: definition def:f4-10-significance-level (The significance level)
The **significance level**, written $\alpha$, is a line you draw before you look at the data: the largest p value you will treat as surprising. A result is called statistically significant when its p value is at or below the line, $p \le \alpha$. The level in widest use is $\alpha = 0.05$, which calls a result significant when chance with no real effect would reach as far as the data in at most 1 trial in 20. The level is a choice, not a fact of the data, and you should set it to fit the cost of a false signal in the work at hand.
:::

The word significant is the most misread word in statistics, because the plain English word and the technical one pull apart. In plain English, significant means large, or important, or worth attention. In statistics it means one narrow thing: the p value fell at or below the line you chose. A significant result can be tiny, as the blood-pressure trial of @sec:what-it-is-not showed. A significant result is not proven, not certain, and not important by the mere fact of being significant. It means the data sat badly enough with no effect to cross a line you drew. Nothing more rides on the word than that.

::: pitfall pit:f4-10-significant-word
Statistically significant does not mean large, important or certain. It means the p value fell at or below the chosen level. A significant effect can be too small to matter, and a real effect can fail to reach significance in a small study. Read significant as crossed the line, and then go and look at the size of the effect and its interval to learn whether it matters.
:::

The level has to be set before you look at the data, and this is the part people skip. If you run the test, see a p value of 0.06, and then decide that 0.1 is a fine line after all, you have not chosen a level: you have chosen a result. The whole guard the line gives you comes from fixing it in advance, so that the data cannot talk you into the line that suits them. This is why a study writes its level and its plan down before it collects data, the habit of the honest report in Chapter 16. A line moved to catch the result it was meant to judge is no line.

::: example ex:f4-10-set-first (Why the line comes first)
A laboratory tests twelve drugs against a disease and sets $\alpha = 0.05$ in advance. One drug comes out at $p = 0.03$ and the rest above 0.2. Because the level was fixed first, the one result below it is a fair signal to follow up, read together with how many drugs were tried. Now picture a second laboratory that runs the same twelve, sees the lowest p value is 0.06, and then announces that it will count anything below 0.1. It has let the data set the line. Its one significant result carries none of the guard that a level fixed in advance would give, because the level was bent to fit the number it was supposed to test.
:::

Why 0.05, and not some other line? The honest answer is that it is a convention, not a law of nature. Ronald Fisher, who did more than anyone to spread the p value, suggested one in twenty as a handy line and said in the same breath that the worker should choose a level to suit the case [@fisher1925; @fisher1935]. Nothing in the mathematics makes 0.05 special. A result at 0.04 and a result at 0.06 differ little in what they say about the data, yet the line splits them into significant and not. Treating 0.05 as a wall, with truth on one side and nothing on the other, is a misuse the field is still working to undo, and @sec:the-base-rate shows why the wall misleads.

The level should fit the stakes. When a false signal is cheap, as in an early screen of many drugs where a second test will catch the mistakes, a looser line passes more candidates on. When a false signal is dear, as in a claim that will change how people are treated, a tighter line, 0.01 or smaller, holds the gate. The point is to choose the line for the cost of being wrong, and to choose it before the data arrive.

::: check chk:f4-10-significant-means
A paper reports that a diet gave a statistically significant weight loss with $\alpha = 0.05$. A reader concludes that the diet works well and the weight loss is large. Name the two things the reader has read into the word significant that it does not carry.
:::

::: check chk:f4-10-move-line
Explain in two or three sentences why deciding the significance level after seeing the p value takes away the guard the level is meant to give.
:::
