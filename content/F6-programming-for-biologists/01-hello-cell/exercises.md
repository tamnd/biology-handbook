---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Write down your prediction before you run anything. Each kind of task is here: predict an output, find a fault, change a program, write one, read a program by someone else, read data, and judge a claim.

::: exercise exr:f6-01-dish-labels {level=1 kind=context}
A colleague left this program, which prints labels for three dishes of yeast. You have not seen all of it before: a tool may get two or three texts, with commas between them.

```go file=examples/F6/c01dishes/main.go region=program
// Labels for the dishes of the week.
package main

import "fmt"

func main() {
    fmt.Println("Dish A:", "sugar,", "30 °C")
    fmt.Println()
    // fmt.Println("Dish B: lost")
    fmt.Println("Dish C:", "no sugar,", "30 °C")
}
```

Predict the screen, line by line and space by space. What does the empty pair of brackets do, and what happened to dish B?
:::

::: exercise exr:f6-01-count-the-signs {level=1 kind=computation}
Line 8 of a program is one Tab and then `fmt.Println("Pupa")`.

1. At which sign of the line does the word `Println` begin? Count the Tab as one sign.
2. At which sign does the first quotation mark stand?
3. A message says `8:14`. Which sign is meant?
:::

::: exercise exr:f6-01-curly-marks {level=1 kind=data}
A friend wrote `hellocell` in a word processor, copied it into a file, and got this:

```text file=examples/F6/c01hellocell/session.txt region=error-curly
$ go run .
# hellocell
./main.go:6:14: invalid character U+201C '“' in identifier
./main.go:6:28: invalid character U+201D '”' in identifier
```

What is strange about the two signs that the message shows? What changed them, and what is the repair? Which other story of this chapter does this remind you of?
:::

::: exercise exr:f6-01-refuse-or-not {level=1 kind=context}
Say for each change to the yeast program whether the compiler refuses it, whether the output changes, or neither.

1. You delete one space inside the quotation marks of the first instruction.
2. You delete the closing brace in the last line.
3. You change the word `yeast` in the comment to `algae`.
4. You leave one empty line between two instructions.
5. You write `FMT.Println` in one instruction.
:::

::: exercise exr:f6-01-better-instruction {level=1 kind=context}
Each instruction below comes from the notes of a school class. Rewrite it so that a person who plays the machine of @lab:f6-01-be-the-machine cannot do it wrongly.

1. "Draw a leaf next to the stem."
2. "Put some seeds in the dish."
3. "Water the plant when it is dry."
:::

::: exercise exr:f6-01-a-bacterium {level=2 kind=context}
Write a program that draws a rod-shaped bacterium: one long cell with round ends, its DNA in the middle and no nucleus, and one tail. Use at most five instructions, and only the signs `.`, `-`, `(`, `)`, `~`, `'`, `o` and `O`. Draw it on squared paper first, one sign in each square.
:::

::: exercise exr:f6-01-three-faults {level=2 kind=context}
This program should print the four stages in the life of a mosquito. It has two faults.

```go file=examples/F6/c01repair/testdata/first.go.txt region=program
package main

import "fmt"

func main() {
    fmt.println("Egg")
    fmt.Println("Larva"
    fmt.Println("Pupa")
    fmt.Println("Adult")
}
```

1. Find both faults by reading.
2. The first run gives this message, and it names only one of them. Which one?

```text file=examples/F6/c01repair/session.txt region=first
$ go run .
# repair
./main.go:7:21: syntax error: unexpected newline in argument list; possibly missing comma or )
```

3. You repair that fault and run again. What do you expect now?
:::

::: exercise exr:f6-01-the-bud-leaves {level=2 kind=context}
Change the yeast program so that the bud has left the mother: two separate cells, the small one above the large one, and no ring between them. How many lines do you change or add?
:::

::: exercise exr:f6-01-numbers-of-the-study {level=2 kind=computation}
Use the numbers of @sec:hello-cell-across-scales.

1. Work out 3,436 divided by 11,117, in percent, to one decimal place.
2. How many of the 11,117 articles had no such error found?
3. You pick 20 of these articles at random. In about how many do you expect an error? Why may your own count be different?
:::

::: exercise exr:f6-01-nothing-changes {level=2 kind=context}
A student changes a word in `main.go`, goes to the terminal, types `./hellocell`, and sees the old word. The student changes the word three more times, with the same result, and then writes the program again from nothing. Name two likely causes, and one command that tells them apart.
:::

::: exercise exr:f6-01-which-gene-was-it {level=2 kind=data}
This is the end of a sorted column of gene names, an example made up for this problem: `TP53`, `VIM`, `1-Mar`, `1-Sep`, `2-Sep`. People have had genes with the symbols SEPT1, SEPT2, MARCH1 and MARC1.

1. Which names can you restore, and which one not? Give the reason.
2. What would you need to restore the last one?
3. Why did it help that the column was sorted?
:::

::: exercise exr:f6-01-no-message-no-fault {level=2 kind=context}
A colleague says: "I ran the program on all our samples. It gave no error message, so the results are right." Write two or three sentences in reply. Use the program with the four sentences about the cell as your example, and say what the colleague could do instead.
:::

::: exercise exr:f6-01-a-ladder-of-dna {level=3 kind=context}
Draw a twisted ladder of DNA on the screen: pairs of letters such as `A--T`, and between them the two strands that cross, drawn with the signs `/` and `\`. When you type the second sign as it is, this message comes:

```text file=examples/F6/c01solladder/session.txt region=error
$ go run .
# solladder
./main.go:7:17: unknown escape
```

Find out what the word "escape" means here, repair the program, and print at least three pairs. Check that each pair is a pair that DNA has.
:::

::: exercise exr:f6-01-test-your-spreadsheet {level=3 kind=data}
Open an empty sheet in a spreadsheet program that you use, or that a library or a school offers. Type each of these on a line of its own: `SEPT1`, `MARCH1`, `DEC1`, `2310009E13`, `007`, `1-2`. The fourth has the form of a RIKEN identifier, a name for a piece of mouse DNA [@zeeberg2004].

1. Make a table with three columns: what you typed, what you see, and whether anything warned you.
2. Look for a setting that makes a column plain text before you type. Repeat with it.
3. Write a rule of two or three lines for a group that shares gene lists.
:::

::: exercise exr:f6-01-recipe-for-a-search {level=3 kind=context}
You will write programs that search a list from Chapter 5 on. The recipe can come first. Write, in plain words and one instruction on each line, a recipe that finds the names in a gene list that have turned into dates. A person who does not know what a gene is must be able to follow it.

Then act as the machine and run your recipe on this list, an example made up for this problem: `ACTB`, `2-Sep`, `TP53`, `10-Mar`, `H2-K1`, `MT-CO1`. Does it catch both dates? Does it accuse a name that is right?
:::

::: exercise exr:f6-01-mutation-and-typo {level=3 kind=context}
Geneticists sort changes in a gene by what they do: some change nothing that you can see, some change the protein, and some end the protein early. Find for `hellocell` a change that alters the text but not the output, one that alters the output, and one after which there is no program. Then name one way in which your third change differs from a change that ends a protein early. Use the list of differences in @sec:from-source-to-machine.
:::
