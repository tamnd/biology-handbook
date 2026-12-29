---
title: What a model is for
---

::: figure fig:f5-01-opening-plate {fig=f5-01-opening-plate width=1 alt="One made-up outbreak of a cold on a ship with 100 people. Panel a, ten by ten dots for day 4: 73 open for not yet ill, 14 filled for ill, 13 crossed for recovered. Panel b, a table of day, not yet ill, ill, recovered: 0, 95, 5, 0; 1, 91, 7, 2; 2, 86, 9, 5; 3, 80, 12, 8; 4, 73, 14, 13. Panel c, boxes S, I and R in a row with solid arrows from S to I and from I to R. Panel d, three equations for their rates of change."}
One outbreak, drawn four times: (a) as dots on day 4, (b) as a table, (c) as boxes with arrows, (d) as equations. The ship, the cold and all numbers are made up.
:::

A ship is at sea with 100 people on board. Nobody gets on and nobody gets off. On the first morning five of them have a cold. A week later the corridors are full of coughing, and three weeks later it is over. Yet 16 people never caught it.

Nobody hid in a cabin, and the cold did not become weaker. So why did it stop before it had reached everybody?

You could look at each of the 100 people and not find the answer. It lies in how the numbers of ill and healthy people push on each other from day to day. @fig:f5-01-opening-plate shows these numbers in four ways. The dots are closest to the people. The table counts them. The boxes say who can turn into whom, and the three short lines of (d) say how fast. Each picture leaves out something: the faces, the cabins, the names, and at last even the days. And yet the last picture, the poorest of the four, is the one that answers the question. By the end of this chapter you will read it as you read a sentence, and you will have drawn one of your own.

In 1927 William Kermack and Anderson McKendrick, who worked in Edinburgh, asked the same question about real epidemics [@kermack1927]. Does an epidemic end only when nobody is left who can catch the disease? No microscope could tell them. Three years before, an explosion in the laboratory had taken Kermack's sight [@mactutorkermack]. The two wrote down what they assumed, turned it into equations, and followed the equations to the end. Chapter 10, Epidemics, tells the whole story.

What they had was no true copy of an epidemic. In their equations nobody has a name, a cabin or a bad day. In plain words, they used a wrong picture on purpose. **Is a wrong map useful?** This chapter says yes, and it says when, for what, and how you notice that you have used it for too much.

## Goals

After this chapter you can:

- say what a model keeps, what it leaves out, and for which question this is right;
- turn a short story into boxes and arrows;
- run a model by hand, and tell a state variable from a parameter;
- write down the assumptions of a model, and find the one that a given fact breaks;
- say whether a model describes, predicts or explains;
- build three models of one small story yourself.

## Are you ready?

If an answer does not come, read the place named after the question again.

::: check chk:f5-01-ready
1. A car drives 60 kilometres in one hour. What is the unit of its speed, and what is the unit of speed multiplied by time? (Volume F1, Honest digits.)
2. Ten cells double in number three times. How many are there? (Volume F1, Growth.)
3. What does $\mathrm{d}N/\mathrm{d}t$ say in words, when $N$ counts fish and $t$ is a time in days? (Math 3.0, Volume N1.)
4. You estimate the leaves of a tree as twigs times leaves on a twig. Which of the two numbers must you know better? (Volume F1, The envelope.)
:::

## The map of the chapter

@fig:f5-01-chapter-map shows the way.

::: figure fig:f5-01-chapter-map {fig=f5-01-chapter-map width=1 alt="A path with eight stops in two rows, each with a small drawing. Under the heading from a story to a rule: 1, a wrong map; 2, boxes and arrows; 3, four days by hand; 4, assumptions. Under the heading what a model can do: 5, crickets that predict; 6, why it stops; 7, your own model; 8, across scales."}
Eight stops. The first four build a model. The last four ask what you can do with it.
:::

## Predict

Write your answers on paper before you read on.

1. Which 16 people were spared: the strongest ones, or could it have been anybody?
2. Suppose that each ill person recovers faster, in under two days in place of two and a half. Are there more people at the end who never caught the cold, or fewer?
3. A map shows two stations close to each other. In the city they are far apart. Name one traveller whom this map helps, and one whom it fools.

The answers come in @sec:why-the-cold-stops, @sec:four-days-by-hand and @sec:a-wrong-map-that-works.
