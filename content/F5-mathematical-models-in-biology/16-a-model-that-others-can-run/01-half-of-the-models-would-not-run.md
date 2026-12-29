---
title: Half of the models would not run
---

A yeast cell buds, a heart cell beats, a hormone rises in the blood after a meal. Somebody has measured each of these, written rates of change for it and published the curve. The people who look after BioModels, a public collection of such models, read these papers for a living. Their job is to type each model in and to see whether the picture of the paper comes out.

In 2021 they counted how often it does [@tiwari2021]. Their paper is about 455 models, all of them made of rates of change, from the smallest with 3 quantities to the largest with 200.

::: evidence ev:f5-16-455-models (How many published models give their own picture?)
*Question.* Take a published model of a living thing. Does it give the figure of its own paper when somebody else runs it?

*Method.* Krishna Tiwari and co-workers took 455 models. For 389 of them they typed in the equations and the numbers from the paper by hand. For the other 66 the authors had sent a file. Then they ran each model and compared the result with the paper. One figure that came out right was enough to count as a success [@tiwari2021].

*Observation.* No control group is possible here. But the 66 files from authors are a useful comparison, for in them no stranger could make a typing mistake. Of these, 37 gave the figure at once, and 29 did not.

*Result.* Of all 455 models, 233 gave the figure at once. Another 40 did after the team had repaired a slip in the paper, and 13 more with help from the authors. The last 169 did not.

*Rules out.* It is not true that a printed model runs as a rule. Nor do typing mistakes of the team explain the failures, because 29 of the 66 files that authors had made themselves failed as well.

*Open.* The team may have made mistakes too, and says so. The models were those that came to one collection, so other fields may do better or worse. For 70 of the 169 nobody knows the reason.
:::

Work out the shares yourself: 233 of 455 are 51 percent, and 169 of 455 are 37 percent. So half of the models ran as printed, and more than a third never did. The team spent about a week on one model on average.

## What was missing

You may expect wrong mathematics. It was mostly something duller. For 99 of the 169 models the team could name the reason. A parameter had no value in 52 papers, and the start values were missing in 44. In 36 the equations did not fit together, for example because a quantity was used that no equation described. The other 70 stayed a riddle: the paper looked complete, and the picture did not come.

The 40 models that could be repaired show how small a slip can be. A plus stood where a minus belonged. A term was lost in print. A decimal point had moved, so that 0.001 had become 0.01. A concentration was given in micromoles per litre and was meant in nanomoles per litre. Each of these is one sign on one page.

Could you ask the authors? The team did, for 90 of the models. An answer came for 27, and 13 of these models then ran.

::: example ex:f5-16-ask-the-authors (What is a letter worth?)
Of 90 letters 27 were answered, so the chance of an answer was $27/90 = 0.30$. Of 90 letters 13 led to a model that runs, so a letter mended a model with a chance of about $13/90 = 0.14$. That is one in seven. Three authors in ten answered, and the paper was their own work. The paper stays, so what a stranger needs must be in the paper or beside it.
:::

## Repeated is not right

What did the 233 models show? That their equations, numbers and picture belong together. To *repeat* a model is to run the same rules with the same numbers and get the same picture. It is the smallest thing you can ask. It does not say that the cell behaves like this, or that another laboratory would measure the same.

So do not take the filled discs for 233 true models. And do not take the crosses for 169 false ones. A cross means that you cannot find out. Volume F4 has the wider question of [[reproducibility>]]: what comes out when a whole study is done again.

::: check chk:f5-16-a-wrong-model-that-repeats
A model of a fever says that the body gets colder and colder for ever. You run it with the numbers of the paper and get the curve of the paper, to the last digit. Is the model repeated? Is it right?
:::

::: check chk:f5-16-count-the-overlap
A friend adds $52 + 44 + 36 = 132$ and says that there must be a mistake, because the team named the reason for 99 models only. What do you answer?
:::

Is the case hopeless when a paper has no file, no program and no living author? Try one that is more than a hundred years old.
