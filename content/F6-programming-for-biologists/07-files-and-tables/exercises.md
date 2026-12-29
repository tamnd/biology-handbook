---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Write down your prediction before you run anything. Tables that are not from the penguins are examples with made-up numbers.

::: exercise exr:f6-07-count-the-cells {level=1 kind=computation}
How many cells does a reader that respects the quotation marks find in each line? How many pieces does a cut at each comma give?

1. `N1A1,"Adult, 1 Egg Stage",181`
2. `B,9,27,`
3. `"Hue, Viet Nam","7,5",12`
:::

::: exercise exr:f6-07-zero-or-hole {level=1 kind=context}
Write `0` or `NA` for each cell.

1. You looked into the nest and found no egg.
2. The rain washed the number of eggs off the paper.
3. A plant died on day 5. The column is "height on day 9".
4. A light trap ran all night and caught no moth.
5. The battery of the light trap was empty.

One of the five needs a word of explanation beside the table. Which one, and why?
:::

::: exercise exr:f6-07-the-word-nan {level=1 kind=context}
You take the program with the four cells from @sec:the-empty-cell-of-a-table and change the text `"NA"` to `"NaN"`. `ParseFloat` accepts this word: it stands for "not a number", and it gives a value and no error [@gostrconv2026]. Any sum with this value is again NaN.

1. Predict the last two lines of the output.
2. Which rule of a cleaning program would catch such a cell?
:::

::: exercise exr:f6-07-close-the-account {level=1 kind=computation}
A program reads a file of 1,201 lines with one header line. It says "1,164 kept" and prints 35 notes. What should you do before you use the result?
:::

::: exercise exr:f6-07-size-of-a-table {level=1 kind=estimation}
The penguin file has 53,098 letters in 345 lines. About how many letters does one line have? A study plans a table of the same kind with one million rows. How large will the file be, in megabytes, when one letter takes one byte?
:::

::: exercise exr:f6-07-make-it-tidy {level=1 kind=data}
A class counted birds at two ponds, in the morning (m) and in the evening (e):

| pond | ducks m | ducks e | coots m | coots e |
| --- | --- | --- | --- | --- |
| North | 12 | 7 | 3 | 5 |
| South | 0 | 4 | NA | 2 |

Write the header of the tidy table and its rows. How many rows are there, and how did you know the number before you wrote them?
:::

::: exercise exr:f6-07-zero-by-species {level=2 kind=computation}
Of the 152 Adélie rows one has no mass, and of the 124 gentoo rows one has no mass. The means without the holes are 3,700.66 g for 151 birds and 5,076.02 g for 123 birds. What does each mean become when NA counts as 0? Why does the gentoo mean lose more?
:::

::: exercise exr:f6-07-mean-of-means {level=2 kind=computation}
A colleague wants the mean mass of all 342 birds. They add up the three means, 3,700.7 g, 3,733.1 g and 5,076.0 g, and divide by 3.

1. What do they get?
2. The mean over all the birds is 4,201.8 g. Which step went wrong? Get the right value from the three means and the numbers of birds, 151, 68 and 123.
:::

::: exercise exr:f6-07-the-empty-copy {level=2 kind=context}
A student wrote this function to count the rows of a table, and made a copy of the table first.

```go file=examples/F6/c07erase/main.go region=count
// countRows says how many rows a table has.
func countRows(name string) (int, error) {
    file, err := os.Create(name)
    if err != nil {
        return 0, err
    }
    defer file.Close()
    rows, err := csv.NewReader(file).ReadAll()
    return len(rows), err
}
```

`copy.csv` had 345 lines before the run. The program printed `0 rows` and no error. After the run the file `copy.csv` had 0 lines. Find the word that did it. What does this problem say about the raw file?
:::

::: exercise exr:f6-07-faults-that-pass {level=2 kind=data}
Here is the first run of the lab in @sec:penguins-in-three-groups, on the table with eight made-up birds:

```text file=examples/F6/c07penguins/session.txt region=messy
$ go run . messy.csv
line 4: left out, species is "Adelie penguin (Pygoscelis adeliae)"
line 6: left out, flipper length is "217,5"
6 kept, 2 left out
Adelie     20625.0 g
Chinstrap      0.0 g
Gentoo         NaN g
```

1. Which faults did the program catch, and which passed?
2. Why does the chinstrap mean say 0.0?
3. Write rule 5 as an `if` for the body mass, so that it catches `NaN` as well. Which fault is still there?
:::

::: exercise exr:f6-07-species-and-sex {level=2 kind=data}
Change the program so that it groups the birds by species and sex. A bird whose sex is NA stays out of the groups.

1. What can you use as the name of a group in the map?
2. The run gives the table below. How many birds does it hold, and where are the others?
3. In which species is the difference between the sexes smallest?

```text file=examples/F6/c07sol3/session.txt region=run
$ go run . penguins-raw.csv
Adelie FEMALE      73  3368.8 g
Adelie MALE        73  4043.5 g
Chinstrap FEMALE   34  3527.2 g
Chinstrap MALE     34  3939.0 g
Gentoo FEMALE      58  4679.7 g
Gentoo MALE        61  5484.8 g
```
:::

::: exercise exr:f6-07-sorting-dates {level=2 kind=context}
The date of the first egg is written as `2007-11-09`. Go compares texts letter by letter from the left, so `"2007-11-09" < "2007-11-16"` is true.

1. Sort these as texts: `9/11/2007`, `16/11/2007`, `1/12/2009`. Is the order the order of the days?
2. Why does the form year, month, day with two digits for the month and the day sort well?
:::

::: exercise exr:f6-07-large-sample {level=2 kind=context}
A report says: "We measured 400 seedlings. For 60 of them the sensor gave no reading, and we removed them. With 340 plants left, this cannot affect the mean." Judge the claim. Give one reason for the missing readings that makes it true and one that makes it false.
:::

::: exercise exr:f6-07-count-the-holes {level=3 kind=context}
Write a program that prints, for each column of the raw penguin table, how many cells are NA, and leaves out the columns without a hole. Compare your counts with @fig:f6-07-missing-map. Which column has the most, and is that a fault of the table?
:::

::: exercise exr:f6-07-your-own-table {level=3 kind=data}
Choose something at home that you can measure 20 times in a week, such as the length of leaves of two plants or the number of birds at a feeder. Before you start, write the header of a tidy table, the code for a missing value, and a README of five lines. Then fill the table, and let the program of this chapter, changed for your columns, print the mean of each group and its list of decisions. Use no names, health data or places of people.
:::
