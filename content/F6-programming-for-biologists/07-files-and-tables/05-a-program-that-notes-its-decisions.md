---
title: A program that notes its decisions
---

A museum drawer holds beetles on pins, and under each beetle is a small label: where, when, by whom. When a curator takes a beetle out, a slip of paper stays in its place and says who took it and why. An empty place without a slip is a loss. An empty place with a slip is a decision.

A program that cleans a table takes rows out. So let it leave a slip for each. @fig:f6-07-decisions shows the plan: one row after another comes to a gate, and at the gate it goes either into the kept table or onto a list, with its line number and the reason.

::: figure fig:f6-07-decisions {fig=f6-07-decisions width=1 alt="Four rows of a table, lines 2 to 5 of the file, wait at a gate with the word check. One arrow leads up to a box birds with the first three rows. Another leads down to a sheet skipped, which says: line 5, left out, flipper length is NA."}
Each row goes one way or the other, and nothing gets lost. The number of kept birds plus the number of slips is the number of rows.
:::

Before you write the program, write the rules, in words, on paper. Here are four:

1. The file must have the columns `Species`, `Flipper Length (mm)` and `Body Mass (g)`, with exactly these names. If not, stop.
2. The species must be one of the three spellings that we know.
3. The flipper length and the mass must be numbers.
4. A row that breaks rule 2 or rule 3 is left out, with a note.

The rules come before the result. If you look at the mean first and choose the rule after, you will find a rule that gives the mean that you hoped for.

## From a row to a penguin

The cells of a row are texts. The program needs a penguin, the `struct` of Chapter 5 with a species, a flipper length and a mass. One function does this step and no other. First it needs the three spellings. They stand in a map with the name `shortName`, which gives "Adelie" for `Adelie Penguin (Pygoscelis adeliae)`, "Chinstrap" for `Chinstrap penguin (Pygoscelis antarctica)` and "Gentoo" for `Gentoo penguin (Pygoscelis papua)`. Copy the long names from the file, letter by letter. The ending `antarctica` is an older form of the name that is now *Pygoscelis antarcticus*. Now the function:

```go file=examples/F6/c07penguins/read.go region=to-penguin
func toPenguin(row []string, at map[string]int) (penguin, error) {
    var bird penguin
    var err error
    cell := row[at[speciesColumn]]
    bird.species = shortName[cell]
    if bird.species == "" {
        return bird, fmt.Errorf("species is %q", cell)
    }
    cell = row[at[flipperColumn]]
    bird.flipper, err = strconv.ParseFloat(cell, 64)
    if err != nil {
        return bird, fmt.Errorf("flipper length is %q", cell)
    }
```

It has one shape twice over: take a cell, try to use it, and leave with a reason if this does not work. The part that is not printed here does the same a third time for the body mass, and ends with `return bird, nil`. `%q` prints the cell in quotation marks, so that a reader sees an empty cell as `""` and a space as `" "`. The value `penguin` that comes back with an error is not complete, and nobody should use it.

::: check chk:f6-07-one-bad-row
A row holds the cells `Gentoo penguin (Pygoscelis papua)`, `NA` and `5200`. What does `toPenguin` give back? What would it say about a row with the species `Gentoo`?
:::

## From a file to two lists

`readPenguins` opens the file, reads all rows with `encoding/csv` and makes the map of the columns, as in @sec:commas-quotes-and-columns. This time `columns` also looks for the three names of rule 1, and gives an error when one is not there. Then `readPenguins` walks through the rows:

```go file=examples/F6/c07penguins/read.go region=decide
for i, row := range rows[1:] {
    bird, err := toPenguin(row, at)
    if err != nil {
        note := fmt.Sprintf("line %d: left out, %v", i+2, err)
        skipped = append(skipped, note)
        continue
    }
    birds = append(birds, bird)
}
return birds, skipped, nil
```

`fmt.Sprintf` works like `Printf`, but it gives the text back in place of printing it. Why `i+2`? The first bird has `i` = 0 and stands in line 2 of the file, under the header. A note is of use only when a person can go to that line and look.

The function gives back the birds, the notes and an error. It does not print. That is the job of `main`:

```go file=examples/F6/c07penguins/main.go region=notes
for _, note := range skipped {
    fmt.Fprintln(os.Stderr, note)
}
fmt.Println(len(birds), "kept,", len(skipped), "left out")
```

The rest of `main` prints the mean mass of each species. @sec:penguins-in-three-groups reads that part.

The program has grown, so it lives in two files, `main.go` and `read.go`. Both stand in the same folder and both begin with `package main`. `go run .` takes all files of the folder together, and a function in one can use a function in the other.

```text file=examples/F6/c07penguins/session.txt region=run
$ go run . penguins-raw.csv
line 5: left out, flipper length is "NA"
line 273: left out, flipper length is "NA"
342 kept, 2 left out
Adelie      3700.7 g
Chinstrap   3733.1 g
Gentoo      5076.0 g
```

There are the two slips. Line 5 is the partner at nest number 2. Line 273 is a gentoo penguin (*Pygoscelis papua*) of the island Biscoe, with the comment "Adult not sampled. Nest never observed with full clutch." The sum 342 + 2 = 344 closes the account.

## Two ways out of a program

The notes go out through another door than the result. `os.Stderr` is the way for messages, and `fmt.Fprintln(os.Stderr, note)` is `Println` through that door. On the screen you see no difference. You see it when you send the result into a file with the sign `>`:

```text file=examples/F6/c07penguins/session.txt region=to-file
$ go run . penguins-raw.csv > means.txt
line 5: left out, flipper length is "NA"
line 273: left out, flipper length is "NA"
```

The means are in `means.txt` now. The two notes still came to the screen, in front of your eyes. A warning that slips into a file where nobody looks is no warning.

And if a column has another name? Write `Body mass (g)` with a small m into the header of a copy. The program stops before the first bird and says `no column with the name "Body Mass (g)"`. Rule 1 did its work.

## Never write into the raw file

You could open `penguins-raw.csv`, delete line 5, and need no program. After that nobody can say what stood there, and you cannot undo a rule that turned out to be wrong. So the raw file is only read, never written. The program makes the clean table, the program can be run again, and the notes say what it did. This is the habit of [[reproducibility]] from Volume F4 in its smallest form.

There is one tool to handle with care. `os.Create` makes a new file for writing. If a file with that name is there already, `os.Create` empties it, without a question [@goos2026]. Give the output another name than the input, and keep a copy of the raw file in another place.
