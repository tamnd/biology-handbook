---
title: Summary
---

- Plot two measurements of each individual as one point, the first along the bottom and the second up the side. The scatter plot shows the direction, the form and the strength of the link, and it comes before any number, because a straight-line summary is safe only when the cloud is in fact a tilted line (@sec:the-scatter-plot).
- The correlation coefficient $r$ measures how tightly the points follow a straight line. It carries no units and runs from $-1$ to $1$: a positive value for a climbing cloud, a negative value for a falling one, and a value near zero for no straight-line link. The cricket data gave $r = 0.99$ (@def:f4-14-correlation).
- The least-squares line is the straight line whose summed squared vertical gaps from the points are smallest. Its slope $b$ says how much the second measurement changes for each step in the first, in the units of the data, and its intercept $a$ fixes the height; the cricket line was $\hat{y} = -2 + 2 x$, a slope of 2 chirps for each degree (@def:f4-14-least-squares).
- A tight correlation is not proof of a cause. The first measurement may drive the second, the second the first, or a lurking variable may drive both, as the age of a child drives both foot length and reading score. A claim of cause needs an experiment, not a line (@sec:correlation-is-not-causation).
- A fitted line holds only across the range of the data. Read it outside that range and the straight-line form becomes a guess: the cricket line predicts a chirp rate below zero at 0 degrees. Mark the range you fitted and read the line only inside it (@sec:beyond-the-data).

@fig:f4-14-summary puts the chapter on one picture.

::: figure fig:f4-14-summary {fig=f4-14-summary width=0.9 alt="A single picture of the method. On the left a scatter plot of points climbing to the right, marked plot first. Two arrows lead right to the numbers drawn from the cloud. The upper one leads to the correlation r equals nought point nine nine, marked how tight. The lower one leads to a straight line through the cloud with its slope b and intercept a, marked how large. Below the line two warning signs: one crossing out an arrow from the cloud to the word cause, marked correlation is not causation; the other showing the line running dashed off the edge of the box of points, marked do not read past the edge. A banner across the top reads two measurements, one line."}
The chapter in one picture. Cover the labels and say what the scatter plot shows before any number, which number measures how tight the link is and which measures how large, and what the two warning signs guard against.
:::

## New terms

| New term | Section |
| --- | --- |
| scatter plot | @sec:the-scatter-plot |
| correlation | @sec:the-correlation-coefficient |
| least squares | @sec:the-least-squares-line |
| regression line | @sec:the-least-squares-line |
| lurking variable | @sec:correlation-is-not-causation |
| extrapolation | @sec:beyond-the-data |

## Symbols

| Symbol | Meaning | Where |
| --- | --- | --- |
| $x$ | a value of the measurement on the horizontal axis | @sec:the-scatter-plot |
| $y$ | a value of the measurement on the vertical axis | @sec:the-scatter-plot |
| $r$ | the correlation coefficient | @def:f4-14-correlation |
| $b$ | the slope of the least-squares line | @def:f4-14-least-squares |
| $a$ | the intercept of the least-squares line | @def:f4-14-least-squares |
| $\hat{y}$ | the fitted value of y on the least-squares line | @def:f4-14-least-squares |
| $n$ | the number of independent units in a sample | @sec:the-correlation-coefficient |

## Recall

Close the book and answer on paper. The last question goes forward in this volume.

::: check chk:f4-14-recall
1. What three features do you read from a scatter plot, and in what order?
2. What does the correlation coefficient measure, what is its range, and what does its sign tell you?
3. What does the least-squares line make as small as it can, and what does its slope mean in the units of the data?
4. Give three ways a correlation between two measurements can arise, only one of which is that the first causes the second.
5. Why must a fitted line not be read outside the range of the data?
6. The honest report asks you to state the range you fitted a line to and whether you claim a link or a cause. Why do both matter to a reader? (This chapter, looking ahead to the honest report of Chapter 16.)
:::
