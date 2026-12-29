---
title: Summary
---

- A slice is a row of values of one type, with numbers that begin at 0. `append` gives a longer row, `range` walks along it, and a number past the end stops the program (@sec:a-list-of-species-in-a-slice).
- `clean := raw` gives a second name for the same row. For a real copy use `make` and `copy`. A part such as `week[5:7]` shares the row too (@sec:two-slices-one-row-of-boxes).
- A map goes from a name to a value, and it is the tool for a tally. It has no fixed order. A missing name gives 0, and `ok` says whether the row exists (@sec:a-map-from-name-to-count).
- A struct keeps the facts about one animal in one box, so a sort cannot pull them apart. A function gets a copy of it, or a pointer if it must change the original (@sec:a-struct-for-one-animal).
- A slice of structs is a table. Read with `for _, b := range`, change with `birds[i]`, and sort with a small function that compares two rows (@sec:a-table-of-structs).
- `fitLine` turns the formula for the line of least squares into one loop. For the plants of 1 to \qty{240}{m^2} the slope is 0.333. Read at \qty{25}{km^2}, the line is wrong by a factor of more than ten (@sec:species-and-area-by-program).
- The slope depends on the place, the living things, the range and the method (@sec:many-things-across-scales).

@fig:f6-05-summary puts the three containers side by side.

::: figure fig:f6-05-summary {fig=f6-05-summary width=1 alt="(a) A small box birds points to a row of three boxes. (b) A card with tree sparrow 4, spotted dove 2, great egret 1. (c) A gentoo penguin beside a box with species, flipper and mass. Below, a row of three structs, and an arrow to a line through dots, solid inside the range and dashed beyond it."}
The chapter in one picture. For each of the three, say which mistake makes no noise.
:::

You can now keep the rows of a table, count its kinds, sort it, and fit a line. So the program of this volume has its middle part: from many rows to one answer with its range.

## New terms

| New term | Section |
| --- | --- |
| slice of values | @sec:a-list-of-species-in-a-slice |
| map of keys and values | @sec:a-map-from-name-to-count |
| struct | @sec:a-struct-for-one-animal |

## Symbols

| Symbol | Meaning | Where |
| --- | --- | --- |
| $x$ | a value of the measurement on the horizontal axis | @sec:species-and-area-by-program |
| $y$ | a value of the measurement on the vertical axis | @sec:species-and-area-by-program |
| $b$ | the slope of the least-squares line | @sec:species-and-area-by-program |
| $a$ | the intercept of the least-squares line | @sec:species-and-area-by-program |

## Recall

Close the book and answer on paper. The questions go back to earlier chapters, and the last two to Volume F4.

::: check chk:f6-05-recall
1. What does a machine do with an instruction that leaves something open? (Chapter 1.)
2. Why does 0.1 + 0.2 not print as 0.3 when it is worked out with variables? (Chapter 2.)
3. How many rounds does `for i := 0; i < 25; i++` make? (Chapter 3.)
4. Where do you write down what a function gives and when it fails? (Chapter 4.)
5. Name one mistake with values that the compiler finds, and one that it does not find. (Chapter 2.)
6. Why do you keep the raw record unchanged? (Volume F4.)
7. What is extrapolation, and what does the line tell you there? (Volume F4.)
:::
