---
title: Variation is the news
---

::: figure fig:f4-07-opening-plate {fig=f4-07-opening-plate width=1 alt="Many leaves of one kind of plant, grouped into columns by length along a base line, with the shortest leaves on the left and the longest on the right. Each column is a stack of small leaf shapes, one for each leaf of that length, and the columns form a single mound, low at the two ends and tallest in the middle. A solid vertical line marks the mean length under the tallest column. A bracket reaches one step to each side of the mean and is labelled most leaves lie within one standard deviation of the mean. A note to the side reads the leaves are all the same kind, grown together, yet no two are the same length, and the spread is the news."}
Leaves of one kind, grown together, grouped by length. The lengths are made up for this chapter. No two are the same, and the lengths pile up near a middle value with fewer at the ends. That spread is not noise in the ruler. It is a real property of the living group, and this chapter is about how to measure it.
:::

Measure the length of fifty leaves from one tree and you will not get fifty copies of one number. You will get fifty different numbers, piled up near a middle value, with a few short leaves and a few long ones at the ends. Measure the resting heart rate of thirty people the same age, or the mass of the mice in one litter, or the number of eggs in a clutch, and the same thing happens. Living things of one kind, treated the same, still differ from each other. This spread is the first fact of biological data, and a beginner meets it as a nuisance: it gets in the way of seeing the effect. This chapter asks you to turn that round. The spread is not in the way of the news. For a biologist, the spread often is the news.

Think of what the spread tells you. It says how alike or how varied a group is, which is a fact about the living world worth knowing on its own. It sets the scale against which you judge a difference between groups: a gap of \qty{2}{cm} between two kinds of leaf means one thing if leaves of one kind vary by a millimetre and another thing if they vary by five centimetres. And it does not go away when you gather more data. The mean of a large sample sits closer to the truth than the mean of a small one, but the spread of the individuals stays about the same however many you measure, because it belongs to the living things, not to your effort. That last point is the hinge of this chapter and the one most often missed.

So you need a number that says how spread out a set of measurements is. The range, the gap from the smallest to the largest, is the first thing anyone reaches for, and it is weak, because it rests on the two most extreme values and throws the rest away. The measure the whole subject is built on is the standard deviation, which asks how far a typical measurement sits from the mean. This chapter builds it from the ground, in three steps, the deviation, the variance and its root, and then shows what it does and does not do. The school formula is behind you, from Volume S25 and from math3:S22. Here you learn what the number means for a group of living things.

## Goals

After this chapter you can:

- say why the spread of a set of measurements is a fact worth reporting, not a nuisance to hide;
- work out the deviation of each measurement from the mean, and say why the deviations add to zero;
- build the variance as the mean squared deviation, and say why the deviations are squared before they are added;
- take the standard deviation as the root of the variance, read it off a histogram, and give its units;
- say why the standard deviation of the individuals does not shrink as the sample grows, and tell it apart from the standard error of the next chapter;
- use the coefficient of variation to compare the spread of two groups measured on different scales.

## Are you ready?

Answer these five questions first. If an answer does not come, read the place named after the question again. The answers are at the start of the solutions.

::: check chk:f4-07-ready
1. Work out the mean of these five numbers: 8, 9, 10, 11, 12. (Volume S25.)
2. What does it mean to square a number, and is the square of a negative number positive or negative? (School mathematics.)
3. What is the square root of 9, and roughly what is the square root of 2? (School mathematics.)
4. A set of leaf lengths is measured in centimetres. In what units is a length, and in what units is a length multiplied by a length? (math3:S22.)
5. You measure the mass of ten mice and then of a thousand mice of the same kind. Which mean do you trust to sit closer to the true average mass, and why? (Volume S25.)
:::

## The map of the chapter

The way through the chapter is in @fig:f4-07-chapter-map. The first stop makes the case that the spread is worth a measure of its own. The next two build that number in two steps, the variance and then the standard deviation. The last two say what the number does: that it holds steady as the sample grows, and how to compare it across groups of different size.

::: figure fig:f4-07-chapter-map {fig=f4-07-chapter-map width=0.9 alt="A path with five stops, left to right, each with a number and a small icon. One, spread is the point, a row of dots of different heights. Two, the deviation and the variance, an arrow from a dot to a centre line with a small square on it. Three, the standard deviation, a square root sign over that square. Four, spread does not shrink, a coarse histogram over a fine one of the same width. Five, comparing spreads, a mouse beside an elephant with equal percent tags. The first stop makes the case for the spread, the next two build the number, and the last two put it to work."}
Five stops, in the order you meet them. You make the case for the spread in @sec:spread-is-the-point, build the variance in @sec:the-deviation-and-the-variance, take its root in @sec:the-standard-deviation, see why it holds steady in @sec:spread-does-not-shrink, and compare spreads across scales in @sec:comparing-spreads.
:::

## Predict

Write your answers to these two questions on paper before you read on, and keep the paper. A wrong guess is useful: you will know the moment when you change your mind.

1. You measure the wing length of ten sparrows and work out a standard deviation of \qty{3}{mm}. A friend measures a thousand sparrows of the same kind in the same wood. Do you expect the friend's standard deviation to be much smaller than yours, about the same, or much larger? Write your answer and one reason.
2. Two groups have the same mean mass. One is a litter of mice, the other a herd of elephants. Someone says the elephants vary more, because their masses differ by hundreds of kilograms while the mice differ by a few grams. Is that a fair way to compare how varied the two groups are? Write yes or no, and one reason.

@sec:spread-does-not-shrink answers the first question, and @sec:comparing-spreads answers the second.
