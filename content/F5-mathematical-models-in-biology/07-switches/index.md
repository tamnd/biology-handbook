---
title: Switches
---

::: figure fig:f5-07-opening-plate {fig=f5-07-opening-plate width=1 alt="Two family trees of bacteria side by side in one box marked the same liquid. On the left, marked on, a filled bacterium divides into two, four and eight filled ones. On the right, marked off, an empty one divides into two, four and eight empty ones."}
Two bacteria with the same genes live in the same liquid. One had a strong signal in the past and one had not. The first gives a family of filled cells, and the second a family of empty ones. In an experiment of 1957 the state of a flask lasted for 180 generations [@novick1957]. The drawing shows three.
:::

Press a doorbell and it rings. Take your finger away, and it stops. Press the switch of a lamp and take your finger away: the lamp stays on. The doorbell follows its signal. The lamp remembers it.

A living cell can do both. Many of its genes work like the doorbell: they make a protein while a signal is there and stop when it goes. Some work like the lamp. An egg of a frog gets a signal once, ripens, and does not go back. A bacterium that once met much of a certain signal can keep its tools for a sugar, and hand them to its daughters, in a liquid in which other bacteria never make them.

For the lamp the cause is plain: a lever has two places in which it can rest, and a spring pushes it into one or the other. A cell has no lever. Its proteins float in water. Each one is thinned out by growth or is broken down, and new ones take its place. In a bacterium that grows, almost none of the old copies are left after a day. So where is the memory?

This chapter looks for it with one equation and a pencil. It goes from a flask of bacteria to a switch that people built, and on to the egg of a frog. The question is the same in each of them: *how does a cell stay on or off after the signal has gone?*

## Goals

After this chapter you can:

- explain why the average of a flask cannot tell half-on cells from a mixture of full and empty ones, and name a test that can;
- find a feedback loop in a drawing of boxes and arrows, and get its sign by counting the minuses;
- find the states of rest of a switch from a table of making and loss, and tell which are stable;
- say what a loop needs to hold a memory, and calculate when the memory is lost;
- walk a signal up and down again on paper, and read the two thresholds;
- judge from an experiment whether cells remember or are only slow.

## Are you ready?

Answer these five questions first. If an answer does not come, read the place named after it. The answers are at the start of the solutions.

::: check chk:f5-07-ready
1. In the equation $dx/dt = k - g\,x$ the letter $x$ counts the copies of a protein. What do the two terms on the right say in words? (Chapter 3, Rates of change.)
2. At which $x$ does this protein rest when $k$ is 60 copies per hour and $g$ is 0.5 per hour? (Chapter 3, Rates of change.)
3. The rate of change is positive a little below a state of rest, and negative a little above it. Is the state stable? (Chapter 5, Phase lines and planes.)
4. At the half point of a Hill curve, how large is the response, compared with the greatest one? (Chapter 6, Binding and enzymes.)
5. Solve $u^2 - 2.5\,u + 1 = 0$. (School mathematics.)
:::

## The map of the chapter

@fig:f5-07-chapter-map shows the way. You start with an odd measurement, find the loop behind it, and turn the loop into an equation. Then you test the equation in three living switches.

::: figure fig:f5-07-chapter-map {fig=f5-07-chapter-map width=0.95 alt="Six stops in two rows, joined by arrows: a flask with filled and empty bacteria, a loop with a plus, a ball in one of two valleys, a curve that goes up on one side and down on the other, two boxes that block each other, and an egg before and after it ripens."}
Six stops: a measurement, three sections that build and test the idea, and two more switches.
:::

## Predict

Write your answers on paper before you read on. A wrong guess is useful: you will notice when you change your mind.

1. A protein helps to make more of itself. A signal starts it from nothing. One cell gets the signal for one and a half hours, and a second cell gets the same signal for two hours. A day later, what do you find in the two cells?
2. A weak signal leaves a cell off, and a strong one turns it on. Now you lower the signal slowly. Does the cell go off at the strength at which it went on, at a higher one, or at a lower one?

@sec:two-stable-states-of-a-switch answers the first question, and @sec:the-way-up-is-not-the-way-down answers the second.
