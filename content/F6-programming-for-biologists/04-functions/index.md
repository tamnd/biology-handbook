---
title: Functions
---

::: figure fig:f6-04-opening-plate {fig=f6-04-opening-plate width=1 alt="Five sheets of data on the left lead into one box, a step of a program, where a plus sign turns into a minus sign. Five coiled shapes come out on the right, all coiled the wrong way round. Below, one coil stands beside its mirror image."}
One step of one program, used for five sets of measurements. The step turned plus into minus, and five shapes of proteins came out wrong. The coils are signs for the shapes, not drawings of the real proteins.
:::

A living cell keeps pumps in its membrane. They are proteins, and some of them push harmful substances out of the cell. To see how such a pump works, you need its shape. From 2001 on, one group published the shapes of pumps of bacteria, and other laboratories explained their own results with these shapes.

In 2006 another laboratory found the shape of a related pump, and it did not fit. The group looked for the reason. It lay neither in the cells nor in the measurements. A computer program that the group used had changed a sign: plus had become minus. The shapes had come out with the wrong hand, as a left glove is the wrong shape for a right hand, and the chain of the protein was laid through them in a wrong way. Five papers were withdrawn [@petsko2007; @changretraction2006].

Look at @fig:f6-04-opening-plate and count the faults. There were five wrong results, but only one wrong step. Each set of measurements went through the same program, so one fault reached them all. For five years, other people compared their work with the wrong shapes [@petsko2007].

Should you fear steps that are used again and again? It is the other way round. A step that stands in one place has one place to test and one to repair. A step that was copied five times has five. Go has a tool for a step with a name of its own: the function. In this chapter you write your first ones, for cells of different size, for yeast in a flask and for the letters of a virus. How do you write a step once, so that you can use it everywhere, and what should it say when it has no answer?

## Goals

After this chapter you can:

- write a function with inputs, units and a result, and call it with different living things;
- follow a call box by box;
- cut a task into functions with one job each, and write their comments;
- write a function that gives an error when it has no answer;
- explain why a function cannot change the number that you gave it;
- join small functions to larger ones, and compare the result with a value that you know.

## Are you ready?

The questions come from Chapters 2 and 3 and Volume F4. The answers are at the start of the solutions.

::: check chk:f6-04-ready
1. What do `width := 5.0` and, on a later line, `width = 6.0` do?
2. What is `7 / 2` in Go when both numbers are whole numbers?
3. In a text `s` of four letters, which letters are `s[0]` and `s[3]`?
4. When do the lines inside the braces of an `if` run?
5. You count 21 cells in a small drop. Would the next drop from the same flask hold 21 cells too? (Volume F4.)
:::

## The map of the chapter

@fig:f6-04-chapter-map shows the way.

::: figure fig:f6-04-chapter-map {fig=f6-04-chapter-map width=1 alt="A winding path with six numbered stops: three round cells, a box with arrows in and out, a grid with dots, a strip of letters with a question mark, two boxes with a number, and three joined boxes."}
Six stops. One rule for three cells (@sec:say-it-once-in-a-function), what goes in and out (@sec:what-goes-in-and-what-comes-out), one job each (@sec:one-job-for-each-function). Then a strange letter (@sec:when-a-function-cannot-answer), a dish that does not grow (@sec:what-a-function-may-change), and a flask of yeast (@sec:functions-made-of-functions).
:::

## Predict

Write your answers down before you read on.

1. A cell is twice as wide as another, and both are round. How many times more does it hold?
2. `cells` is 100. You give it to a function that doubles its input and prints the result. What is `cells` afterwards?
3. A function gives the share of the letters G and C in a text. What should it say about a text with no letters?

The answers come in @sec:say-it-once-in-a-function, @sec:what-a-function-may-change and @sec:when-a-function-cannot-answer.
