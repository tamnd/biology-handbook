# Finches of Daphne Major

**The data are not here yet.** This folder has no `SHA256SUMS` and no `extract/`, and it gives no result. On 2026-12-28 Dryad gave the files only to a person who is logged in. A chapter must not print a number from this data set before the extract is here.

## What is known without the files

- The data set is one file, `Files for Dryad.zip`, of 102,131 bytes. The page says that it holds one readme file and 82 single files, which are the data behind the figures of the book in `CITATION.md`.
- So the files are probably small tables, one for each figure or part of a figure. The page does not say that it has a table of all birds.
- The page does not name the columns, the units or the years. It is not known whether a file covers the drought of 1977. Look for this first, because the lab of Chapter 5 depends on it.

## How to complete this folder

1. A person logs in to Dryad, opens the page of the data set, and downloads the files into a new empty folder outside this repository.
2. Run `python3 -I fetch.py FOLDER`. It checks each file against the size and the MD5 sum of Dryad and writes `SHA256SUMS`.
3. Read the readme file, and find the files with the size of the beak by year and the birds before and after the drought of 1977.
4. Write the extract, and put here the columns, the units, the number of rows, the mean beak size by year and the shift. If no file covers 1977, say so here and in the lab.
