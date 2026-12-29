---
title: Fitting
---

::: figure fig:f5-14-opening-plate {fig=f5-14-opening-plate width=1 alt="On the left seven glass tubes in a wooden rack, each with the same three rings for the enzyme. The first holds a few dots of sugar and each next one more, until the last is crowded. On the right a graph with seven dots: the rate in millidegrees per minute against the sugar in millimoles per litre. The dots climb steeply from 8.7 to 27 and then level off at 36. A question mark stands beside the last dot."}
Seven tubes of 1913, as a drawing, and the seven rates that were measured in them. The tubes hold the same amount of enzyme and more and more sugar. Rates from Michaelis and Menten [@michaelis1913].
:::

In 1913 Leonor Michaelis and Maud Menten filled seven tubes with sugar water, from thin to thick. Each tube got the same dose of invertase, an enzyme of yeast that cuts cane sugar in two. They measured how fast the sugar was cut in each tube [@michaelis1913]. The result was seven numbers.

The two had a law in mind, a curve that climbs and then levels off. It has two blanks in it, one for the top speed and one for the amount of sugar that gives half of it. Only the tubes can say which numbers belong there.

Each model of this book has such blanks: a rate of growth, a rate of loss, a room for so many. So far we filled them and ran the model. This chapter goes the other way. How do you find the numbers of a model from data, and how sure can you be of them?

The second half of the question is the harder one. A program always gives you numbers. It gives them also when the data say nothing about them.

## Goals

After this chapter you can:

- measure how far a curve misses its data, and find the numbers with the smallest misfit;
- say why an old and handy straight-line plot gives a bad fit;
- turn the chance of data into the likelihood of a parameter;
- give an interval for a fitted number, and say what the interval leaves out;
- see when many pairs of numbers fit equally well, and choose the next measurement that tells them apart;
- recognise a number that no count of the same kind can ever give you.

## Are you ready?

If an answer does not come, read the place named after the question again.

::: check chk:f5-14-ready
1. What is the difference between a state variable and a parameter? (Chapter 1, What a model is for.)
2. A population grows by $dN/dt = 0.2\,N$, with time in days. It starts at 10. Give its size after 5 days. (Chapter 3, Rates of change.)
3. An enzyme has a top speed of 40 and reaches half of it at 20 units of sugar. How fast is it at 20 units, and at 60? (Chapter 6, Binding and enzymes.)
4. A line misses three points by $+1$, $-2$ and $+1$. What is the sum of the squared gaps? (Volume F4, the chapter Lines.)
5. What is the derivative of $\ln x$, and where is the derivative of a smooth curve zero? (A first course of calculus.)
:::

## The map of the chapter

@fig:f5-14-chapter-map shows the path.

::: figure fig:f5-14-chapter-map {fig=f5-14-chapter-map width=0.9 alt="A path with nine stops in two rows, each with a small icon: a tube, a curve with a lowest point, a slanted line, a square with dots, a bar with two ends, a long narrow oval, a box with an arrow in and an arrow out, three circles of growing size, and a warning triangle."}
Nine stops, in the order you meet them: @sec:seven-tubes-of-sugar, @sec:the-smallest-misfit, @sec:the-old-straight-line-plot, @sec:the-likelihood-of-what-you-saw, @sec:how-sure-of-a-fitted-number, @sec:the-valley-of-fits, @sec:births-and-deaths-in-one-count, @sec:fitting-across-scales and @sec:wrong-ideas-about-fitting.
:::

## Predict

Write your answers on paper and keep it.

1. At what height do the seven dots of @fig:f5-14-opening-plate level off? How far up and down could you move this height before a friend would protest?
2. You may keep two of the seven tubes, and you want the top speed *and* the half point. Which two?
3. A flock had 143 birds, and ten years later it had 194. How many young birds came to it in these years?

@sec:how-sure-of-a-fitted-number, @sec:the-valley-of-fits and @sec:births-and-deaths-in-one-count answer them.
