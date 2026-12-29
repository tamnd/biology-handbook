---
title: The penguin table in pandas
---

At nest number 2 on Torgersen one Adélie penguin was weighed and its partner was not. You met them in Chapter 7, Files and tables. There your Go program read the table, left out the birds with holes, and printed the mean mass of each species. It took about 150 lines in two files. Somebody at another desk had the same question and the same file. Here is what they wrote:

```python file=examples/F6/c14penguins/penguins.py.txt region=penguins
import numpy as np
import pandas as pd

FLIPPER = "Flipper Length (mm)"
MASS = "Body Mass (g)"

table = pd.read_csv("penguins-raw.csv")
birds = table.dropna(subset=[FLIPPER, MASS])
print(len(table), "rows,", len(birds), "birds")

kind = birds["Species"].str.split().str[0]
print(birds.groupby(kind)[MASS].agg(["count", "mean"]).round(1))

slope, start = np.polyfit(birds[FLIPPER], birds[MASS], 1)
print(f"{slope:.2f} g for each mm, start {start:.1f} g")
```

```text file=examples/F6/c14penguins/session.txt region=penguins
$ python3 penguins.py
344 rows, 342 birds
           count    mean
Species
Adelie       151  3700.7
Chinstrap     68  3733.1
Gentoo       123  5076.0
49.69 g for each mm, start -5780.8 g
```

The means are your means: 3700.7, 3733.1 and 5076.0 g. So the two programs do the same steps. Now find each step.

## A table with names

`pandas` is a library for tables, and by habit it gets the short name `pd` [@mckinney2010]. The line `pd.read_csv` opens the file, reads it with respect for the quotation marks, and gives back the whole table.

::: definition def:f6-14-data-frame (Data frame) {lean="none: a term of data handling, not a statement of mathematics"}
A **data frame** is a table in the memory of a program. It has named columns of the same length, each column holds one kind of value, and one row holds the values that belong together.
:::

To see a table, print its first rows. `head(4)` gives four of them, here with three of the 17 columns:

```text file=examples/F6/c14penguins/session.txt region=look
$ python3 look.py
      Island  Body Mass (g)     Sex
0  Torgersen         3750.0    MALE
1  Torgersen         3800.0  FEMALE
2  Torgersen         3250.0  FEMALE
3  Torgersen            NaN     NaN
```

The numbers at the left, 0 to 3, are the names of the rows. `NaN` in the last row is the partner at nest number 2. In the file its cells say NA, and `read_csv` made holes of them. So the [[missing-value|missing value]] is found before you ask.

`table["Body Mass (g)"]` gives one column, and with a column you can do what you did with an array: take off 150, compare, ask for the mean. When two names stand in the brackets, as in `birds[[FLIPPER, MASS]]`, you get a table with these two columns.

## Step beside step

@fig:f6-14-table-steps puts your Go program and the Python program side by side.

::: figure fig:f6-14-table-steps {fig=f6-14-table-steps width=1 alt="Five steps between a column of Go names and a column of Python names. readPenguins and read_csv: a table of 344 rows. skipped and dropna: 342 birds. map and groupby: 151 circles, 68 squares, 123 triangles. mean and mean: 3,701, 3,733 and 5,076 g. fitLine and polyfit: a line through the points, 49.69 g/mm."}
One analysis, two languages. The steps and the numbers are the same, and each language has its own name for a step. Data from the penguins of the Palmer Archipelago [@horst2020].
:::

| Line | What the machine does |
| --- | --- |
| `table.dropna(subset=[FLIPPER, MASS])` | makes a new table without the rows that have a hole in one of these two columns |
| `birds["Species"].str.split().str[0]` | cuts each long name at the spaces and keeps the first word, such as `Adelie` |
| `birds.groupby(kind)[MASS]` | puts the masses into groups, one for each word in `kind` |
| `.agg(["count", "mean"])` | counts the values of each group and takes their mean |
| `.round(1)` | keeps one decimal in the printed table |
| `np.polyfit(x, y, 1)` | fits a line by [[least-squares]] and gives the slope, then the start |
| `f"{slope:.2f} g"` | writes the value of `slope` with two decimals into a text, as `%.2f` does in Go |

Long lines with points read from left to right, like a sentence: take the birds, group them by kind, look at the mass, count and average, round. When such a line is too much at once, cut it at a point and print the first half. This is a fair way to read any program.

The last line of the output says that a penguin with a flipper 1 mm longer has on average 49.69 g more mass. This [[regression-line|line]] goes through all three species together. Chapter 15, Reading R, asks whether one line is enough.

::: check chk:f6-14-flipper
You want the mean flipper length of each species in place of the mean mass. Which word do you change? What will the number beside `Gentoo` be near?
:::

## What the short program does not say

Your Go program printed two notes: line 5 and line 273 left out, and why. The Python program prints 344 rows and 342 birds. Two rows are gone, and the reader has to do the subtraction. A stranger who does not print both numbers hides even this. `dropna` is a decision, and it takes one word. Look for this word in each program that you read.

There is a decision that is quieter still, because nobody wrote it down. African penguins (*Spheniscus demersus*) breed on the coasts of Namibia and of South Africa [@parsons2016]. Think of a file with four colonies, with made-up numbers. Two lie in Namibia, with 30 and 50 nests, and two in South Africa, with 120 and 80. The country stands in a column as a code of two letters: ZA for South Africa, and NA for Namibia [@geonamescountries2026]. How many nests does each country have? By hand: 80 and 200.

```python file=examples/F6/c14country/country.py.txt region=country
import pandas as pd

table = pd.read_csv("colonies.csv")
print(table.groupby("country")["nests"].sum())

table = pd.read_csv("colonies.csv", keep_default_na=False)
print(table.groupby("country")["nests"].sum())
```

```text file=examples/F6/c14country/session.txt region=country
$ python3 country.py
country
ZA    200
Name: nests, dtype: int64
country
NA     80
ZA    200
Name: nests, dtype: int64
```

The first answer has one country. `read_csv` takes the text NA for a hole, together with 18 other texts such as `NULL`, `n/a` and the empty cell, and `groupby` leaves out the rows whose group is a hole [@pandasdocs2026]. Namibia is not in the result. There was no error and no warning. With `keep_default_na=False` the letters stay letters, and the country is back.

For the body mass, NA was a hole and the library was right. For the country, NA is a name and the library was wrong. No library can tell the two apart, because the file has the same two letters in both. A person who knows penguins can.

So read a program that reads a table with three questions. Which rows went out? Which texts became holes? And does the sum of the groups give the number of rows that came in?
