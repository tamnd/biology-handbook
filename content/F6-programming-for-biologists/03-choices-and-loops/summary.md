---
title: Summary
---

- With `if` and `else` a program takes one of two ways, and with `switch` one of several. The condition is a question with the answer `true` or `false`. In a `switch` the first yes wins, so the order of the cases counts (@sec:one-seed-one-question).
- A loop repeats the same lines, once for each thing or as long as a condition holds. `for seed := range 10000` runs through the numbers 0 to 9999 (@sec:ten-thousand-seeds-in-a-loop).
- A text is a row of letters with the indexes 0, 1, 2 and so on. In people's counting the first letter is letter 1, and in Go it is index 0 (@sec:a-walk-along-dna).
- To count or to add up, make a box before the loop, change it inside the loop, and use it after the loop. A box that is emptied in each round forgets everything but the last thing (@sec:count-and-add-in-a-loop).
- A loop that waits needs a condition that becomes false one day. Ask for "near enough" and not for an exact hit. `continue` skips the rest of a round, and `break` leaves the loop (@sec:a-loop-that-waits).
- Most faults of a loop sit at its two ends. A step too many can stop the program with a panic, and a step too few says nothing (@sec:one-step-too-many).
- The same few lines serve ten seeds and three billion letters, and a fault in them is repeated as often (@sec:choices-and-loops-across-scales).

The milestone program of this part of the volume gets its middle from this: go through all rows, and keep a count and a sum.

@fig:f6-03-summary puts the chapter on one picture.

::: figure fig:f6-03-summary {fig=f6-03-summary width=1 alt="Three parts. Choose: a bean at a fork with the ways true and false. Repeat: a ring of six beans with an arrow around it, and one bean that is asked the question. Keep: a box count and a box sum that are filled from the ring. Below runs a row of six letter boxes with the indexes 0 to 5, and the two end boxes are marked check both ends."}
Choose, repeat, keep. Cover the words and say what each part does, and which two boxes at the bottom you check first when a loop gives a strange number.
:::

## New terms

| New term | Section |
| --- | --- |
| conditional statement | @sec:one-seed-one-question |
| loop of a program | @sec:ten-thousand-seeds-in-a-loop |
| round | @sec:ten-thousand-seeds-in-a-loop |
| index | @sec:a-walk-along-dna |

## Recall

Close the book and answer on paper.

::: check chk:f6-03-recall
1. What is the difference between `=` and `==`?
2. In a `switch`, two cases are true for the same bean. Which one is taken?
3. Which numbers does the box `i` hold, one after another, in `for i := range 4`?
4. Name the three parts of `for i := 0; i < len(dna); i++`, and say when the machine does each.
5. Where do you put the line that makes the box for a sum, and why there?
6. What do `continue` and `break` do?
7. A text has 20 letters. Which index does its last letter have, and what happens if the program asks for `dna[20]`?
8. Why does `24 / 48` give 0 in Go when both are whole numbers? (Chapter 2.)
9. What is the difference between an error message of the compiler and a program that stops during its run? (Chapter 1.)
10. The mean of a small sample can lie far from the mean of the whole drawer. Name one way to make it more reliable. (Volume F4, Chapter 7.)
:::
