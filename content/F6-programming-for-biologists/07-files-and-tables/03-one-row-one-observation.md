---
title: One row, one observation
---

Three bean seedlings stand on a window sill. You measure each on day 3, day 6 and day 9, and you write the heights into a table as they come: one row for each plant, one column for each day. Plant B lost its tip to a snail, so its last cell stays empty. The heights are in millimetres, and they are an example with made-up numbers:

| plant | 3 | 6 | 9 |
| --- | --- | --- | --- |
| A | 12 | 31 | 58 |
| B | 9 | 27 | |
| C | 14 | 35 | 66 |

In the file `wide.csv` the row of plant B reads `B,9,27,` with nothing after the last comma.

A person reads this table at a glance. Now ask it three questions. What is the mean height on day 6? How much does a plant grow in a day? Which measurements are above 30 mm? For the first question a program goes down a column. For the second it needs the numbers 3, 6 and 9, and they stand in the header, where names belong. For the third it must walk through all columns. Each question needs its own program, and in the next experiment, with a day 12, all of them break.

## Give each measurement its own row

The heights are nine cells of one kind of number. What makes each different is the plant and the day. So write both beside each height. @fig:f6-07-seedlings shows the same plants in both shapes.

::: figure fig:f6-07-seedlings {fig=f6-07-seedlings width=1 alt="Three bean seedlings A, B and C stand in pots, B without its tip. A wide table holds their heights on days 3, 6 and 9, with one empty cell for B. An arrow leads to a long table with nine rows of plant, day and height, from A 3 12 to C 9 66."}
One table, two shapes. Each cell of the wide table becomes a row of the long table, with its plant and its day beside it. The three heights of plant A are marked in both. An example with made-up numbers.
:::

The table on the right has a name.

::: definition def:f6-07-tidy-table (Tidy table) {lean="none: a term of data handling, not a statement of mathematics"}
In a **tidy table** each column is one variable, each row is one observation, and each cell holds one value.
:::

The name comes from a paper by Hadley Wickham, which adds that each kind of thing that you observe gets a table of its own [@wickham2014]. A variable here is a thing that you measured or noted: the plant, the day, the height. An observation is one act of looking: plant B on day 6.

What counts as one observation depends on the study. In the table of the penguins one row is one adult at one nest in one season. The nests of 2007 and the nests of 2009 stand in the same columns, and the season is a cell and not a name of a column. So this table is nearly tidy already. One cell breaks the rule: `Adelie Penguin (Pygoscelis adeliae)` holds a common name and a scientific name together.

## The program that turns the table

To turn the table by hand, you put a finger on plant A and walk along its row, writing one line for each cell. Then you go to plant B. A walk inside a walk is a loop inside a loop:

```go file=examples/F6/c07long/main.go region=long
// long gives one row for each plant and each day.
func long(rows [][]string) [][]string {
    days := rows[0][1:] // the header holds data: the days
    result := [][]string{{"plant", "day", "height_mm"}}
    for _, row := range rows[1:] {
        for i, height := range row[1:] {
            one := []string{row[0], days[i], height}
            result = append(result, one)
        }
    }
    return result
}
```

The outer loop takes one plant. The inner loop takes its cells, and `i` is the place of the cell, so `days[i]` is the day that belongs to it. The header holds the days, and `rows[0][1:]` is the header without its first name.

```text file=examples/F6/c07long/session.txt region=run
$ go run .
plant,day,height_mm
A,3,12
A,6,31
A,9,58
B,3,9
B,6,27
B,9,
C,3,14
C,6,35
C,9,66
```

Without the header the program makes nine rows for nine cells, as it must be: three plants times three days.

Now the first and the third question need one loop with one `if` each. A day 12 adds three rows and breaks nothing.

::: check chk:f6-07-tidy-or-not
A table of a bird count has the columns `site`, `sparrows`, `pigeons` and `magpies`, and each number is a count. Is it tidy when the question is "how many birds of each kind does a site have"? Which columns would the long table have?
:::

The wide shape is not wrong. It is short and good for typing. Type in the shape that keeps you from making mistakes, then let a program turn it, and keep both files.

Look once more at the row `B,9,` of the output. Its last cell is empty, and the program carried it along without a question. What should a mean do with it? Zero millimetres would be a plant that never came up.
