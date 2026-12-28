---
title: Growth
---

::: figure fig:f1-12-opening-plate {fig=f1-12-opening-plate width=1 alt="On the left a single tiny bacterium, drawn as a small rod with a label that reads one cell, about one picogram. A row of arrows marked doubling leads to the right, each step twice the last, and the drawn cells grow into a dark crowd. On the far right a globe of the Earth, labelled the mass of the Earth, about six times ten to the twenty-four kilograms. A large number between them reads 132 doublings, about 44 hours. Below the row a flask holds a thin layer of cells with a line marked the culture runs out of food at about forty doublings, far short of the Earth. The picture shows that doubling is so fast on paper that a single bacterium would outweigh the Earth in under two days, and that food, waste and space stop it long before."}
One bacterium that divides every 20 minutes doubles its number three times an hour. On paper, 132 doublings in under two days would make a mass of cells as heavy as the Earth. The flask below shows why this never happens: a real culture runs out of food after about 40 doublings and stops. Cell mass and Earth mass from [@milo2015].
:::

In 1798 Thomas Malthus wrote a short, hard book. A population left to itself, he argued, grows by doubling, while the food to feed it grows only by adding, so the population must always press against the edge of its food and be held back by hunger, disease or war [@malthus1798]. The claim shook its century and still echoes in every argument about people and the planet. At its heart sits a piece of arithmetic that this chapter takes apart: the arithmetic of doubling. Doubling is the fastest kind of growth that life shows, and it is far faster than most people feel. A thing that doubles again and again does not climb. It explodes.

The sharpest way to feel it is a question that sounds absurd. One bacterium, the gut microbe *Escherichia coli*, can split in two in about 20 minutes when food is rich. Each new cell can split again. So the number doubles every 20 minutes: three times an hour, 72 times a day. Could a single such bacterium, left to double without a check, make a mass of cells as heavy as the whole Earth in two days? The honest answer, worked out in this chapter, is that 132 doublings would do it, and 132 doublings take only about 44 hours. On paper, yes. The arithmetic says two days.

It does not happen, and the second half of the chapter is about why. Long before 132 doublings, the cells run out of food, drown in their own waste, and run out of room. A culture in a flask doubles freely for a while and then slows and stops, after about 40 doublings, not 132. The curve of real growth is not the runaway rise of the opening question but a rise that levels off, the S-shaped logistic curve that Pierre-Francois Verhulst drew in 1838 [@verhulst1838]. The chapter holds the two together: the astonishing speed of doubling on paper, and the limits that always, in the end, stop it.

The reward is a tool and a warning. The tool is the arithmetic of doubling, which turns up wherever anything grows by a fixed factor in a fixed time: cells in a flask, money at interest, a rumour, a chain reaction. The warning is that nothing doubles for long. Learn to tell the two apart, the early free rise and the later squeeze of a limit, and you can read a growth curve for what it is and guess where it must bend.

## Goals

After this chapter you can:

- state what a doubling time is, and show that after $n$ doublings a starting number is multiplied by exactly $2^n$;
- turn a doubling time into the number of doublings in a given time, and read off the final count;
- work out that about 132 doublings take a single bacterium from one cell to the mass of the Earth, and that this is under two days at a 20-minute doubling time;
- explain, with numbers, why real growth never reaches such a figure: food, waste and space set a limit, and the curve levels off;
- link the doubling time to the growth rate through $t_d = \ln 2 / r$, and read either one from the other;
- name the common wrong ideas about growth, above all the feeling that doubling is slow, and say why each is wrong.

## Are you ready?

Answer these five questions first. If an answer does not come, read the place named after the question again. The answers are at the start of the solutions.

::: check chk:f1-12-ready
1. What is $2^{10}$, and roughly what power of ten is it close to? (School arithmetic, and a number worth knowing by heart.)
2. A quantity is multiplied by the same factor in each equal step of time. What is this kind of growth called? (School, and the chapter on rules of thumb.)
3. *E. coli* can divide in about 20 minutes in rich food. How many times does its number double in one hour, and in one day? (Chapter 9, and simple counting.)
4. The mass of the Earth is about $6 \times 10^{24}$ kilograms. The mass of one bacterium is about $10^{-15}$ kilograms. By about what factor is the Earth heavier? (Powers of ten.)
5. Write the natural logarithm of 2 to two figures. (School, or a calculator.)
:::

## The map of the chapter

The path through the chapter is in @fig:f1-12-chapter-map. The first two stops set up the question and fix the arithmetic of doubling. The third works the headline sum, one bacterium to the mass of the Earth. The fourth turns the question around and asks why it never happens. The last two tie the doubling time to a growth rate and clear up the common mistakes.

::: figure fig:f1-12-chapter-map {fig=f1-12-chapter-map width=0.9 alt="A path with six stops, in two rows, each read from left to right, each with a number and a small icon. One, the two-day question, a bacterium beside a globe. Two, what doubling means, two cells splitting into four. Three, the 132 doublings, a tall ladder of arrows. Four, why it never happens, a flask with a level line and a warning. Five, doubling time and rate, a clock with a curve. Six, wrong ideas to watch for, a warning triangle. The first three build the runaway sum, the fourth stops it, and the last two give the tools and the cautions."}
Six stops, in the order you meet them. You meet the question in @sec:the-two-day-question, fix the arithmetic of doubling in @sec:what-doubling-means, work the headline sum in @sec:the-132-doublings, see why it never happens in @sec:why-it-never-happens, tie the doubling time to a growth rate in @sec:doubling-time-and-rate, and clear up the wrong ideas in @sec:growth-wrong-ideas.
:::

## Predict

Write your answers to these two questions on paper before you read on, and keep the paper. A wrong guess is useful: you will know the moment when you change your mind.

1. One *E. coli* doubles every 20 minutes. Left to double freely, how long to reach the mass of the Earth: about 2 days, about 2 years, or about 2000 years? Write your guess.
2. A single cell is dropped into a flask of rich food and left overnight. Does its number keep doubling until the flask is solid with cells, or does it stop well short? If it stops, what stops it? Write your answer.

@sec:the-132-doublings answers the first question, and @sec:why-it-never-happens answers the second.
