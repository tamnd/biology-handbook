---
title: Limits to growth
---

::: figure fig:f5-04-opening-plate {fig=f5-04-opening-plate width=1 alt="A drawing of a pond. The left half of the water is covered with a mat of small green discs, and the right half is open. A circle on the right shows a plant enlarged: a flat oval frond with a smaller daughter frond at its side and one thin root that hangs down into the water."}
A pond that duckweed covers by half. Each plant is a flat green frond a few millimetres long, with one root in the water. New fronds bud from its side. (A drawing; the plants are too large for the pond.)
:::

An old riddle tells of a pond with duckweed. Each day the patch of green doubles, and on day 30 the pond is full. On which day is it half full? Many people want to say day 15. The answer is day 29. On day 25 the plants cover only 3 percent of the water.

The riddle teaches how fast doubling is. But it hides something. It says that the plants double from day 29 to day 30 as they did in the first week, when each had the whole pond to itself. Look into a full pond and you see fronds that lie on top of each other. The lower ones get no light. Do these plants still double in a day? And if they do not, when did they begin to slow down? This chapter asks why growth stops, and where. It turns the answer into one equation, tests it on yeast, and then watches the same equation fail.

## Goals

After this chapter you can:

- write the logistic equation from a story about free places, and say what each term does;
- test on a table of data whether growth for each individual falls in a straight line with crowding;
- say why the growth of the whole population is fastest at half of the ceiling;
- solve the equation step by step and use the solution to find a number or a time;
- explain what the ceiling is made of, and why it moves when conditions move;
- show with data why a good fit does not prove a model and does not give a safe forecast;
- plan and read a home experiment with a crowded and an uncrowded dish.

## Are you ready?

Answer these five questions first. If an answer does not come, read the place named after the question again.

::: check chk:f5-04-ready
1. A patch doubles every two days. What is its growth rate for each plant, per day? (Volume F1, growth.)
2. What does a solid arrow mean in a box diagram, and what does a dashed one mean? (Chapter 1 of this volume.)
3. A population has 100 members, and each step multiplies it by 1.2. How many are there after two steps? (Chapter 2 of this volume.)
4. What does $dN/dt = rN$ say in words, and which curve obeys it? (Chapter 3 of this volume.)
5. Something is lost at the rate $g$ for each unit that is there. How much is left after the time $t$? (Chapter 3 of this volume.)
:::

## The map of the chapter

@fig:f5-04-chapter-map shows the way. First you build the equation, test it and solve it. Then come its rivals and its failures, and at the end you grow your own data.

::: figure fig:f5-04-chapter-map {fig=f5-04-chapter-map width=1 alt="A path with seven stops in two rows, each with a small drawing: a dish with green discs, a flask of yeast, an arch-shaped curve, an S-shaped curve under a dashed line, three curves that part, dots that rise above a dashed line, and a cup with green discs."}
Seven stops. The first four make a model and find its curve. The last three ask how far you may trust it.
:::

## Predict

Write your answers to these two questions on paper before you read on, and keep the paper.

1. A flask holds food for at most 660 units of yeast. When does the yeast in the whole flask grow fastest: near the start, when there is much food for each cell, near the middle, or near the end, when there are most cells?
2. You have the first seven hourly readings of the yeast. A smooth S-shaped curve goes through them with a tiny miss. How well does this curve tell you the final amount: within 10 percent, within a factor of 2, or not at all?

@sec:reading-the-logistic-equation answers the first question, and @sec:rivals-that-fit-as-well answers the second.
