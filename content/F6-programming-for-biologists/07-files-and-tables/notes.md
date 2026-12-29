---
title: Notes
---

## Talk about it

1. The authors of the penguin table left the two unmeasured birds in the file, with NA in each cell. They could have dropped them. What does a reader gain from two empty rows?
2. A friend cleans a table by hand in an afternoon. You write a program that takes two afternoons. In which cases is your friend right?

One thing to show a friend: open `penguins-raw.csv` in a program that shows plain text, find line 5 together, and let your friend guess what happened at that nest.

## History

Tables with commas are older than any rule for them. Programs wrote them for years, each in its own way, before Yakov Shafranovich collected the common form in RFC 4180 in October 2005. The text calls itself informational: it describes what most programs do and commands nothing [@rfc4180]. This is why you still meet files with semicolons in place of commas.

The shape of a table has its own history. People who analyse data had long put one variable in each column and one observation in each row. In 2014 Hadley Wickham gave this habit a name and called such data tidy [@wickham2014].

The penguins were measured for a study of how males and females of the three species differ in size and in food [@gorman2014]. Allison Horst and co-workers put the table into a package for teaching, free for any use [@horst2020].

## Where the idea is used

In this volume the clean penguins come back. Chapter 10, Pictures from data, draws them. Chapter 11, Chance in a machine, draws samples from them. Chapters 14 and 15 do the same steps in Python and in R, where one line reads the whole file and the questions stay the same.

## Other books

- *R for Data Science*, by Hadley Wickham, Mine Çetinkaya-Rundel and Garrett Grolemund, has a chapter on tidy data and one on missing values. It is free to read on the web and uses the language of Chapter 15 [@wickham2023].
- The pages "Organizing data in spreadsheets" by Karl Broman are a set of short rules for people who type tables by hand. They are free [@bromandataorg].

## The main papers

- K. B. Gorman, T. D. Williams and W. R. Fraser (2014) is the study behind the table. Read the part "Methods" beside the header of the file and find the source of each column [@gorman2014].
- H. Wickham, "Tidy Data" (2014), is the paper that named the shape. Read its summary first [@wickham2014].
