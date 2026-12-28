---
title: Beaks run in families
---

A pair of finches builds a nest in a cactus. Both birds wear rings, so you know the beak depth of each. Their young get rings in the nest, and when they are mature somebody catches them again and measures their beaks too. Do this for many nests and you can ask a simple question of the notebook: do thick-beaked parents have thick-beaked offspring?

The plot in @fig:e1-05-parent-offspring answers it. Each dot is one family. Along the bottom stands the mean beak depth of the two parents, and up the side the mean beak depth of their grown offspring. Peter Boag made this comparison for the families of 1976 and again for those of 1978, on both sides of the drought [@boag1983; @stratton2011].

::: figure fig:e1-05-parent-offspring {fig=e1-05-parent-offspring width=0.9 alt="A scatter plot. Across: mean beak depth of the two parents, from 8 to 11 millimetres. Up: mean beak depth of the offspring, from 7.5 to 11 millimetres. Twenty hollow dots for 1976 and seventeen filled dots for 1978 both rise from lower left to upper right. A straight line runs through each set. The two lines are almost parallel, and the line of 1978 lies about half a millimetre above the line of 1976."}
Parents and their grown offspring, 20 families of 1976 and 17 of 1978. In both years families with thicker beaks in the parents had thicker beaks in the offspring, and the two lines have almost the same slope. The line of 1978 lies higher. The values were read off the first figure of @boag1983 by @stratton2011, so each is good to about 0.1 mm.
:::

Read the slope first. In words, the slope says how much of a difference between parents shows up again in the offspring. The line of 1976 has a slope of 0.78 and the line of 1978 a slope of 0.80. So when one pair of parents has beaks 1 mm deeper than another pair, their offspring have beaks about 0.8 mm deeper on average.

You have met this number before. For a trait of this kind the slope is an estimate of the [[heritability>]]. That is the share of the variation in a population that comes from differences the parents pass on. The long study put it between 0.5 and 0.9 for the body and beak of these finches, after a correction for nests in which the ringed male was not the father [@grant2002].

::: example ex:e1-05-slope (From parents to offspring with one slope)
In 1976 the parents of the 20 families had a mean beak depth of 9.47 mm, and the offspring a mean of 9.09 mm. Take a pair of parents with a mean of 10.47 mm, which is 1 mm above the average of the parents. The line predicts that their offspring are $0.78 \times 1 = 0.78$ mm above the average of the offspring, so $9.09 + 0.78 = 9.87$ mm.

The prediction is for the mean of many such families. A single family can lie half a millimetre above or below the line, as the dots show.
:::

Now look at the height of the lines, because it teaches caution. For the same parents, the offspring of 1978 had beaks about 0.5 mm deeper than those of 1976. The most likely reason is the year. The two groups grew up under different conditions, and a chick that is fed well can grow larger. So a part of the beak depends on the conditions of growth, as in the norm of reaction of Volume G1. A difference between two years is not by itself a change in genes. The slope within one year is the safer guide.

There is a second doubt. Young birds share more with their parents than genes: they grow up in the same place, near the same plants. A slope cannot tell the two apart without help. The best check is to move eggs or chicks to other nests, and that is hard on a bare island where each nest matters. The support comes from elsewhere. In 2023 the DNA of 3,955 finches from Daphne Major was read, and six places in the genome accounted for 45 percent of the variation in beak size [@enbody2023]. So genes have a large part in the beak, and the slope was no trick of shared conditions.

## Did the population change?

All three conditions of the table are now measured. The beaks differ. The difference passes to the offspring, in large part. And in 1977 birds with thicker beaks survived more often. Chapter 2 says what must follow, and the notebook agrees. When the rain came back at the start of 1978, the survivors bred, and their offspring had large beaks like their parents [@grant2004].

It helps to use two words for two events. *Selection* happened inside one generation, in 1977, when some birds died and others did not. [[evolution|Evolution]] is the change from one generation to the next, and you see it only in the offspring of 1978. With a heritability of zero there would have been selection and no evolution. The survivors would have had thick beaks, and their young would have started again from the old average.

How much of the shift of 0.54 mm should come back in the offspring? You can already guess: a large part, but not all of it. Chapter 6 turns the guess into an equation and tests it on these same birds.

::: check chk:e1-05-slope-zero
Suppose that the line in @fig:e1-05-parent-offspring were flat. What would the offspring of 1978 look like, compared with the birds before the drought? Would there have been selection in 1977? Would there have been evolution?
:::

::: check chk:e1-05-two-lines
The two lines have the same slope but not the same height. Which of the two facts speaks about inheritance, and which about the conditions of growth? Give one reason for each answer.
:::
