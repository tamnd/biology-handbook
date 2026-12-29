---
title: Summary
---

- A notebook holds text, cells of program and their outputs. The page is a file, and the values live in the memory of the running Python. The run number in brackets says when a cell last ran (@sec:a-notebook-from-a-stranger).
- Python marks the body of a function or a loop by the space at the left. One `return` with four spaces too many gave 0.0 in place of 0.67. Read a traceback from its last line upwards (@sec:python-beside-go).
- An operation on a whole array does the same calculation with each value. A list and an array answer differently to `* 2`, and `numpy` and `pandas` answer differently to `std` and to a hole (@sec:a-whole-column-at-once).
- A data frame is a table with named columns. `read_csv`, `dropna`, `groupby` and `polyfit` do the steps of your Go program and give the same means. By default, `read_csv` turns the text NA into a hole, and a country can get lost (@sec:the-penguin-table-in-pandas).
- A cell that ran twice gave 3,450 g in place of 3,600 g. A cell that was edited and not run left no trace in the run numbers. Of 100 notebooks of a large study, 4 gave the results of their page (@sec:cells-run-out-of-order).
- Give each new thing a new name, restart and run all cells, and put a case done by hand into an `assert`. For a change: a test for the old case, a test for the new one, one change (@sec:trust-a-notebook-after-a-test).

You can now take the Python program or the notebook of another person, run it from a new start, and check your own Go program against it.

@fig:f6-14-summary puts the chapter on one picture.

::: figure fig:f6-14-summary {fig=f6-14-summary width=1 alt="Five drawings in a row with arrows. The page, with cells 1, 3 and 4. Read, a lens over lines of text. Run all, a page with cells 1, 2 and 3. Test, three boxes that lead to one box with a tick. Use, a penguin with the number 3600.0 g."}
The chapter in one picture. Tell the story with the words covered: what the margin shows, what you do before you believe the number, and what it then says about a bird.
:::

## New terms

| New term | Section |
| --- | --- |
| computational notebook | @sec:a-notebook-from-a-stranger |
| operation on a whole array | @sec:a-whole-column-at-once |
| data frame | @sec:the-penguin-table-in-pandas |

## Recall

Close the book and answer on paper. These questions go back to earlier chapters and to Volume F4.

::: check chk:f6-14-recall
1. Why does a name such as `massGrams` help the reader of a program? (Chapter 2, Names and numbers.)
2. You ask a Go map for a name that is not in it. How do you find out that it is not there? (Chapter 5, Many things.)
3. What is a planted fault good for when you test a program? (Chapter 6, Tests.)
4. Why does the program that cleans a table never write into the raw file? (Chapter 7, Files and tables.)
5. A letter of a read has the Phred score 20. What is the chance that it is wrong? (Chapter 9, Quality.)
6. What does the seed of a random program let you do? (Chapter 11, Dice.)
7. The slope of a regression line is 49.7 g for each mm. Say in words what this means for two penguins whose flippers differ by 10 mm. (Volume F4, Chapter 14.)
:::
