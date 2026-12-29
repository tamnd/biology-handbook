---
title: Speed
---

::: figure fig:f6-13-opening-plate {fig=f6-13-opening-plate width=1 alt="A room at night with the moon in the window. A small lamp lights a desk with a computer whose screen shows an hourglass. A long ribbon of letters runs from the screen over the desk and down to the floor in folds. A person sleeps in a chair beside it. On the right stands a cabinet with many small drawers, and one drawer is open with a card in it."}
A program walks along a genome, letter by letter, the whole night. The cabinet on the right holds the same letters in another order. The chapter goes from the ribbon to the cabinet.
:::

A sequencing machine has read DNA of phage lambda, a virus of bacteria. It gives short reads of 154 letters, and it does not say where in the genome a read comes from. The genome has 48,502 letters. You have 1,000 reads, and you want a place for each of them.

So you write the program that you would follow by hand: take a piece of the read, lay it at the start of the genome, compare, move on by one letter, compare again. The program is right. On our computer it needs about half a second.

Then a colleague asks for the same with a bacterium and a million reads. The genome is about 96 times longer, and there are 1,000 times more reads. You start the program and wait. You get a cup of tea. You go home. In the morning it is still running.

Nothing is broken. The same right program takes half a second for one question and a night for another. This chapter asks why, and what to do. Do you need a faster computer? Eight computers? Shorter code? Or is it enough to look in another place, as in the cabinet of @fig:f6-13-opening-plate?

You will find that the first tool is a pencil. A person who can count steps knows before the start whether to wait for a minute or for a year.

## Goals

After this chapter you can:

- count the steps of a program, and say how they grow when the data grow;
- replace a walk through a list by a map or by a sorted list, and name the price;
- measure the parts of a program with a clock and with a benchmark, before you change anything;
- share work between goroutines without losing a count;
- decide when a program is fast enough.

## Are you ready?

The answers are at the start of the solutions.

::: check chk:f6-13-ready
1. Which letters does `genome[4:7]` give when `genome` is `GATTACAGAT`? (Chapter 5, Many things.)
2. A map gives a value and a `bool` in `place, there := table[word]`. What does the `bool` say? (Chapter 5, Many things.)
3. What is the reverse complement of `GATTACA`, and why does a search for a read need it? (Chapter 8, Sequences.)
4. How do you test a function when you have no other program for the same work? (Chapter 6, Tests.)
5. You measure one thing ten times and get ten values. Name two numbers that you would report. (Volume F4.)
:::

## The map of the chapter

@fig:f6-13-chapter-map shows the six stops.

::: figure fig:f6-13-chapter-map {fig=f6-13-chapter-map width=1 alt="A winding path with six numbered stops. One, a short word on a long ribbon. Two, five dots joined by all their lines. Three, a cabinet with one open drawer. Four, a watch above a bar with one long part. Five, four small ribbons that lead to one box. Six, a flag."}
Stop 1 is @sec:a-program-that-runs-all-night, stop 2 is @sec:count-the-steps-of-a-program, and so on to @sec:fast-enough-to-stop. The first two find out why a program is slow. The next three make it faster, and the last one says when to leave it as it is.
:::

## Predict

Write your answers down.

1. A program compares each of 1,000 reads with each other read, and you give it 2,000 reads. By which factor does the time grow?
2. One program reads two files, joins the lines of the genome, makes a table of 48,478 words and looks up 1,000 reads. Which of these four parts takes the most time?
3. Four workers count the same kind of letter and add to one shared number. Is their total too small, right, or too large?

The answers are in @sec:count-the-steps-of-a-program, @sec:measure-before-you-change and @sec:many-hands-at-once.
