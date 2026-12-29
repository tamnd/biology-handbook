---
title: Discrete steps
---

::: figure fig:f5-02-opening-plate {fig=f5-02-opening-plate width=1 alt="On the left a whooping crane in shallow water, white with a red crown, a long neck and black legs, beside a scale that reads 1.5 metres. On the right one dot for each winter from 1938 to 2003 and the number of birds from 0 to 200. The dots lie near 20 for ten years and then climb with small dips, from 16 birds in 1941 to 194 in 2003."}
A whooping crane, as a drawing, and the counts of its flock on the coast of Texas. One dot is one winter, and there is nothing between two dots because nobody counted there. Counts from [@cwsfws2005].
:::

In the winter that began in 1941, people counted cranes on the salt marshes of the Texas coast. The whooping crane (*Grus americana*) is hard to miss. It is white and stands about 1.5 metres tall, taller than any other bird of North America. They counted 16.

These birds nest in the north of Canada and spend the winter at Aransas in Texas. So the flock can be counted once a year. The next winters gave 19, then 21, then 18. In 2003, 62 winters after the 16, it was 194 [@cwsfws2005].

Such a table is a row of separate numbers with a year between each two. To say how the flock goes on, you need a rule that takes the number of this winter and gives the number of the next. That is the question of this chapter: how does a population go from this year to the next?

Such a rule may be one short line for a pocket calculator. In 1976 Robert May showed how much can come out of it: rest, a swing between two values, or a row without any pattern that comes back [@may1976].

## Goals

After this chapter you can:

- write the births and losses of one year as a rule that goes from this count to the next;
- run a rule by hand for a few steps, with and without crowding;
- draw a cobweb diagram and read from it where a population goes;
- find the fixed points of a rule and tell from the slope which of them pull and which push;
- say how chaos differs from chance, and why it puts a limit on a forecast;
- name what a rule leaves out, and which count would show that it is wrong.

## Are you ready?

If an answer does not come, read the place named after the question again.

::: check chk:f5-02-ready
1. A number doubles in each step. It starts at 100. What is it after three steps, and by what factor has it grown? (Volume F1, the chapter Growth.)
2. A flock of 160 birds loses 8 and gains 30. What is the new number, and by what share has the flock grown? (Volume F1, the chapter Honest digits, and school arithmetic.)
3. What is the difference between a state variable and a parameter of a model? (Chapter 1, What a model is for.)
4. A model of a pond leaves out the frost. Is that a mistake or an assumption? What must you do with it? (Chapter 1, What a model is for.)
5. What does the derivative of a function tell you about its graph at one point? (A first course of calculus.)
:::

## The map of the chapter

@fig:f5-02-chapter-map shows the path. The first three stops build a rule, and the next two draw it and test where it rests.

::: figure fig:f5-02-chapter-map {fig=f5-02-chapter-map width=0.9 alt="A path with nine stops in two rows, each with a small icon: a crane, dots that climb, a crowded box, a curve with a staircase, a line that touches a curve, a jagged line, a jar with beetles, three circles of growing size, and a warning triangle."}
Nine stops, in the order you meet them: @sec:cranes-counted-each-winter, @sec:the-same-factor-each-year, @sec:a-year-with-a-crowd, @sec:walking-on-a-cobweb, @sec:the-slope-at-a-fixed-point, @sec:two-year-cycles-and-chaos, @sec:beetles-in-a-jar, @sec:discrete-steps-across-scales and @sec:discrete-steps-wrong-ideas.
:::

## Predict

Write your answers on paper and keep it.

1. A meadow has room for 1,000 plants of one kind, and there are 100 now. When there is room, each plant leaves 1.5 plants for the next year. Draw the numbers of the next ten years as dots. Now draw them again for plants that leave 3.3 each. What changes?
2. A rule has no chance in it: the same number in gives the same number out. You run it twice, once from 500 plants and once from 501. How far apart can the two runs be after 11 years?

@sec:two-year-cycles-and-chaos answers both.
