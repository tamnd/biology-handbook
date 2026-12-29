---
title: A language made for tables
---

The first three penguins of the table weigh 3,750 g, 3,800 g and 3,250 g. By how much does each differ from the mean of the three? On paper you add the three and divide by 3, which gives 3,600 g. Then you subtract three times: 150, 200 and -350.

In Go this takes a loop for the mean and a second loop for the subtraction. Here is a whole program in R, in the file `masses.R`, and under it the run:

```r file=examples/F6/c15vector/masses.R.txt region=masses
# Body masses in g of the first three penguins of the table.
masses <- c(3750, 3800, 3250)
mean(masses)
masses[1]
masses - mean(masses)
```

```text file=examples/F6/c15vector/session.txt region=masses
$ Rscript masses.R
[1] 3600
[1] 3750
[1]  150  200 -350
```

Read it line by line.

- The sign `#` starts a comment, as `//` does in Go.
- `c(3750, 3800, 3250)` puts three values in a row. R calls such a row a *vector*, and `c` is short for "combine". The arrow `<-` puts the row into a box with the name `masses`. Read it as "gets": masses gets these three values [@rintro2026].
- `mean(masses)` is a call of a function that comes with R. Nobody had to write it, and no line prints the answer: a value that stands by itself on a line is printed.
- `masses[1]` asks for one place of the row.
- `masses - mean(masses)` subtracts one number from a whole row, and three answers come out.

There is no `package`, no `main` and no compiler that you see. The command `Rscript` reads the file from the top and does one line after the other. The `[1]` at the left of each output line is a help for the eye. It says that the line begins with place 1 of the answer.

## A whole row at once

The last line of the program is the heart of R. A sign such as `-` or `*` works on each place of a row, and the loop is hidden inside. @fig:f6-15-boxes draws it. This is an [[array-operation]], and Chapter 14, Reading Python, meets the same idea.

::: figure fig:f6-15-boxes {fig=f6-15-boxes width=1 alt="Above, the same three masses, 3750, 3800 and 3250, stand twice in a row of three boxes. At the left, under Go, the places are 0, 1 and 2. At the right, under R, they are 1, 2 and 3. Below, the row 3750, 3800, 3250 minus one box with 3600 gives a row of three boxes with 150, 200 and minus 350. The box with 3600 is drawn again, pale, under each of the three masses."}
Above: one row of masses, and the numbers of its places in two languages. Below: the mean is used again for each place of the row.
:::

## R counts from 1

Look at the upper half of the figure. The first bird is `masses[0]` in Go and `masses[1]` in R. Neither is wrong. A place in Go says how many steps you go from the start, and a place in R says which one it is.

What happens when you forget which language you are in? This program asks for place 0, and it also has a bird that nobody weighed:

```r file=examples/F6/c15vector/hole.R.txt region=hole
masses <- c(3750, 3800, 3250, NA)
mean(masses)
mean(masses, na.rm = TRUE)
masses[0]
```

```text file=examples/F6/c15vector/session.txt region=hole
$ Rscript hole.R
[1] NA
[1] 3600
numeric(0)
```

The last line of the output, `numeric(0)`, is a row of numbers with nothing in it. There was no error, and the script went on. In R an empty row can travel through ten more lines before a strange result shows up. When you see `numeric(0)`, go back and look for a place that does not exist.

## A hole stays a hole

Now the first line of the output. The mean of four birds, one of them NA, is NA. R has a sign for a [[missing-value]] inside the language, and it follows a plain rule: a sum with an unknown number in it is unknown [@rintro2026].

This is honest, and it answers the first question of the opening page. If you want the mean of the birds that were weighed, you must say so. The words `na.rm = TRUE` mean "remove the NAs: yes".

So `na.rm = TRUE` in the script of another person is a decision, and you can ask about it. How many birds were left out? Why had they no mass? The tools of other languages decide in another way. The function `mean` of the Python tool pandas skips the holes when you say nothing [@pandasmean2026]. For the 344 rows of the penguin table it gives 4,201.8 g, and the mean of the same column in R is NA.

::: check chk:f6-15-heavier-bird
In `masses.R` you change 3250 to 4250. Write down the three lines of the output before you look at the answer.
:::
