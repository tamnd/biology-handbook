---
title: Tests
---

::: figure fig:f6-06-opening-plate {fig=f6-06-opening-plate width=1 alt="Two drawings of the same protein on the two sides of a dashed line. On the left a chain winds upward as a right-handed coil in a pale cloud, with a side arm at the lower left. On the right stands its mirror image: the coil is left-handed, and the arm is at the lower right. The left one is marked the molecule, and the right one is marked the mirror image."}
A coil of a protein and its mirror image, as a sketch that is not to scale. The coils of proteins are right-handed. One wrong sign in a program turned the picture of a molecule into its mirror image, and nothing on the screen said so.
:::

In Chapter 4, Functions, a small program changed a sign, and five articles on the pumps of bacteria had to be withdrawn. One question was left over: how could anybody have seen it?

One of the pumps was MsbA. It sits in the inner membrane of the gut bacterium *Escherichia coli* and moves molecules of fat from one side to the other. What came out of the program was the mirror image of the molecule, as in @fig:f6-06-opening-plate. The program ran without a message, and its output looked like a protein. For five years other groups tried to fit their own measurements to it, and often they did not fit [@petsko2007]. The fault was found only when two researchers in Zürich published the structure of a relative of MsbA [@dawson2006; @miller2006; @changretraction2006].

The mistake was an honest one. One thing was missing: a run on a molecule whose shape was known beforehand. With a known protein, the mirror image would have caught the eye.

One day such a small program will be yours. How do you know that it is right?

## Goals

After this chapter you can:

- write a test that compares the output of a function with an answer that you worked out by hand, and run it with `go test`;
- write the test before the function, and use it to find out what the function has to do;
- choose cases for a table of tests: the usual, the edges, and what the function must refuse;
- search for a fault in small steps, with the smallest case that fails and a look in the middle;
- state a rule that holds for every input, and let the machine test it on thousands of them;
- say what a test that passes does not show.

## Are you ready?

These questions come from earlier chapters of this volume. The answers are at the start of the solutions.

::: check chk:f6-06-ready
1. What does `share, err := gcFraction("GGGCGGNGACCT")` put into its two boxes? (Chapter 4, Functions.)
2. Why is it a risk to ask whether two numbers of the type `float64` are equal with `==`? (Chapter 2, Names and numbers.)
3. A slice holds structs. How do you go through them one by one? (Chapter 5, Many things.)
:::

## The map of the chapter

@fig:f6-06-chapter-map shows the way.

::: figure fig:f6-06-chapter-map {fig=f6-06-chapter-map width=1 alt="A winding path with six numbered stops and a small picture at each. One, a known answer, a balance with a weight. Two, the test first, a young maize plant beside an empty sheet. Three, a table of cases, a card with rows and ticks. Four, a failed test, a moth under a magnifying glass. Five, a rule for all, three dots joined to a triangle. Six, what is left, a row of letters that ends in small ones."}
Six stops. You compare a program with a known answer in @sec:a-known-answer-first, write the test before the code in @sec:the-test-before-the-code, and collect cases in @sec:a-table-of-test-cases. You hunt a fault in @sec:when-a-test-fails, test a rule in @sec:a-rule-for-every-input, and look at the limits in @sec:what-tests-cannot-show.
:::

## Predict

Write your answers on paper before you read on.

1. A function should give the share of G and C in a piece of DNA. By a slip it counts G and A. You test it with the piece TCGA. Does the test fail?
2. Maize grows only above \qty{10}{°C}. One night has \qty{4}{°C}, and the day after it \qty{20}{°C}. How much warmth above \qty{10}{°C} does the plant get, on average over night and day?

@sec:a-table-of-test-cases answers the first question. @sec:the-test-before-the-code answers the second, and it shows that careful people have given two answers.
