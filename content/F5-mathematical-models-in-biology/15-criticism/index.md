---
title: Criticism
---

::: figure fig:f5-15-opening-plate {fig=f5-15-opening-plate width=1 alt="On the left a narrow channel, closed at the bottom and open at the top, with four rod-shaped bacteria in one file. The lowest one is dark and marked as the one that is followed. On the right dots for its length against time from 0 to 320 minutes. Open dots at birth lie between 1.5 and 2.6 micrometres, filled dots at division between 3.5 and 4.8."}
Left: bacteria in a channel as wide as one cell, as a drawing. Right: the first ten cells of one lineage at 37 °C, each with an open dot at birth and a filled dot at division. Data from [@tanouchi2017].
:::

A rod-shaped bacterium sits at the closed end of a channel that is as wide as the cell. It is *Escherichia coli*, about two micrometres long at birth. A camera takes one picture each minute. After half an hour or so the rod is more than twice as long, and it splits across the middle. One daughter stays at the closed end. The other is pushed towards the open end, where a stream of food carries the cells away.

Yu Tanouchi and co-workers followed such cells for 70 generations in 279 lineages, and gave all the lengths away for free [@tanouchi2017]. In 160 of these lineages, at 37 °C, the mean length was 2.11 µm at birth and 4.55 µm at division.

So here is a model in one line: a cell runs a clock, and while the clock runs its length is multiplied by 2.155. It has one parameter, and it gives the mean length at division to the last digit printed. When the daughters are followed, it gives their mean length at birth as well. It does the same at two other temperatures.

It is wrong. The cells of the same data say so, once you know what to ask. That is the question of this chapter: a model fits the data, so how can you find out whether it is wrong?

## Goals

After this chapter you can:

- say which agreements between a model and its data are no test, because no rival could fail them;
- compute residuals, plot them, and read a slope, a bowl or a fan;
- test a model on data that the fit has not seen, and say why more parameters can make this worse;
- change each number of a model by one percent and find the one on which the result leans;
- set a rival with another mechanism against a model, and find the measurement on which the two disagree.

## Are you ready?

If an answer does not come, read the place named after the question again.

::: check chk:f5-15-ready
1. What is a parameter of a model, and what is an assumption? (Chapter 1, What a model is for.)
2. A rule sends each number $x$ to $0.5 x + 3$. Find its fixed point, and say whether it pulls or pushes. (Chapter 2, Discrete steps.)
3. What does a least-squares fit make as small as possible? (Chapter 14, Fitting.)
4. A length is multiplied by 1.02 in each step. By about what factor has it grown after 35 steps? (Volume F1, the chapter Growth.)
5. Two sets of numbers have the same mean and the same standard deviation. Must their graphs look alike? (Volume F4, the chapter Look first.)
:::

## The map of the chapter

@fig:f5-15-chapter-map shows the path. The first stop builds a model that fits. The next three attack it from three sides. Then comes a rival, and an experiment that decides between two rivals.

::: figure fig:f5-15-chapter-map {fig=f5-15-chapter-map width=0.9 alt="A path with eight stops in two rows, each with a small icon: a rod in a channel, dots on a slope about a line, a closed box, a see-saw, two arrows that part, a balance, three circles of growing size, and a warning triangle."}
Eight stops, in the order you meet them: @sec:rods-that-divide-in-a-channel, @sec:residuals-with-a-pattern, @sec:data-the-fit-has-not-seen, @sec:sensitive-to-one-percent, @sec:a-rival-with-another-mechanism, @sec:the-measurement-that-decides, @sec:criticism-across-scales and @sec:criticism-wrong-ideas.
:::

## Predict

Write your answers on paper and keep it.

1. The clock model gives the three means of the data. Name two other things that you would look at in the 11,040 cells before you believe it.
2. By chance a cell is born 3.3 µm long, and the mean is 2.1 µm. How long will its daughter be at birth, and the daughter of that one? Write down three numbers each for a cell that runs a clock, for a cell that divides at a fixed length, and for what you think a real cell does.

@sec:residuals-with-a-pattern answers the first question, and @sec:a-rival-with-another-mechanism the second.
