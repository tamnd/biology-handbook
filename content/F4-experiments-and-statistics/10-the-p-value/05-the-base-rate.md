---
title: The base rate
---

A significant result is not the same as a true one, and the gap between them depends on something the p value never sees: how often the thing you are testing for is real in the first place. This is the base rate. When you test many ideas and few of them are real, a surprising share of your significant results are false alarms, even with the line set at the usual 0.05. The p value tells you how a dead treatment would behave; it cannot tell you how many of the treatments you tested were dead to begin with. To see how far wrong a significant result can be, you have to bring that base rate in from the outside.

Follow a thousand honest tests through the grid from the last section. Suppose that, as often happens in a wide screen, only 1 idea in 10 is real, so 100 of the thousand treatments work and 900 do nothing. Set the line at $\alpha = 0.05$ and give the test a power of 0.8, which is better than many real studies reach. @fig:f4-10-base-rate counts where the thousand results land.

::: figure fig:f4-10-base-rate {fig=f4-10-base-rate width=0.9 alt="A tree that starts from a box of one thousand tested treatments and splits into two branches. The left branch holds nine hundred treatments that do nothing; it splits again into forty-five called significant, the false alarms, and eight hundred and fifty-five called not significant. The right branch holds one hundred treatments that work; it splits into eighty called significant, the true hits, and twenty missed. At the bottom, the significant results gather: eighty true hits and forty-five false alarms, one hundred and twenty-five significant results in all, of which forty-five, more than a third, are false."}
A thousand tests with a base rate of 1 real in 10, a line at $\alpha = 0.05$, and power 0.8. The 900 dead treatments give $0.05 \times 900 = 45$ false alarms. The 100 real ones give $0.8 \times 100 = 80$ true hits. So 125 results cross the line, and 45 of them, more than a third, are false.
:::

The sum is worth seeing in full, because the answer surprises most people.

::: example ex:f4-10-false-share (What share of hits are false?)
Of the 900 dead treatments, the line lets $0.05 \times 900 = 45$ through as false alarms. Of the 100 real treatments, power catches $0.8 \times 100 = 80$ and misses 20. The significant results number $45 + 80 = 125$, and the false share is

$$ \frac{45}{125} = 0.36. $$

So 36 of every 100 significant results are false, even though every test held its false-alarm rate at 5 per cent and the power was high. The 5 per cent is the share of the dead treatments that slip through, not the share of your significant results that are false. Those are different questions, and the base rate is what separates them.
:::

The lower the base rate, the worse the gap. If only 1 idea in 100 is real, the 99 dead ideas per 100 give far more false alarms than the single real one gives true hits, and most significant results are false however faithfully you held the line. This is the engine behind the finding that many published results do not hold up [@ioannidis2005]. It is not that the tests were run wrongly; it is that a field testing many long-shot ideas will fill its journals with false alarms even when every test obeys the 0.05 rule. A result from a well-grounded prediction, where the base rate is high, deserves more trust than the same p value from a blind trawl through many variables, where the base rate is low.

::: pitfall pit:f4-10-base-rate-ignored
"The result is significant at 0.05, so there is only a 5 per cent chance it is false." No. The 5 per cent is the false-alarm rate among dead treatments, not the false share among your significant results. The second number depends on the base rate, which the p value cannot see, and when the base rate is low it can be far above 5 per cent. A significant result from a low base rate can be a false alarm more often than not.
:::

Two habits follow. First, do not read the 0.05 line as a wall between true and false. It is one line on a sliding scale, and a p value just above it and one just below it carry nearly the same weight of evidence; the sharp cut is a convenience, not a fact of nature [@wasserstein2016]. Treating 0.049 as a discovery and 0.051 as nothing is a mistake the number does not support. Second, read a significant result in the light of how likely the idea was before the test. A surprising claim from a low base rate needs more than one crossing of the line; it needs the result to repeat. Replication is what drives the false share down, because a false alarm rarely strikes twice in the same place, while a real effect returns each time you look [@colquhoun2014].

::: check chk:f4-10-base-rate-count
Run a thousand tests with a base rate of 1 real in 5, a line at $\alpha = 0.05$, and power 0.8. Work out how many significant results you expect and what share of them are false.
:::

::: check chk:f4-10-raise-base-rate
Two laboratories each report a result significant at 0.05. One tested a prediction from known biology; the other screened five hundred genes with no prior reason. Say why the two results do not deserve equal trust, and name the quantity that makes the difference.
:::
