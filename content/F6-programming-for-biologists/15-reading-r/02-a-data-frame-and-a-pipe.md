---
title: A data frame and a pipe
---

At nest number 2 of the study one adult was measured and its partner was not. You know that pair from Chapter 7, Files and tables. There it took two files of Go to read the table and to leave such a bird out with a note. An R script does the reading and the leaving out in a few lines, and your task is to find where.

## A table with names

The table becomes a [[data-frame]]: a set of columns of equal length, each with a name, and each column is a vector of the kind that you met in @sec:a-language-made-for-tables. Here is the start of a script, `birds.R`, in the style of many that you will find beside papers:

```r file=examples/F6/c15birds/birds.R.txt region=clean
library(readr)
library(dplyr, warn.conflicts = FALSE)

raw <- read_csv("penguins-raw.csv", show_col_types = FALSE)

birds <- raw |>
  rename(flipper = `Flipper Length (mm)`,
         mass = `Body Mass (g)`) |>
  mutate(species = sub(" .*", "", Species)) |>
  select(species, flipper, mass) |>
  filter(!is.na(flipper), !is.na(mass))

head(birds, 3)
```

```text file=examples/F6/c15birds/session.txt region=clean
$ Rscript birds.R
# A tibble: 3 × 3
  species flipper  mass
  <chr>     <dbl> <dbl>
1 Adelie      181  3750
2 Adelie      186  3800
3 Adelie      195  3250
```

The first two lines fetch tools. Many functions come with R itself. Others come in *packages* that people share, and `library(readr)` makes the functions of the package `readr` ready for use. The words `warn.conflicts = FALSE` keep a note from being printed.

Forget the line with `library`, and the first call of the package fails:

```text file=examples/F6/c15library/session.txt region=forgot
$ Rscript forgot.R
Error in read_csv("penguins-raw.csv", show_col_types = FALSE) :
  could not find function "read_csv"
Execution halted
```

The message says that no function of this name was found. The name is right, and the drawer that holds it is still shut.

## Read the pipe as "then"

The sign `|>` is a pipe. It takes what stands on its left and hands it to the function on its right, as the first value between the brackets. So `birds |> head(3)` is another way to write `head(birds, 3)` [@rpipe2026]. The gain is for the eye: the steps stand in the order in which they happen. Read `<-` as "gets" and `|>` as "then".

| Line | In words | Rows | Columns |
| --- | --- | --- | --- |
| `raw` | take the table as it was read | 344 | 17 |
| `rename(...)` | then give two columns short names | 344 | 17 |
| `mutate(...)` | then make a new column, `species` | 344 | 18 |
| `select(...)` | then keep three columns | 344 | 3 |
| `filter(...)` | then keep the rows with both numbers | 342 | 3 |

Three signs in this listing need a word. The backticks round `` `Flipper Length (mm)` `` hold a name together that has spaces in it. The call of `sub` cuts the first space of the name and all that follows, so that `Adelie Penguin (Pygoscelis adeliae)` becomes `Adelie`. And `!` turns a question round, as in Go: `is.na(mass)` asks whether the cell is a hole, and `!is.na(mass)` whether it is not.

So the line with `filter` is the place where two birds leave the study. It prints nothing. When you read a script, look for `filter`, `na.rm`, `na.omit` and `drop_na` first. Each of them removes something, and none of them says how much.

The output begins with a head of its own. `# A tibble: 3 × 3` says three rows and three columns; a *tibble* is the kind of data frame that these packages make. Under each name stands the kind of its values: `<chr>` for text, `<dbl>` for numbers with a decimal point, and later `<int>` for whole numbers.

## Groups without a map

In Go you kept a sum and a count for each species in a map. Here the same work has two names:

```r file=examples/F6/c15birds/groups.R.txt region=groups
source("birds.R")

birds |>
  group_by(species) |>
  summarise(birds = n(), mass = mean(mass))
```

```text file=examples/F6/c15birds/session.txt region=groups
$ Rscript groups.R
# A tibble: 3 × 3
  species   birds  mass
  <chr>     <int> <dbl>
1 Adelie      151 3701.
2 Chinstrap    68 3733.
3 Gentoo      123 5076.
```

The first line, `source("birds.R")`, runs the other script, and its boxes are there afterwards. Then `group_by` puts the rows into packets, one for each species, and `summarise` turns each packet into one row. The function `n()` counts the rows of a packet. @fig:f6-15-pipe follows seven rows on the way. Do its three means by hand.

::: figure fig:f6-15-pipe {fig=f6-15-pipe width=1 alt="Four stages with arrows between them. A table has seven rows, each with a species and a mass: 3750, 3250 and NA for the circle, 3500 and 3900 for the square, 4500 and 5700 for the triangle. After filter six rows remain. After group_by they stand in three packets of two. After summarise three rows remain with the means 3500, 3700 and 5100."}
Seven rows from the penguin table on their way through a pipe. The table gets shorter twice: once because a hole is left out, and once because two rows become one mean.
:::

The means are 3,701 g, 3,733 g and 5,076 g, the numbers of your Go program. The point at the end of `3701.` says that more digits exist and were not printed.

One habit saves much time with a long pipe. Cover all lines but the first, run the script up to there, and look at the table. Then add one line and look again.

::: check chk:f6-15-no-filter
Someone deletes the line with `filter` in `birds.R` and runs `groups.R` again. What will the three rows show? Use the rule for NA from @sec:a-language-made-for-tables.
:::

In older scripts you will meet `%>%` where this book writes `|>`. It comes from a package and does the same work in all the scripts of this chapter.
