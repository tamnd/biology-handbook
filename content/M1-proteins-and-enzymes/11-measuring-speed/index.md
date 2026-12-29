---
title: Measuring speed
---

::: figure fig:m1-11-opening-plate {fig=m1-11-opening-plate width=1 alt="A laboratory bench. At the left a water bath with a thermometer holds a flask. In the middle stand five small flasks, and a pipette hangs over one of them. At the right a brass instrument on a stand holds a glass tube, with a lamp at one end and an eyepiece at the other. A round inset shows its dial."}
Berlin, about 1912. A flask of cane sugar and yeast enzyme stands in a water bath at \qty{25}{°C}. Samples go into small flasks of soda, which stops the enzyme. The brass instrument measures by how many degrees each sample turns light. A drawing after the words of the paper, not after a photograph and not to scale.
:::

A flask stands in a water bath in a hospital laboratory in Berlin. In it are cane sugar, a little acetate and an extract of yeast. The water of the bath stays at 25 degrees, within a twentieth of a degree.

After one minute a pipette takes \qty{25}{ml} out of the flask and lets it run into soda. The soda stops the enzyme at once. After seven minutes comes the next sample, then one at 14 minutes, one at 26, and so on. Half an hour later somebody puts the samples, one by one, into a glass tube, looks through it at a lamp, and turns a dial. The dial shows how far the solution has turned the light. Six readings, take the mean, next sample.

Leonor Michaelis runs this laboratory. Maud Menten, a physician from Canada, has come to work there. In the paper that they print in 1913 there are tables of minutes and degrees, page after page, and a single idea that holds them together [@michaelis1913]. Every textbook of biochemistry still gives it.

Nobody in that room could see an enzyme. Nobody could weigh it either, or say how much of it was in the flask. All they had was a speed. **What does the speed of an enzyme depend on, and what can a speed tell you about molecules that you cannot see?**

You will read their table, and find out why the speed stops rising when you add more and more sugar. From that one fact you will build a law with two constants, and learn what each of them does and does not say. Then you will fit the numbers of 1913 yourself, in a good way and in a way that was usual for decades and is worse.

## Goals

After this chapter you can:

- measure a first rate from a time course, and say why the first minutes count;
- explain with the picture of the complex why the speed levels off;
- derive the rate law from a steady state, and calculate with it;
- say what the Michaelis constant and the maximum rate mean, and when the first is *not* a binding constant;
- compare two enzymes by turnover number and by catalytic efficiency;
- fit a table of rates, and explain why a straight-line plot can mislead you;
- name four cases in which the law fails.

## Are you ready?

Answer these five questions first. If an answer does not come, read the place named after the question again.

::: check chk:m1-11-ready
1. What is an initial rate, and why is it the cleanest rate to measure? (Volume F2, Chapter 12.)
2. In a reaction of first order you double the reactant. What happens to the rate? And in a reaction of order zero? (Volume F2, Chapter 12.)
3. A protein with one kind of pocket has the dissociation constant $K_\mathrm{d}$. What share of the pockets is full when the free partner has the concentration $K_\mathrm{d}$? (Chapter 8, Holding on.)
4. An enzyme speeds up a reaction. What does it do to the equilibrium constant? (Chapter 10, How enzymes speed up reactions.)
5. What does a solution of one mirror form do to polarised light? (Volume F3, Chapter 5.)
:::

## The map of the chapter

@fig:m1-11-chapter-map shows the way. Sections 1 and 2 are about what you see in a flask. Sections 3 to 5 build the law and its constants. In Sections 6 and 7 you use the law on data and find its limits, and Section 8 takes it out of the flask.

::: figure fig:m1-11-chapter-map {fig=m1-11-chapter-map width=1 alt="A map of eight numbered boxes in three groups. In the flask: 1 a first rate, 2 levelling off. The law: 3 the steady state, 4 half and top speed, 5 one enzyme. Using it: 6 fit a table, 7 where it ends, 8 across scales. Arrows lead from group to group."}
The way through the chapter. The numbers are the sections. The arrows show what you need before you go on.
:::

## Predict

Write your answers on paper before you read on.

1. An enzyme in a flask splits sugar at a certain speed. You double the enzyme. Then, in another flask, you double the sugar instead. Does the speed double in both?
2. Two enzymes do the same reaction. Enzyme A reaches half of its top speed at a low concentration of substrate, and enzyme B at a high one. Which is the better enzyme for a cell?
3. You have eight measured speeds. You can fit a curve to them, or first turn them into numbers that lie on a straight line. Does it matter?

@sec:speed-levels-off answers the first question, @sec:half-speed-and-top-speed the second, and @sec:speed-curve-or-straight-line the third.
