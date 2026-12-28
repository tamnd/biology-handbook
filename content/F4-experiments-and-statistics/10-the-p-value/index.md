---
title: The p value
---

::: figure fig:f4-10-opening-plate {fig=f4-10-opening-plate width=1 alt="A single mound-shaped curve rising in the middle and falling to both sides, drawn over a horizontal line of differences that reads no gap at the centre and runs to a larger gap at the right. The curve is the set of differences you would see if the treatment did nothing, the result of shuffling the labels many times as in the shuffle of the chapter before. A tall vertical line stands far out in the right tail, headed the gap you saw. The small area of the curve beyond that line, out in the tail, is shaded and labelled the p value, and the matching area in the left tail is shaded too. A banner across the top asks if the treatment did nothing, how often would chance on its own give a gap this far out. Four small notes along the bottom, each with a cross, read it is not the chance the treatment did nothing, not the chance the result was luck, not how big the effect is, and not a yes or a no on its own."}
The p value is the shaded sliver in the tail: if the treatment did nothing, the share of shuffles that would land a gap at least as far out as the one you saw. That is all it is. The four notes with a cross along the bottom are the four things people read into it that it does not say. This chapter builds the p value from the null distribution of the chapter before, then draws the line between what it tells you and what it does not.
:::

You ran the shuffle. In Chapter 9 you took a difference between two groups, a drug group and a control, then you shuffled the labels many times and worked out the difference each time with no real split between the groups. The spread of those shuffled differences is the null distribution: the gaps that chance on its own throws up when the treatment does nothing. Your real gap sat somewhere on that spread. If it sat near the middle of the bulk, chance could make a gap like it with ease. If it sat far out in the tail, chance makes a gap like it only rarely. The p value puts a number on how far out your gap sits.

The number is a probability, and it answers one precise question: if the treatment did nothing, how often would chance on its own give a result at least as far from no effect as the one you saw? A small p value says that chance on its own would rarely reach so far, so the data sit badly with the idea of no effect. A large p value says that chance on its own reaches that far often, so the data sit well enough with no effect, and you have found no reason to rule it out.

That one sentence is worth more than the rest of the chapter, because almost every misuse of the p value comes from reading it as the answer to a different question. It is not the probability that the treatment did nothing. It is not the probability that your result was luck. It is not a measure of how large the effect is. It does not, on its own, tell you to act or not to act. Each of these is a real question, and each one matters, and the p value answers none of them. Half of this chapter builds the number, and half holds the line against these four readings [@wasserstein2016].

The p value also carries a line drawn beside it: a level, fixed before you look, below which you agree to call a result surprising. That line, and the two kinds of mistake you can make at it, and the reason a surprising result can still be wrong when the thing you look for is rare, are the rest of the chapter. By the end you can state what the number is, say what it is not, and read a claim of a significant finding with a clear head.

## Goals

After this chapter you can:

- say in one sentence what a p value is, as a probability worked out on the assumption that the treatment does nothing;
- name three things a p value is not, and say why each reading goes wrong;
- choose a significance level before you look at the data, and say what a significant result does and does not mean;
- name the two kinds of mistake a test can make, and read a table of the truth against your decision;
- explain why many significant findings are false when the effect you look for is rare.

## Are you ready?

Answer these five questions first. If an answer does not come, read the place named after the question again. The answers are at the start of the solutions.

::: check chk:f4-10-ready
1. Two groups of mice have mean resting heart rates of 300 and 320 beats a minute. What is the difference between the groups, and in which direction? (Volume F4, Chapter 2.)
2. You toss a fair coin and it lands heads. Out of many tosses, what share land heads, and what does a probability of 0.05 mean as a share out of a hundred? (Volume F4, Chapter 3.)
3. In Chapter 9 you shuffled the group labels many times and worked out the difference each time. What did the spread of those shuffled differences stand for? (Volume F4, Chapter 9.)
4. A test for a disease is positive in 99 of 100 people who have it. Does that tell you the share of people with a positive test who have the disease? Say why or why not. (School mathematics.)
5. A histogram shows the heights of a thousand plants. How do you read off the share of plants taller than a given height from the picture? (Volume F4, Chapter 7.)
:::

## The map of the chapter

The way through the chapter is in @fig:f4-10-chapter-map. The first stop builds the number from the null distribution you already have. The second holds it against the readings it cannot bear. The third draws the line of significance, the fourth names the two mistakes at that line, and the last shows why a significant result can still be false.

::: figure fig:f4-10-chapter-map {fig=f4-10-chapter-map width=0.9 alt="A path with five stops, left to right, each with a number and a small icon. One, what the p value is, a mound with a shaded tail. Two, what it is not, the same mound with a cross through a wrong label. Three, the line you draw, a mound with a vertical line cutting off the tail. Four, two kinds of mistake, a small two-by-two grid. Five, when significant is still wrong, a tree splitting into branches. The first stop builds the number, the second guards its meaning, and the last three put it to work."}
Five stops, in the order you meet them. You build the number in @sec:what-the-p-value-is, guard its meaning in @sec:what-it-is-not, draw the line of significance in @sec:the-line-you-draw, name the two mistakes in @sec:two-kinds-of-mistake, and see why a significant result can be false in @sec:the-base-rate.
:::

## Predict

Write your answers to these two questions on paper before you read on, and keep the paper. A wrong guess is useful: you will know the moment when you change your mind.

1. A study reports a p value of 0.03. Is 0.03 the probability that the treatment did nothing? Write yes or no, and one reason.
2. Two laboratories each test a drug and each report a p value of 0.03. The first drug was a close copy of one that already works. The second was a long shot that few expected to do anything. Are the two results equally likely to be true effects? Write yes or no, and one reason.

@sec:what-it-is-not answers the first question, and @sec:the-base-rate answers the second.
