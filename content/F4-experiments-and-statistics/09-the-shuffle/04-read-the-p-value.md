---
title: Read the p value
---

The null distribution tells you what gaps chance produces on its own. Your result is a gap of 9 millimetres. The question the test set out to answer is now a counting job: how many of the twenty deals give a gap as wide as 9 millimetres, or wider? The share of the deals that reach that far is the p value, the one number the test hands back. It is the chance, were the fertiliser doing nothing, of a split as extreme as the one you saw. A small share says your result is hard to get by the luck of the split; a large share says it is the kind of gap the split throws up often.

Count from the null distribution. Reading the tally, one deal gives a difference of plus 9 and no deal gives more, because plus 9 is the widest gap any split can produce. So one deal out of twenty reaches as far as your result in the treated-ahead direction. The share is one in twenty, which is 0.05. This is the p value when you count only the deals that favour the treated group, the deals with a difference of plus 9 or more. A count that looks at one direction is a one-sided p value, and @fig:f4-09-p-value-tail shades the single bar it counts.

::: figure fig:f4-09-p-value-tail {fig=f4-09-p-value-tail width=1 alt="Two copies of the same null-distribution histogram, side by side, each with bars at minus nine to plus nine millimetres of heights one, one, two, three, three, three, three, two, one, one. The left copy, headed one-sided, shades only the far right bar at plus nine and is labelled one deal in twenty, p equals 0.05. The right copy, headed two-sided, shades both end bars, at plus nine and minus nine, and is labelled two deals in twenty, p equals 0.10. The arrow marking the observed result sits above the plus nine bar in both copies."}
The p value is the shaded share of the deals. Counting only the deals that favour the treated group, the one-sided p value is one deal in twenty, 0.05. Counting the deals as wide in either direction, the two-sided p value is two deals in twenty, 0.10.
:::

Whether you count one direction or both is a choice you must make before you look, and it turns on the question you asked. If you set out to test whether the fertiliser lengthens roots, a control group that beat the treated group would not support your claim, so you count only the treated-ahead tail: a one-sided p value of 0.05. If you set out to test whether the fertiliser changes roots at all, in either direction, then a gap of 9 millimetres the other way would be as telling, so you count both tails. The null distribution gives one deal at plus 9 and one at minus 9, two deals out of twenty, a two-sided p value of 0.10.

::: check chk:f4-09-count-tail
Suppose your result had been a difference of plus 7 millimetres instead of plus 9. Using the tally in @sec:build-the-null-by-shuffling, count the deals with a difference of plus 7 or more and give the one-sided p value. Then count the deals with a difference of 7 or more in either direction and give the two-sided p value.
:::

The two-sided count is the safer default, because it does not lean on a direction you might have talked yourself into after seeing the data. Decide the side from the question, write it down before the test, and report which side you used, so a reader can judge the number. Reporting a one-sided p value without having fixed the direction in advance is a way to make a result look twice as strong as it is, and a reader cannot catch it from the number by itself.

One feature of this small experiment is worth holding on to. The smallest p value three roots against three roots can ever give is one in twenty, 0.05, because the widest possible gap is reached by exactly one deal. No split of three against three can hand you a one-sided p value below 0.05, however cleanly the roots sort. A sample this small cannot produce strong evidence on its own, no matter how the result falls, and the permutation test shows you that limit plainly: it is the size of the smallest tail the deals allow. To get a smaller p value you need more units, which gives more deals and so a finer tail. @sec:how-many-shuffles takes up what happens when the deals grow past the point where you can list them.

::: example ex:f4-09-read-the-answer (Reading the result in plain words)
The experiment gave a difference of 9 millimetres, treated ahead. The one-sided permutation p value is 0.05: if the fertiliser did nothing, one split in twenty would hand you a gap this wide by chance on its own. That is weak evidence, at the floor of what three against three can give. You would not claim the fertiliser works on this result; you would say it points that way and run a larger trial. The test did its job, which is not to declare a winner but to put an honest number on how easily chance could have made the gap you saw.
:::
