---
title: After a significant result
---

Analysis of variance answers one question: are the groups all alike, or not? A significant F says not. It does not say which groups differ from which. In the running example the F of 23 tells you the four feeds are not all the same, but it does not tell you whether feed C beat the control, whether A and B differ, or where the line falls. For that you need to compare groups in pairs, and now you are back at the many-tests problem of the first section. The difference is that the overall test has already let you in the door, and it guides how you knock on the inner ones.

The first and best move is a planned comparison. A planned comparison is a difference between groups that you named before you saw the data, because your question pointed at it. If the study was built to ask whether each feed beats the control, then the three comparisons of each feed against the control are planned, and you test only those three, not all six pairs. Planning narrows the set of tests from the full list of pairs down to the few the study was for, which keeps the pile of false-alarm chances small. The rule is to write the comparisons that matter into the plan before the experiment, so that the tests are few and chosen for a reason, not fished out of the data afterwards.

::: check chk:f4-13-planned
A trial grows plants under a control and three feeds, and its one aim is to find out whether each feed beats the control. How many comparisons does that aim call for, and why is that fewer than testing every pair of the four groups?
:::

When you must make several comparisons anyway, make each one stricter so that the whole set still carries only a one in twenty risk of a false alarm. The plainest way is the Bonferroni correction: divide the level of each test by the number of comparisons. The idea is the mirror of the first section. There you saw the false-alarm chance of a set grow with the number of tests; here you shrink each test's own chance by the same count, so the set comes back to the level you wanted.

::: example ex:f4-13-bonferroni (A corrected level for six comparisons)
Six comparisons are to share a total false-alarm risk of five in a hundred. The Bonferroni correction tests each one at $0.05 / 6 = 0.008$ in place of $0.05$. A pair is called different only when its own p value falls below $0.008$, not merely below $0.05$. Each test is now stricter, so a few of the real differences may slip through uncalled, which is the price of guarding the whole set against a false alarm.
:::

The correction trades one risk for another. Making each test stricter lowers the chance of a false alarm across the set, but it raises the chance of missing a real difference, because a true gap now has to clear a higher bar. With a few planned comparisons the bar hardly rises and the trade is easy; with all the pairs of many groups the bar rises so far that real differences are often missed. That is one more reason to plan a few comparisons rather than test every pair: fewer comparisons mean a gentler correction and more power to see what is there.

So the order of work is fixed. Plot the groups and look, as Chapter 6 taught. Run one analysis of variance to ask whether the groups differ at all. If the F is significant, go on to the comparisons you planned, correcting for how many you make. If it is not, stop: the data give you no licence to go fishing through the pairs for a difference the overall test did not find. The whole of this chapter is one guard against the oldest mistake in comparing groups, which is to keep testing until something turns up.
