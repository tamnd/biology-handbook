---
title: Epidemics
---

::: figure fig:f5-10-opening-plate {fig=f5-10-opening-plate width=1 alt="A crowd of 763 small figures in rows, one for each boy of a boarding school. A block of 512 figures on the left is filled and named had been ill. A block of 251 figures on the right is drawn in outline and named never ill."}
One figure for each boy of a boarding school in England in January 1978. Influenza reached 512 of them within two weeks. The other 251 were not ill [@bmj1978; @outbreaks2019].
:::

In January 1978 influenza came to a boarding school in England. On 22 January three boys lay in bed. Four days later there were 225, and on the worst day 298. Then the beds emptied. On 4 February four boys were still in bed, and the outbreak was over.

The school had 763 boys, and 512 of them had been ill. The other 251 lived under the same roofs. The disease had raced through two boys out of three in a few days. Why did it stop before it reached the rest?

For a long time people gave two answers. Either the germ grows weaker as it passes from person to person, or it stops when nobody is left to catch it. The school makes trouble for the second answer: many boys were left. In 1927 a chemist and a doctor in Edinburgh showed that neither answer is needed [@kermack1927]. Three boxes and two arrows are enough to make an outbreak that rises, falls and ends, with the same germ from the first day to the last, and with healthy people left over.

This chapter builds their model, and then it does something as useful: it finds out where the model is wrong. Keep one thing in mind: the numbers here count people. Some outbreaks were a week in bed with a hot face, and some took lives in every street.

## Goals

After this chapter you can:

- draw the three boxes of an outbreak, write the equation of each, and run them by hand for a few days;
- find the threshold: the number of susceptible people below which an outbreak cannot grow;
- say why the number of ill people turns at its peak, and why the outbreak goes on after it;
- work out the share of people who will have been ill in the end, with a pocket calculator;
- explain why vaccination also protects people who are not vaccinated, and work out the share that ends an outbreak in the model;
- say what the three boxes leave out, and name a case where a good fit gave a wrong forecast.

## Are you ready?

::: check chk:f5-10-ready
1. A culture grows at the rate \qty{0.25}{d^{-1}}. What is its doubling time? (@sec:doubling-time-and-rate, Volume F1, Chapter 12.)
2. In a model drawn as boxes and arrows, what is a box and what is an arrow? (Chapter 1, What a model is for.)
3. A share of 0.25 of the patients in a ward goes home each day. How long does a patient stay on average? (Chapter 3, Rates of change.)
4. The derivative of a function is above 0 up to a certain day and below 0 after it. What happens on that day? (Mathematics of school.)
5. Which number $x$ solves $\ln x = -2$? (Mathematics of school.)
:::

## The map of the chapter

::: figure fig:f5-10-chapter-map {fig=f5-10-chapter-map width=1 alt="Seven stops on a path in two rows. Upper row: three boxes, the threshold, the peak, the final size. Lower row: a school in 1978, vaccination, what is left out."}
Seven stops. The upper row builds the model. The lower row takes it out into the world.
:::

## Predict

Write down your answers before you read on. You will meet each question again.

1. Two people catch a disease from each ill person at the start, and the disease leaves the recovered people safe. What share of a large school will have been ill at the end: a half, four fifths, or everybody?
2. The number of ill people has reached its peak. Are most of the infections over?
3. In a town, three people out of ten are immune. Compared with a town where nobody is, how many fewer people fall ill: three tenths fewer, more than that, or less than that?
