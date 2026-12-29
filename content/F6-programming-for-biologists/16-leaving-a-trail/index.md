---
title: Leaving a trail
---

::: figure fig:f6-16-opening-plate {fig=f6-16-opening-plate width=1 alt="Six flasks stand in a row and the last one is cloudy. A small tube of frozen cells stands under each flask, on a shelf of the freezer. From the fourth tube an arrow leads down to a new flask."}
A long experiment with bacteria and its freezer. Someone takes an old tube from the shelf, thaws it, and lets that moment happen again. Drawing made for this chapter, after the story in [@blount2008]. Each flask stands for many.
:::

In 1988 twelve flasks with the bacterium *Escherichia coli* went into the same warm room, in the laboratory of Richard Lenski. Each day somebody moved one hundredth of each culture into a flask with fresh food. The bacteria grew until the food was gone, about 6.6 generations a day.

The liquid also held citrate, which these bacteria cannot eat when there is oxygen. For more than 30,000 generations none of the twelve populations learned to use it. Then one flask turned cloudy. In that population some cells ate the citrate, and there was much more to eat than before [@blount2008].

Was it one lucky accident, or had something changed long before? In most experiments nobody could say, because the past is gone. Here it was not. Every 500 generations the group had frozen a part of each population, and the frozen cells stayed alive. So they thawed cells from many moments of the past and let history run again. In 17 of the new cultures citrate eaters appeared, and all 17 had begun with cells of generation 20,000 or later.

Nobody knew in 1988 which tube would matter. That is why there had to be a tube for each moment.

Your programs of the last fifteen chapters grew in small steps too, and most of the steps are gone. Could you go back to last Tuesday? Could a stranger run your analysis and get your numbers? Could you run it again in five years?

## Goals

After this chapter you can:

- keep each version of a project, with a sentence that says why it exists;
- find the version in which a mistake came in, and take back that one change;
- write down which language, which packages and which data made a result, so that another computer can use the same;
- read the licence of a data set, write the credit that it asks for, and choose a licence for your own work;
- treat code from a machine like the work of any other person: read it, test it, and say that you used it;
- put a whole project together, from the question to the picture, and give it to a stranger.

## Are you ready?

These four questions look back at earlier chapters and at Volume F4. The answers are at the start of the solutions.

::: check chk:f6-16-ready
1. What does a test compare, and where does the right answer come from? (Chapter 6, Tests.)
2. `strconv.Atoi("")` gives back two things. What are they worth? (Chapter 7, Files and tables.)
3. You ask a map of counts for a name that is not there. What do you get? (Chapter 5, Many things.)
4. What does [[reproducibility]] ask of a report? (Volume F4, Chapter 16.)
:::

## The map of the chapter

One small project walks through the whole chapter, and its question is about sparrows. @fig:f6-16-chapter-map shows its way.

::: figure fig:f6-16-chapter-map {fig=f6-16-chapter-map width=1 alt="A path with seven numbered stops: a folder with a question mark, a row of versions with a side branch, a crossed version with an arrow back, a lock, a sheet with a seal, a computer that shows a program, and a sparrow beside a picture of bars."}
Seven stops, one for each section from @sec:could-a-stranger-run-it to @sec:your-own-project-from-end-to-end.
:::

## Predict

Write your answers on paper before you read on.

1. For 10,388 programs from published papers of biology and medicine, researchers could install all that the program asked for. How many of them ran and gave the same result as in the paper: 9 in 10, half, or fewer than 1 in 10?
2. In a table of 1,263 sightings of sparrows, 180 have no number of birds. A program leaves these rows out and counts the sightings of each month. Will the picture of the twelve months look wrong at first sight?

@sec:could-a-stranger-run-it answers the first question, and @sec:a-mistake-and-its-repair answers the second.
