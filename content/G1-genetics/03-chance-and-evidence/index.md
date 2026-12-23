---
title: Chance and evidence
---

::: figure fig:g1-03-opening-plate {fig=g1-03-opening-plate width=1 alt="Two tall bars for Mendel's count of 7,324 pea seeds. The left bar, round seeds, reaches 5,474; the right bar, wrinkled seeds, reaches 1,850. A faint dashed line is drawn across each bar at the height a clean three to one split would give: 5,493 for round and 1,831 for wrinkled. The observed bars sit a little below and a little above the dashed lines, close but not exact. A label on the right reads observed 5,474 to 1,850, a ratio of 2.96 to 1. Below, a short note: the count is near three to one, but not on it."}
In 1866 Gregor Mendel reported 7,324 seeds from self-fertilised hybrid pea plants: 5,474 round and 1,850 wrinkled [@mendel1866]. A clean three-to-one split would give 5,493 and 1,831. The count is close, but it is not exactly three to one. No real count ever is.
:::

In 1866 Gregor Mendel published a count that still teaches every geneticist their trade. He had crossed pea plants that made round seeds with plants that made wrinkled ones, and let the hybrid offspring fertilise themselves. Then he counted the seeds they bore: 5,474 round and 1,850 wrinkled, a ratio of 2.96 to 1 [@mendel1866]. He read this as three to one, and Chapter 2 shows why a cross of this kind gives close to that figure. But the count is not three to one on the nose. It cannot be. A whole number of seeds can rarely be split into exact thirds and quarters, and chance moves each count a little.

This is the problem of the whole chapter. A theory predicts a ratio. A count never lands on it exactly. So a grower may report 85 round seeds and 15 wrinkled, not the 75 and 25 that three to one predicts. You must then decide. Is that gap the ordinary jitter of chance, so the three-to-one theory still stands? Or is it too large to blame on chance, so the theory is wrong? You cannot answer by eye. You need a rule that turns a count and a ratio into a single number, and a number that tells you when the gap is too large.

The tools that do this are the tools of probability. You will meet them in the order a geneticist needs them. First, two rules that give the chance of an outcome in a cross. Then a way to turn a ratio into the numbers you expect to count. Then a law for how much a small family count should jump about. Last, a test that weighs a whole count against a ratio and reports whether it fits. At the end you will turn the test on Mendel's own figures, and meet a famous and still unsettled claim: that Mendel's counts fit their ratios too well to be the work of chance.

## Goals

After this chapter you can:

- use the product rule and the sum rule to find the chance of an outcome in a cross;
- turn a ratio and a total into the numbers you expect to count;
- use the binomial distribution to find the chance of a given count in a family of fixed size;
- state a null hypothesis for a cross, and compute a chi-square number that weighs a count against a ratio;
- find the degrees of freedom, compare the chi-square with a critical value, and say in plain words what the result does and does not show;
- explain Fisher's 1936 argument that Mendel's counts fit too well, and say why the matter is still debated.

## Are you ready?

Answer these five questions first. If an answer does not come, read the place named after the question again. The answers are at the start of the solutions.

::: check chk:g1-03-ready
1. What is the probability of an event, and what are the largest and smallest values a probability can take? (Math 3.0, Volume S21.)
2. A single hybrid pea plant is self-fertilised. Chapter 2 shows that its seeds come close to three round for every one wrinkled. Where does this three-to-one ratio come from? (Chapter 2.)
3. When sex cells form, each carries one member of each pair of factors, chosen at random. Which cell division does this, and in which volume did you meet it? (Volume C1, and Volume S13.)
4. A cross is expected to give offspring in the ratio 9 : 3 : 3 : 1. What fraction of the offspring does each part stand for, and do the four fractions add to one? (School mathematics.)
5. You toss a fair coin twice. What is the chance of two heads, and why do you multiply rather than add? (Math 3.0, Volume S21.)
:::

## The map of the chapter

The way through the chapter is in @fig:g1-03-chapter-map. It follows one question: when does a count fit a ratio? You build the probability of a single outcome, then the numbers a ratio predicts, then the spread of a small count, and only then the test that decides. The last two stops stand back from the test and ask what it can be trusted to show.

::: figure fig:g1-03-chapter-map {fig=g1-03-chapter-map width=0.9 alt="A path with seven stops, left to right, each with a small icon. Two rules of chance: two branches joined, one multiplied and one added. Expected numbers: a ratio three to one turning into a count. Counting a family: a row of four seeds, some filled. When does a count fit: a balance weighing a count against a ratio. Degrees of freedom and a critical value: a curve with a line cutting its tail. Fisher's claim: a fit so close it looks suspicious. The last stop stands apart and asks what the test shows."}
Seven stops. The first three build the probability a cross needs. The fourth and fifth are the chi-square test itself. The sixth turns the test on Mendel's data, and the last weighs what a test of fit can honestly claim.
:::

## Predict

Write your answers to these two questions on paper before you read on, and keep the paper. A wrong guess is useful: you will know the moment when you change your mind.

1. A three-to-one cross gives 100 offspring. Chance predicts about 75 of one kind and 25 of the other. A grower counts 85 and 15. Is that gap small enough to blame on chance, so the three-to-one theory still stands, or large enough to doubt it? Write yes or no, and a reason.
2. Suppose Mendel had repeated one of his counts a hundred times. Over those hundred counts, how close to exactly three to one should the results come on average? Is it possible for a set of counts to come too close to the ratio?

@sec:when-does-a-count-fit answers the first question, and @sec:fishers-claim answers the second.
