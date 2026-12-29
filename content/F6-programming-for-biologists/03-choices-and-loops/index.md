---
title: Choices and loops
---

::: figure fig:f6-03-opening-plate {fig=f6-03-opening-plate width=1 alt="An open pea pod with five round and two wrinkled peas. An arrow leads to one pea that is held up, with the question wrinkled? beside it. The way marked no goes up to a bowl of round peas with the number 5,474. The way marked yes goes down to a bowl of wrinkled peas with the number 1,850. A thin arrow, marked next pea, leads back to the pod."}
One question, asked of 7,324 peas. Gregor Mendel sorted the peas of 253 plants into round and wrinkled ones [@mendel1866]. The pod is drawn as an example.
:::

In a monastery garden in Brünn, Gregor Mendel opened the pods of 253 pea plants and looked at each pea. Is it round or wrinkled? Most pods held both kinds, so a glance at the plant did not settle it. Each pea needed its own look. At the end there were 5,474 round peas and 1,850 wrinkled ones, 7,324 in all [@mendel1866].

Think about how that work goes, as in @fig:f6-03-opening-plate. Pick up a pea. Ask the question. Put the pea on one side or the other. Pick up the next pea. The question stays the same, the pea changes, and the two heaps grow. The whole work had only two parts: a choice, and a way to go back and do it again.

A program can have both. So far your programs ran from the top line to the bottom line, once, and did the same thing on each run. In this chapter a program learns to ask "is it so?" and to take one of two ways. Then it learns to go back.

You also meet the mistakes that come with them. A loop repeats what you wrote, and it repeats a mistake with the same patience. How do you treat ten thousand seeds the same way, and how do you find out whether you did?

## Goals

After this chapter you can:

- write a question about a value as a comparison, and let a program take one of two or more ways with `if`, `else` and `switch`;
- repeat a step a fixed number of times, once for each letter of a text, or until something is reached, with the three forms of `for`;
- follow a loop with a pencil, and write down what each box in the memory holds after each round;
- count, add up and take a mean in a loop, and check the result against a value worked out by hand;
- find the usual faults: cases in the wrong order, a box that is emptied in each round, a loop that never ends, and one step too many or too few.

## Are you ready?

These questions come from the first two chapters of this volume and from F4. The answers are at the start of the solutions.

::: check chk:f6-03-ready
1. What does `massMilligrams := 420` do? (Chapter 2.)
2. What is `7 / 2` in Go when both are whole numbers, and what is `7 % 2`? (Chapter 2.)
3. In which order does the machine carry out the lines inside `func main`? (Chapter 1.)
4. You have the masses of four beans. How do you work out their mean? (Volume F4, Chapter 7.)
5. A program runs and gives no error message. What do you know about its result, and what not? (Chapter 1.)
:::

## The map of the chapter

@fig:f6-03-chapter-map shows the way. The path begins with one bean on your palm, and it ends at the edge of a row of letters.

::: figure fig:f6-03-chapter-map {fig=f6-03-chapter-map width=1 alt="A path from left to right with six numbered pictures. One, a bean with two arrows that part. Two, an open drawer with beans and an arrow that turns back. Three, a row of letter boxes with a pointer. Four, a box into which beans fall. Five, a bean in a dish of water. Six, a row of boxes with a dashed box after the end."}
Six stops, one for each of the first six sections of the chapter.
:::

## Predict

Write your answers on paper before you read on.

1. A drawer holds 10,000 beans with masses between 200 and 500 mg, spread evenly. About how many are heavier than 350 mg?
2. A bean lies in water. Each hour it takes up a tenth of the water that it still lacks. A program waits until the bean is completely full. After how many hours does the program stop?

The chapter answers both, and the second answer may surprise you.
