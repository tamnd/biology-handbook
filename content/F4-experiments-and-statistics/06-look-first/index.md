---
title: Look first
---

::: figure fig:f4-06-opening-plate {fig=f4-06-opening-plate width=1 alt="Two panels of the same eight measurements, each with a dashed line at the mean. The left panel, headed the bar, shows one bar rising to a mean of ten with an error bar on top, so the group looks like a single middling lump. The right panel, headed the data, shows every one of the eight points plotted up the same scale. Four points sit low, near three to five, and four points sit high, near fifteen to seventeen, with nothing in the middle. The mean of ten falls in the empty gap between the two clumps, where no measurement lies. The bar hid the split that the points reveal."}
The same eight numbers, drawn two ways. The eight numbers are made up for this chapter. On the left a bar rises to the mean and stops, so the group looks like one middling lump. On the right every point is drawn, and the group turns out to be two clumps with a gap where the mean sits. The bar did not lie about the mean. It hid the shape. This chapter is about looking at the shape before you do anything else.
:::

You have a set of measurements: the root lengths of a tray of seedlings, the resting heart rates of a group of mice, the yield of a row of plots. The first thing most people do is work out the mean and move on. The mean is one number, and one number cannot carry the shape of the data. Two groups with the same mean can be alike, or they can be as different as a tight cluster and a pair of far-apart clumps. You cannot tell which from the mean, and you cannot tell from a bar chart that shows only the mean. You have to draw the data and look.

This is the plainest habit in the whole subject, and the one most often skipped. Before any test, before any p value, you plot the measurements and look at them with your own eyes. The plot shows you three things at once that no single number holds: where the middle of the data sits, how far the values spread around it, and whether any value sits far out on its own. It also shows the thing a bar can never show, the shape: one hump or two, even or lopsided, bunched or spread.

The reason to look first is not tidiness. A test you run on data you have not seen can give a clean answer to the wrong question. If the data hide two groups, a test that assumes one group will mislead you. If one odd value is dragging the mean, a test built on the mean will follow it. The plot is where you catch these things, while they are cheap to catch. Tukey, who built much of this way of working, put it as a rule: look at the data [@tukey1977].

This chapter teaches the looking. You draw every point of a small sample, you read the middle and the spread off the picture, you learn the box plot that packs the shape of a larger sample into a small drawing, and you see for yourself how a bar with an error bar can hide the shape so well that four different data sets give the same bar [@anscombe1973; @weissgerber2015].

## Goals

After this chapter you can:

- say why you draw the data before you run any test, and name three things a plot shows that a single number hides;
- plot every point of a small sample, and read the spread and any odd value straight off the picture;
- find the median and the quartiles of a set of numbers, and give the five-number summary and the range between the quartiles;
- read a box plot: the box, the median line, the whiskers and a far value, and say what each part stands for;
- show how a bar with an error bar can hide the shape of the data, so that different data give the same bar.

## Are you ready?

Answer these five questions first. If an answer does not come, read the place named after the question again. The answers are at the start of the solutions.

::: check chk:f4-06-ready
1. What is the mean of a set of numbers, and how do you work it out? (School mathematics.)
2. A bar chart shows the mean height of each of two groups of plants. What does the height of a bar tell you, and what does it not tell you about the single plants? (School science.)
3. Put these five numbers in order and name the middle one: 7, 2, 9, 4, 5. (School mathematics.)
4. In Chapter 1 you met the fair test. Why do you set a treated group against a control group rather than read the treated group on its own? (Volume F4, Chapter 1.)
5. A scale runs up the side of a plot from 0 to 20. A point sits level with the mark at 15. What value does the point stand for? (School mathematics.)
:::

## The map of the chapter

The way through the chapter is in @fig:f4-06-chapter-map. The first stop sets the habit, the next three give you the tools to draw and read a plot, and the last shows the harm a bar can do.

::: figure fig:f4-06-chapter-map {fig=f4-06-chapter-map width=0.9 alt="A path with five stops, left to right, each with a number and a small icon. One, plot before you test, an eye. Two, show every point, a scatter of dots. Three, the middle and the spread, a bar with a tick through its centre. Four, read the box plot, a small box with a line inside and whiskers. Five, when a bar hides the shape, a bar with an error bar on top. The first stops build the habit of looking, the middle ones give the numbers behind a plot, and the last warns against the bar."}
Five stops, in the order you meet them. You learn why to plot first in @sec:plot-before-you-test, draw every point in @sec:show-every-point, find the middle and the spread in @sec:the-middle-and-the-spread, read a box plot in @sec:the-box-plot, and watch a bar hide the shape in @sec:when-a-bar-hides-the-shape.
:::

## Predict

Write your answers to these two questions on paper before you read on, and keep the paper. A wrong guess is useful: you will know the moment when you change your mind.

1. You measure the root length of eight seedlings and work out that the mean is ten millimetres. From the mean on its own, can you tell whether the eight roots were all near ten, or whether four were short and four were long? Write yes or no, and one reason.
2. Two classes sit the same test, and both have a mean mark of sixty. Does the shared mean mean the two classes did equally well? Write yes or no, and say what you would want to see besides the mean.

@sec:show-every-point answers the first question, and @sec:when-a-bar-hides-the-shape answers the second.
