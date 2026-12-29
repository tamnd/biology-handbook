---
title: One job for each function
---

Where do the 520,000 cells in each mL come from? Nobody counts half a million cells. You put a drop of the culture under a counting chamber. This is a thick glass with a grid of fine lines. Its middle square is $\qty{1}{mm}$ wide and $\qty{1}{mm}$ high, and the cover glass lies $\qty{0.1}{mm}$ above it [@marienfeldgrids2026]. So over the square stands $\qty{0.1}{mm^3}$ of culture, which is $\qty{0.0001}{mL}$. You count the cells there and divide by this volume.

@fig:f6-04-chamber shows two counts, with made-up numbers. At nine there were 52 cells in the square. By hand: $52 / 0.0001 = 520000$ cells in each mL. At noon the culture was too dense to count, so one part of it was made up to ten parts with water. Such a step is a [[dilution>]]. Now there were 21 cells in the square. The diluted culture had 210,000 in each mL, and the flask had ten times as many, 2,100,000.

::: figure fig:f6-04-chamber {fig=f6-04-chamber width=1 alt="Two square grids seen through a microscope, with round yeast cells on them. The left one, nine o'clock, holds 52 cells, not diluted. The right one, twelve o'clock, holds 21 cells, diluted ten times. A side view below shows the grid, the cover glass and the gap of 0.1 mm between them."}
The middle square of a counting chamber at two times of the day, an example with made-up numbers. There are 52 cells on the left and 21 on the right, and yet the flask on the right holds more. The cells are drawn larger than they are.
:::

## A function that prints gives nothing back

A first try could look like this. It works out the density and prints it:

```go file=examples/F6/c04chamber/testdata/report.go region=report
func report(count int, dilution float64) {
    fmt.Println(float64(count) * dilution / 0.0001)
}
```

It has no type before the brace, and no `return`. This is allowed, and `main` is such a function too. It prints the right numbers for you to read. Then you want to know how much the culture grew, and you write one call divided by the other, `report(21, 10) / report(52, 1)`. The compiler answers `report(21, 10) (no value) used as value`, and it says the same about the second call.

What stands on the screen is there for your eyes. It did not come back into the program, so there is nothing to divide.

The repair is to give each function one job. One function works out the density and gives it back. Printing is the job of another part, here of `main`:

```go file=examples/F6/c04chamber/main.go region=density
// cellsPerMl gives the cells in 1 mL of a culture from a count
// in the middle square of a counting chamber, which holds
// 0.0001 mL. dilution is 10 when 1 part of the culture was made
// up to 10 parts, and 1 when nothing was added.
func cellsPerMl(count int, dilution float64) float64 {
    return float64(count) * dilution / 0.0001
}
```

```go file=examples/F6/c04chamber/main.go region=main
morning := cellsPerMl(52, 1)
noon := cellsPerMl(21, 10)
fmt.Printf("09:00  %.0f cells per mL\n", morning)
fmt.Printf("12:00  %.0f cells per mL\n", noon)
fmt.Printf("noon over morning: %.2f\n", noon/morning)
```

```text file=examples/F6/c04chamber/session.txt region=run
$ go run .
09:00  520000 cells per mL
12:00  2100000 cells per mL
noon over morning: 4.04
```

`float64(count)` turns the whole number of cells into a number with a fraction, as you did in Chapter 2. The last line says that the culture grew by a factor of 4.04 in three hours. The function says nothing about noon or morning, so you can use it tomorrow for another flask.

How do you see that a function has two jobs? Say what it does in one sentence. If you need the word "and", it is a candidate for a cut: "works out the density *and* prints it".

## The note above the function

In a month you will not remember whether `dilution` was 10 or 0.1. The lines with two slashes tell you. Such a note, right above the word `func` and with no empty line between, is a doc comment. By the custom of Go it starts with the name of the function and says what comes back [@godoccomment2026]. In the terminal, `go doc -u cellsPerMl` prints it, and you need not open the file.

Write three things into it: what comes back, in which unit; what each input means, when the name does not say it; and when there is no answer. How the function works stands in the lines below.

::: check chk:f6-04-one-job
Which of these functions has more than one job? Give new names for the parts.

1. `leafArea` gives the area of a leaf from its length and width.
2. `readAndClean` takes a line of text, removes the spaces, turns it into a number and prints a warning.
3. `countStops` gives the number of times the letters TAA stand in a sequence.
:::

::: check chk:f6-04-tenth
Someone made one part of culture up to ten parts and calls `cellsPerMl(21, 0.1)`. What comes back? How would you notice?
:::
