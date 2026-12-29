---
title: Files and tables, wrong ideas
---

Each idea has a good reason behind it. Say what is wrong before you read on.

::: misconception mis:f6-07-csv-is-a-spreadsheet (A CSV file is a spreadsheet file)
A double click opens it in a spreadsheet, so it looks like one. The file itself is a row of letters with commas and line ends (@sec:what-is-inside-a-data-file). A spreadsheet that opens it reads the cells in its own way, and when you save, it writes what it made of them. Chapter 1 showed what this did to the names of genes. Look at the file with a program that shows plain text.
:::

::: misconception mis:f6-07-cut-at-commas (To read a CSV file, cut each line at the commas)
This works for many files, and that makes it dangerous. One comma inside quotation marks moves all later cells by one place, and the program goes on with the wrong column (@sec:commas-quotes-and-columns). Use a reader that respects the quotes, and find columns by name.
:::

::: misconception mis:f6-07-empty-is-zero (An empty cell is a zero)
On a list of costs, nothing written often means nothing paid. In a table of measurements a hole means that nobody knows. The bird at nest number 2 had a mass (@sec:the-empty-cell-of-a-table). Write 0 only when you looked and found none.
:::

::: misconception mis:f6-07-dropping-is-harmless (Leaving out rows with holes is always safe)
It is safe when the reason for the hole has nothing to do with the value. When the heaviest birds are missing because the scale was too small, the mean of the others is too low (@sec:the-empty-cell-of-a-table). Count what you leave out, and ask why it was missing.
:::
