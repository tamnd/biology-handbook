---
title: The honest report
---

::: figure fig:f4-16-opening-plate {fig=f4-16-opening-plate width=1 alt="Two paths lead from the same question to a published claim. The upper path, headed decided before you looked, starts with a sealed plan that lists one question, one test and how many to measure, locked with a padlock. An arrow runs to the data, then to one result, then to a report whose arrow points straight back to the plan. The lower path, headed decided after you looked, starts with the same data, then fans into many branches of analysis choices, one of which is circled and marked significant, then flows to a report that presents that one branch as if it had been predicted. A banner across the top asks did you decide before you looked, or after. The upper path is marked honest and the lower path is marked with a cross."}
The same question and the same data can give an honest report or a misleading one. The difference is when you decided. On the upper path the question, the test and the sample size are fixed in a sealed plan before the data arrive, so the result answers the question you set. On the lower path the question, the test and the story are chosen after the data are in, from the many branches the data allow, and the one branch that passed is dressed up as a prediction. This chapter is about the upper path.
:::

You have done the work of the whole volume. You asked a fair question, you set a treated group against a control, you handed the split to chance, you counted the right unit, you drew the data before you tested them, you measured the spread and the uncertainty, and you ran a test and read its p value with a clear head. Now you have to report what you found, so that another person can judge it and build on it. This last step decides whether all the care before it counts for anything.

The danger this chapter deals with is not fraud. It is the small, honest-looking choices that a person makes while looking at data they already care about. Which outlier to drop. Whether to add the twelve animals that arrived late. Which of three ways to score the result. When to stop collecting and look. Each choice on its own seems fair. Taken together, and steered by a wish to see an effect, they turn a study that found nothing into a study that reports a clean, false result. The reader sees only the clean result, and cannot tell it apart from a true one.

The guard against this is older than statistics and plain to state: decide how you will answer the question before you see the data that answer it. You write the question, the test and the number of units down in advance, you fix the line for significance in advance, and then you report what the planned test gave, whatever it gave. A result that was planned and then found means far more than the same result dug out of the data after the fact. This chapter builds the habit, names the two ways it goes wrong, and gives the cure.

The chapter also closes the volume, so it gathers the threads. The significance level of Chapter 10 holds its promised false-alarm rate only when the test was fixed in advance. The power of Chapter 15 is why the sample size belongs in the plan. The size of the effect and its confidence interval, from Chapter 8, are what an honest report gives beside the p value. The habit of looking first, from Chapter 6, is how you explore data without fooling yourself, once you keep exploring apart from testing.

## Goals

After this chapter you can:

- say what a written plan fixes before the data arrive, and why fixing the question, the test and the sample size in advance protects the result;
- explain how many looks at the data and many tried tests inflate the false-alarm rate, and recognise this fault in a study;
- say what it means to choose the story after seeing the result and present it as a prediction, and why that empties a p value of its meaning;
- say why an honest report gives the effect size and its confidence interval, and not a p value on its own;
- explain how sharing the data and the method lets another team repeat the work, and how the registered report and preregistration put the plan before the result.

## Are you ready?

Answer these five questions first. If an answer does not come, read the place named after the question again. The answers are at the start of the solutions.

::: check chk:f4-16-ready
1. What does a p value tell you, and what is the assumption it is worked out under? (Volume F4, Chapter 10.)
2. What is the significance level, and why does Chapter 10 say you must set it before you look at the data? (Volume F4, Chapter 10.)
3. A test comes out not significant. Name the two states of the world that could lie behind that, and say why a small study makes one of them likely. (Volume F4, Chapter 10.)
4. What does a confidence interval around an effect tell you that a p value does not? (Volume F4, Chapter 8.)
5. In Chapter 6 you drew the data before any test. Why is looking at the data a good thing to do, and when could it lead you astray if you then test the same data? (Volume F4, Chapter 6.)
:::

## The map of the chapter

The way through the chapter is in @fig:f4-16-chapter-map. The first stop sets the habit of the written plan. The next two name the two ways a flexible analysis fools you. The fourth gives what to report beside the p value, and the last shares the work and names the cure.

::: figure fig:f4-16-chapter-map {fig=f4-16-chapter-map width=0.9 alt="A path with five stops, left to right, each with a number and a small icon. One, the plan before you look, a sealed document with a padlock. Two, the garden of forking paths, a branching tree. Three, the story told as a prediction, a target with an arrow drawn around a hole that was already there. Four, the effect and its interval, a point with a horizontal bar through it. Five, sharing so others can check, a folder with one arrow going in and one arrow going out. The first stop sets the habit, the middle two name the faults, and the last two say what to report and how to let others repeat it."}
Five stops, in the order you meet them. You write the plan first in @sec:the-plan-before-you-look, walk the garden of forking paths in @sec:the-garden-of-forking-paths, catch the story told as a prediction in @sec:the-story-told-as-a-prediction, report the effect and its interval in @sec:the-effect-and-its-interval, and share the work in @sec:sharing-so-others-can-check.
:::

## Predict

Write your answers to these two questions on paper before you read on, and keep the paper. A wrong guess is useful: you will know the moment when you change your mind.

1. A team measures twenty things about a crop and tests each one against a control, with the line for significance at the usual 1 in 20. The crop has no real effect on any of the twenty. About how many of the twenty tests do you expect to come out significant by chance? Write a number, and one reason.
2. Two papers each report the same drug with a p value of 0.03. The first fixed the drug, the dose and the test in a plan before it collected data. The second tried six drugs at three doses and reported the one that passed. Are the two results equally believable? Write yes or no, and one reason.

@sec:the-garden-of-forking-paths answers the first question, and @sec:the-plan-before-you-look answers the second.
