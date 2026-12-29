---
title: Summary
---

- A vector is a row of values, and a sign such as `-` works on all its places at once. R counts places from 1. A mean with a missing value is NA until you write `na.rm = TRUE` (@sec:a-language-made-for-tables).
- A data frame is a set of named columns. The pipe `|>` reads as "then". Look for `filter` first: it removes rows and prints nothing (@sec:a-data-frame-and-a-pipe).
- The tilde reads as "is modelled by". `lm(mass ~ flipper, data = birds)` fits a line with 49.69 g for 1 mm. With the sides swapped it is another line (@sec:what-the-tilde-means).
- `+ species` gives each species its own start, and `* species` its own start and slope. Most rows of the output are differences from a base group. The slopes are 32.8, 34.6 and 54.6 g for 1 mm, and the one slope of 49.7 mixes them with the gaps between the species (@sec:one-slope-or-three).
- A plot in `ggplot2` is a table, a rule that ties columns to axes and colours, and layers joined by `+`. The place of `colour = species` decides between one line and three (@sec:a-plot-built-in-layers).
- Go, Python and R gave the same 49.69. An agreement checks the programs, and it does not check the table or the question (@sec:one-analysis-three-languages).

@fig:f6-15-summary puts the chapter on one picture.

::: figure fig:f6-15-summary {fig=f6-15-summary width=1 alt="From a small table an arrow leads to a box with the formula mass tilde flipper times species. Under the tilde stand the words is modelled by. Two arrows leave the box: one to a table with a base and differences, the other to a plot with three lines."}
The chapter in one picture.
:::

You can now check the main number of your program with a second program in another language.

## New terms

| New term | Section |
| --- | --- |
| model formula | @sec:what-the-tilde-means |
| grammar of graphics | @sec:a-plot-built-in-layers |

## Recall

Close the book and answer on paper. These questions go back to earlier chapters and to Volume F4.

::: check chk:f6-15-recall
1. Why can `0.1 + 0.2 == 0.3` be false in a program, and what do you ask instead? (Chapter 2.)
2. Two slices share one array. You change a value through the first. What happens to the second? (Chapter 5.)
3. What makes a good known answer for a test? (Chapter 6.)
4. What are a row, a column and a cell in a tidy table? (Chapter 7.)
5. How do you find the place of a value between the first and the last tick of an axis? (Chapter 10.)
6. What does a 95 percent confidence interval promise? (Volume F4, Chapter 8.)
7. Towns that sell more ice cream have more accidents in the water. Name the lurking variable. (Volume F4, Chapter 14.)
:::
