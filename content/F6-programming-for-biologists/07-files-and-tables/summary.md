---
title: Summary
---

- A data file is one row of letters. A scanner reads it line by line, and `log.Fatal` stops with a message when the file is not there (@sec:what-is-inside-a-data-file).
- A comma inside quotation marks belongs to the cell. A cut at each comma gave a mean mass of 200.9 g without an error. The reader of `encoding/csv` respects the quotes, and a column found by its name stays right when the table grows (@sec:commas-quotes-and-columns).
- In a tidy table each column is one variable and each row is one observation. A loop inside a loop turns a table with one column for each day into this shape (@sec:one-row-one-observation).
- NA says that nobody knows. For `"NA"` the function `ParseFloat` gives 0 and an error, and only the error counts. One false zero among four birds moved the mean by 900 g (@sec:the-empty-cell-of-a-table).
- Write the rules first. Each row is kept or gets a note with its line and the reason. The raw file is read and never written (@sec:a-program-that-notes-its-decisions).
- The mean masses of the 342 birds with both measurements are 3,700.7 g for the Adélie, 3,733.1 g for the chinstrap and 5,076.0 g for the gentoo penguin (@sec:penguins-in-three-groups).

@fig:f6-07-summary puts the chapter on one picture.

::: figure fig:f6-07-summary {fig=f6-07-summary width=1 alt="A penguin leads to the raw table with a small lock, and then to a sheet with the program and its rules. One arrow leads up to a clean table and three groups of signs, another down to a list of decisions with two lines."}
The chapter in one picture. Tell the story with the words covered: what stays as it is, who decides, and what comes out of each door.
:::

## New terms

| New term | Section |
| --- | --- |
| tidy table | @sec:one-row-one-observation |
| missing value | @sec:the-empty-cell-of-a-table |

## Recall

Close the book and answer on paper. These questions go back to earlier chapters and to Volume F4.

::: check chk:f6-07-recall
1. What does the compiler find, and what can it not find? (Chapter 1.)
2. A loop starts with `i := 0` and runs while `i < 4`. Which values does `i` take, and how many are there? (Chapter 3.)
3. A function gives back a number and an error that is not `nil`. What is the number worth? (Chapter 4.)
4. In a slice of five values, what is the number of the last place? What happens when you ask for place 5? (Chapter 5.)
5. What do you compare in a test of the function `mean`? (Chapter 6.)
6. Two groups have the same mean and different standard deviations. How do their graphs differ? (Volume F4, Chapter 7.)
7. Four leaves of one plant are measured. Is the unit of the experiment the leaf or the plant? (Volume F4, Chapter 4.)
:::
