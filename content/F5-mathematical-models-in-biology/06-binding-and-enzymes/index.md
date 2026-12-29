---
title: Binding and enzymes
---

::: figure fig:f5-06-opening-plate {fig=f5-06-opening-plate width=1 alt="Drawing of two yeast cells. The right one gives off dots, thick near it and thin to the left. The left one has small cups on its skin; most cups on the side of the partner hold a dot. It has begun to grow a bump towards the partner."}
Two yeast cells of opposite kinds (drawing, not to scale). The left one catches the scent of the right one with cups in its skin, and it has begun to grow towards its partner.
:::

A yeast cell cannot swim. It sits on a grape and stays where it fell. Yet it can find a partner. Yeast comes in two kinds, called *a* and *alpha*. The alpha cells give off a scent, a chain of 13 amino acids with the name *alpha-factor*. A cell of kind *a* that catches the scent stops dividing and grows a bump towards its source. There the two cells meet and join [@alberts2023].

All that the cell has for this is about 13,000 small cups in its skin, the receptors, each with room for one molecule of the scent [@raths1988]. A molecule falls into a cup, stays for some minutes and falls out again. How strong the scent is, the cell can only tell from how many cups are full.

Now double the scent. Are twice as many cups full? When the scent is thin, nearly yes. When it is thick, hardly anything changes, because most cups are full already. Between the two lies a curve that rises, bends and goes flat. You find the same bend in the work of an enzyme and in the meals of a hunter. *How do molecules that meet and part make a curve that bends?*

## Goals

After this chapter you can:

- write the equation of change for molecules that meet and part, and find its level at rest;
- say how fast binding settles, and why more ligand makes it settle sooner;
- find the fast and the slow clock in a model, and put the fast part in a quasi-steady state;
- derive the curve of Michaelis and Menten, and test with one number whether it may be used;
- measure such a curve with yeast and thin peroxide;
- use a Hill function for a steeper curve, and say what its exponent does not tell.

## Are you ready?

If one of these does not come, read the place that it names. The answers are at the start of the solutions.

::: check chk:f5-06-ready
1. A box gets 60 birds in each hour, and each bird leaves with a rate of one half per hour. How many birds are there when nothing changes any more? (Chapter 3, Rates of change.)
2. What does the half-life of something that decays depend on? (Volume F2, Chapter 12.)
3. In what way does the rate of a step between two kinds of molecule depend on the two concentrations? (Volume F2, Chapter 12.)
4. What does \qty{1}{µmol/L} mean, and how many nmol/L is it? (Volume F1.)
5. Solve $\dfrac{y}{1 - y} = 3$ for $y$. (School mathematics.)
:::

## The map of the chapter

@fig:f5-06-chapter-map shows the way. You begin with one cup and one molecule. Then an enzyme adds a slow step, and a trick with two clocks turns three equations into one. You see the trick fail in a green leaf. After a lab in the kitchen you meet curves that are far steeper than one cup can make.

::: figure fig:f5-06-chapter-map {fig=f5-06-chapter-map width=0.95 alt="A path with six numbered stops, each with a small picture: a cup with a dot, a curve that rises to a level, a small and a large clock, a leaf, a glass with a paper disc, and a steep step."}
Six stops: binding, the shortcut for enzymes and its limits, a lab, and steep curves.
:::

## Predict

Write your answers on paper before you read on.

1. Cells sit in water with a scent, and half of their cups are full after some time. You do the same with ten times as much scent. Do the cups come to their new level sooner, later or after the same time?
2. A bacterium switches its motor with a signal molecule. For a simple cup, the signal must rise 81-fold to take it from 10 percent full to 90 percent full. How much must the signal rise for the motor: 80-fold, 10-fold, 3-fold, or by half?

@sec:how-fast-binding-settles answers the first question, and @sec:the-hill-curve answers the second.
