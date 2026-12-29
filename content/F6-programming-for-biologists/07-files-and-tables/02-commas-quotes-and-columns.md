---
title: Commas, quotes and columns
---

How heavy is a penguin of these islands? Three birds of the first rows weigh 3,750 g, 3,800 g and 3,250 g. That is about the mass of a well-fed house cat. So a mean for the whole table should be a few thousand grams.

The plan looks good. Read line after line, cut each line at the commas, take the cell of the body mass, turn it into a number, and collect the numbers in a slice. Count the names in the header from 0, as Go does, and `Body Mass (g)` has the number 12. Two tools are new. `strings.Split` cuts a text at each sign that you name and gives back a slice of pieces. `strconv.ParseFloat` reads a text and gives back a `float64` and an error. Here is the loop:

```go file=examples/F6/c07falsemean/main.go region=loop
for scanner.Scan() {
    pieces := strings.Split(scanner.Text(), ",")
    mass, err := strconv.ParseFloat(pieces[12], 64)
    if err != nil {
        continue // the header, or a cell without a number
    }
    masses = append(masses, mass)
}
```

`continue` leaves the header and the unmeasured birds out, because their pieces are no numbers. The function `mean` of Chapter 5 does the rest:

```text file=examples/F6/c07falsemean/session.txt region=run
$ go run . penguins-raw.csv
342 birds, mean body mass 200.9 g
```

No error, a sensible count, and a mean penguin of 200.9 g, the mass of a large apple. A machine that adds numbers cannot find this strange. You can, because you wrote down a guess first.

## Eighteen pieces for seventeen names

What went wrong? Do what the program did, by hand, with the third bird. @fig:f6-07-comma-shift shows a part of its line with the scissors at each comma.

::: figure fig:f6-07-comma-shift {fig=f6-07-comma-shift width=1 alt="Two rows of boxes. In the upper row the cell Adult, 1 Egg Stage is cut into two pieces, so 18 stands under flipper and 195 under mass. In the lower row the stage is one cell, and 195 stands under flipper and 3250 under mass."}
One comma too many. The stage of each bird is written `"Adult, 1 Egg Stage"`, with a comma inside the quotation marks. A cut at each comma splits this cell, and all later pieces move one place to the right.
:::

The comma inside the stage is part of the text. The quotation marks around it say so: "what stands between us is one cell". The scissors did not look at them. Each of the 344 rows was cut into 18 pieces, and the header has 17 names. So the piece with the number 12 was the flipper length, and the program told you that the mean flipper is 200.9 mm long. This is true, and it is the answer to another question.

The quotation marks are not a habit of these authors. A short document of 2005, RFC 4180, writes the format down: cells with commas, quotation marks or line ends stand in quotation marks, and a quotation mark inside such a cell is written twice [@rfc4180].

## A reader that respects the quotes

The makers of Go have written a better cutter and put it in the standard library, in the package `encoding/csv` [@gocsv2026]. Use it like this, in place of the scanner:

```go file=examples/F6/c07csv/main.go region=rows
rows, err := csv.NewReader(file).ReadAll()
if err != nil {
    return nil, err
}
at := columns(rows[0])
for _, row := range rows[1:] {
    cell := row[at["Body Mass (g)"]]
    mass, err := strconv.ParseFloat(cell, 64)
    if err != nil {
        continue // a cell without a number
    }
    masses = append(masses, mass)
}
```

`ReadAll` gives back a slice of rows, and each row is a slice of texts. So `rows[0]` is the header, `rows[1]` is the first bird, and `rows[1:]` is all the birds.

The second change matters as much. The number 12 is gone. The program looks the column up by its name, with a map that this small function makes from the header:

```go file=examples/F6/c07csv/main.go region=columns
// columns gives the place of each column name in the header.
func columns(header []string) map[string]int {
    at := map[string]int{}
    for i, name := range header {
        at[name] = i
    }
    return at
}
```

If someone adds a column on the left next year, a program with the number 12 is silently wrong, and a program with the name goes on. Run it:

```text file=examples/F6/c07csv/session.txt region=run
$ go run . penguins-raw.csv
342 birds, mean body mass 4201.8 g
```

The mean is 4,201.8 g for 342 birds. It fits the three birds that you know, and it is the mass of a penguin.

One trap is left in the map, and you met it in Chapter 5. Write `"Body mass (g)"` with a small m, and the map does not know the name and gives 0. Then `row[0]` is the name of the study. A name with a wrong letter must stop the program.

::: check chk:f6-07-which-column
In the program with the scissors, which piece would you have to take to get the body mass? Why is that a bad repair?
:::

The reader of the standard library also counts. When a row has fewer cells than the header, it stops. Here the last line of a small table is broken off:

```text file=examples/F6/c07csv/session.txt region=gap
$ go run . gap.csv
record on line 3: wrong number of fields
exit status 1
```

It names the line, so you know where to look.
