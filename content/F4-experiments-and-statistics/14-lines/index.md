---
title: Lines
---

::: figure fig:f4-14-opening-plate {fig=f4-14-opening-plate width=1 alt="A scatter plot. The horizontal axis is air temperature in degrees Celsius, from about ten to twenty-four. The vertical axis is the number of chirps a snowy tree cricket makes in fifteen seconds, from about twenty to forty-five. Five points climb from the lower left to the upper right: a cool evening near fourteen degrees sits low at about twenty-six chirps, and a warm evening near twenty-two degrees sits high at about forty-three chirps. The points lie close to one straight rising line, drawn faintly through them. A heading asks, can one measurement tell you the other?"}
The numbers are made up for this chapter, and each point is one evening: its air temperature along the bottom, the chirp rate of a snowy tree cricket up the side. The points do not scatter at random. They climb together, close to one straight line that rises to the right. This chapter asks what that line says, how tightly the points hold to it, and how far you may trust it. The warmer the air, the faster the cricket chirps, close enough to a line that you could read the temperature off the chirps.
:::

You have measured two things on each individual, not one. The air temperature and the chirp rate on each of several evenings. The length and the width of each leaf. The body mass and the resting heart rate of each animal. One measurement for each individual was the work of the chapters before this; two measurements for each individual is a new kind of question. You no longer ask where the middle sits or how wide the spread is. You ask whether the two measurements move together, and if they do, by how much.

The first move is the same as always: plot the data and look. A plot of two measurements, one point for each individual, shows at a glance whether they rise together, fall against each other, or ignore each other. When the points fall near a straight line, two numbers catch most of what the plot shows. One number says how tightly the points hug a line, from a loose cloud to a tidy row. The other is the line itself: its slope says how much the second measurement changes for each step in the first, in the units you measured.

Two warnings close the chapter, because a line is easy to over-read. A tight line between two measurements does not mean that one drives the other; a third thing, measured or not, can push both at once and fake the link. And a line fitted to data from 14 to 22 degrees says nothing about 2 degrees or 40 degrees, where the cricket is silent or dead. The line holds where the data are. Past the edge it is a guess.

This chapter builds on the mean and the standard deviation of Chapter 7 and on the habit of plotting first from Chapter 6. It starts from the scatter plot, builds the correlation coefficient as one unitless number for the strength of a straight-line link, fits the line that sits closest to the points, and ends with the two warnings. The example worked by hand throughout is the cricket and the thermometer, a link that biologists have measured since the nineteenth century [@dolbear1897].

## Goals

After this chapter you can:

- draw a scatter plot of two measurements, one point for each individual, and read its direction, its form and its strength;
- say what the correlation coefficient measures, give its sign and its range from minus one to one, and work it out by hand for a small set of pairs;
- fit the least-squares line to a set of points, find its slope and its intercept, and say what the slope means in the units of the data;
- explain why a tight correlation between two measurements is not proof that one causes the other, and name a lurking variable that could drive both;
- say why a fitted line must not be read outside the range of the data, and give an example where reading past the edge gives a plain wrong answer.

## Are you ready?

Answer these five questions first. If an answer does not come, read the place named after the question again. The answers are at the start of the solutions.

::: check chk:f4-14-ready
1. How do you work out the mean of a set of measurements? (Volume F4, Chapter 7.)
2. What does the standard deviation of a set of measurements tell you, and how is it built from the deviations? (Volume F4, Chapter 7.)
3. Why does the book tell you to plot the data before you compute anything? (Volume F4, Chapter 6.)
4. A straight line is written $y = a + bx$. What do the numbers $a$ and $b$ do to the line? (School mathematics.)
5. On a pair of axes, where does the point with first measurement 3 and second measurement 7 go? (School mathematics.)
:::

## The map of the chapter

The way through the chapter is in @fig:f4-14-chapter-map. The first stop plots the two measurements, the middle two turn the picture into numbers, and the last two guard against reading the line too far.

::: figure fig:f4-14-chapter-map {fig=f4-14-chapter-map width=0.9 alt="A path with five stops, left to right, each with a number and a small icon. One, the scatter plot, a cloud of points climbing to the right. Two, the correlation coefficient, a number line from minus one to one. Three, the least-squares line, a straight line through a cloud with short drop lines to the points. Four, correlation is not causation, two arrows coming from one hidden circle above. Five, beyond the data, a line that runs off the edge of its box of points into a question mark. The first stop plots the data, the middle two measure the line, and the last two warn against over-reading it."}
Five stops, in the order you meet them. You plot the two measurements in @sec:the-scatter-plot, measure the strength of the link in @sec:the-correlation-coefficient, fit the line in @sec:the-least-squares-line, meet the trap of reading a link as a cause in @sec:correlation-is-not-causation, and learn why the line stops at the edge of the data in @sec:beyond-the-data.
:::

## Predict

Write your answers to these two questions on paper before you read on, and keep the paper. A wrong guess is useful: you will know the moment when you change your mind.

1. You plot the chirp rate against the air temperature for many evenings and the points climb close to a straight line. Does a tight line prove that the warmth makes the cricket chirp faster? Write yes or no and one reason.
2. The line through the cricket data stands at 26 chirps at 14 degrees and rises by about 2 chirps for each degree. If you read the line down to 0 degrees, what chirp rate would it give, and is that believable? Write a number and a word.

@sec:correlation-is-not-causation answers the first question, and @sec:beyond-the-data answers the second.
