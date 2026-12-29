---
title: Solutions
---

## Are you ready?

::: answer chk:f6-01-ready
1. It grows a bud, a small new cell on its side. The bud gets larger, receives a nucleus, and separates from the mother.
2. It copies its DNA, so that each of the two cells gets a full set of instructions.
3. Another person who has the same data and the same steps gets the same result.
4. If a later step goes wrong, you can start again from the data as they were measured. A changed original cannot tell you what it was.
:::

## Check yourself

::: answer chk:f6-01-gaps
For example: how much yeast and how much sugar water, how long to wait and how warm, and which bubbles to count, for how many minutes. Also what counts as one bubble when two join.
:::

::: answer chk:f6-01-order
A person can, by reading ahead. A machine that takes one line at a time cannot: the first line would then speak of a "first circle" that is not there yet. The order is part of the recipe.
:::

::: answer chk:f6-01-which-line
The third instruction, with the signs `.-====-.`, draws the ring. Without it the bud would sit on the mother with a gap in the wall: six rows, no neck.
:::

::: answer chk:f6-01-two-nuclei
The fifth instruction. For example `fmt.Println(" (  ()  ()  )")`. Between the brackets of the wall there are ten signs, as before: two spaces, a nucleus of two signs, two spaces, the second nucleus, two spaces.
:::

::: answer chk:f6-01-quoted-date
The first prints `1-Sep`, and the second prints `2 + 2`. Both are texts, so the machine copies them. It does not read the first as a day or the second as a sum.
:::

::: answer chk:f6-01-order-of-lines
The screen shows "It copies its DNA." first and then "The cell grows." The word "It" now stands before the cell that it speaks of, so the story starts badly. The machine does not notice.
:::

::: answer chk:f6-01-who-notices
Only `Printn`, which is a name outside the quotation marks that does not exist. `Helo` and `stone` stand inside the text, and the machine copies them.
:::

::: answer chk:f6-01-read-address
You open `main.go` in the folder where you are and go to line 12, sign 9.
:::

::: answer chk:f6-01-find-import
The line `import "fmt"` is missing. Without it the kit of tools with the name `fmt` is not there, so the name in line 4 is undefined. Sign 2 is the `f` after the Tab.
:::

::: answer chk:f6-01-before-running
None. The compiler reads the whole text first and makes no program when it finds a mistake against the rules, so nothing runs.
:::

::: answer chk:f6-01-which-file
Send `main.go`, the source code. A person can read it and change it, and can build a new `hellocell` from it. The built file is for a machine, and often only for one kind of computer.
:::

::: answer chk:f6-01-what-is-counted
The study counted articles, and only articles with a list of gene names in a spreadsheet file. In 30.9 percent of them at least one name was wrong. An article with one wrong name among a thousand counts in the same way as an article with fifty, so the share of wrong names is another number, and the newspaper does not have it.
:::

## Recall

::: answer chk:f6-01-recall
1. It does what the words say in one of the two ways, and this need not be the way that you meant. It does not ask.
2. `go mod init` with a name, once for each folder, which makes the file `go.mod`; and `go run .`, which compiles and runs the program.
3. The file `main.go` in this folder, line 9, sign 3 of that line.
4. It finds a missing quotation mark or a name that does not exist. It cannot find a false sentence, or true sentences in a false order.
5. The built file was made from the earlier text. It changes only when you build again.
6. Articles: the share of the 11,117 articles with a gene list in a spreadsheet file in which at least one gene name had become a date or a number.
7. To look at the output, and to compare it with your prediction, before you trust it.
:::

## Problems

::: answer exr:f6-01-dish-labels
```text file=examples/F6/c01dishes/session.txt region=run
$ go run .
Dish A: sugar, 30 °C

Dish C: no sugar, 30 °C
```
:::

::: solution exr:f6-01-dish-labels
When `Println` gets several texts with commas between them, it prints them in a row with one space between them. The commas outside the quotation marks do not appear on the screen, and the comma inside `"sugar,"` does. The empty pair of brackets prints an empty line. The instruction for dish B stands after two slashes, so it is a comment, and the machine passes over it. This is a common way to switch an instruction off for a while.
:::

::: answer exr:f6-01-count-the-signs
1. Sign 6. 2. Sign 14. 3. The first quotation mark of line 8.
:::

::: solution exr:f6-01-count-the-signs
The Tab is sign 1, then come `f`, `m`, `t` as signs 2 to 4, and the point as sign 5. `Println` has seven letters, which are signs 6 to 12. The bracket is sign 13 and the quotation mark is sign 14.
:::

::: answer exr:f6-01-curly-marks
The word processor turned the straight marks `"` into curved ones. Go accepts only the straight sign as the mark of a text. Type both marks again in a text editor. As with SEPT1, a program changed what was typed and did not say so.
:::

::: solution exr:f6-01-curly-marks
The message gives the two places in line 6 and the numbers of the signs in the great list of all letters, U+201C and U+201D. You would count the second mark as sign 26, and the message says 28: the compiler counts bytes, and a curved mark takes three of them, while a plain letter takes one. In print the curved marks look better, so word processors put them in without a question. The words "in identifier" show how the compiler took the sign: not as the start of a text, but as a part of a name that may not be there. The repair is to write the program in a text editor.
:::

::: answer exr:f6-01-refuse-or-not
1. The output changes. 2. The compiler refuses it. 3. Neither. 4. Neither. 5. The compiler refuses it.
:::

::: solution exr:f6-01-refuse-or-not
The space of the first change is part of a text, so the top of the bud moves one place to the left. Without the closing brace the list of instructions has no end, which is against the rules. The machine passes over comments, and over empty lines between instructions. In a name, large and small letters are different signs, so `FMT` is not `fmt`, and it is undefined.
:::

::: answer exr:f6-01-better-instruction
One good answer for each: "Draw a leaf as long as your thumb. Its stalk touches the stem halfway up on the right side." "Put 10 seeds in the dish, none touching another." "Each morning, push a finger 2 cm into the soil. If the soil feels dry, pour one cup of water on it."
:::

::: solution exr:f6-01-better-instruction
Go through each line and ask: how many, how large, where, when, and how do I know? The first line lacks the size, the side and the height. The second lacks a number and a distance. The third has a test, "dry", that two people would do in two ways, so it needs a way to measure and a time to do it. If your answer settles these points in another way, it is as good.
:::

::: answer exr:f6-01-a-bacterium
One possible program and its output:

```go file=examples/F6/c01solrod/main.go region=program
// A rod-shaped bacterium: one tail, its DNA, no nucleus.
package main

import "fmt"

func main() {
    fmt.Println("     .--------------.")
    fmt.Println("~~~~(  o  o OOO o  o )")
    fmt.Println("     '--------------'")
}
```

```text file=examples/F6/c01solrod/session.txt region=run
$ go run .
     .--------------.
~~~~(  o  o OOO o  o )
     '--------------'
```
:::

::: solution exr:f6-01-a-bacterium
Three instructions are enough. The middle one carries the tail, the wall on both sides, the DNA as `OOO`, and a few small `o` signs for the ribosomes. There is no closed ring round the DNA, because a bacterium has no nucleus. Squared paper helps because each sign on the screen has the same width. The round ends fit when the brackets of the middle row stand one place outside the points of the rows above and below. If your wall leans, count the spaces at the start of each line.
:::

::: answer exr:f6-01-three-faults
1. In line 6 `println` has a small p, and in line 7 the closing bracket is missing. 2. The message names line 7, the bracket. 3. A second message, about line 6:

```text file=examples/F6/c01repair/session.txt region=second
$ go run .
# repair
./main.go:6:6: undefined: fmt.println (but have Println)
```
:::

::: solution exr:f6-01-three-faults
The compiler first checks whether the text is built as the language demands: brackets, quotation marks, commas. A missing bracket stops it there, at the end of line 7, sign 21. Only when the text is well built does it look up the names. Then it finds that `fmt.println` does not exist, and it adds a help: there is a `Println`. After the second repair the program prints Egg, Larva, Pupa and Adult, each on its own line. So a second message after a repair is good news, because you have come further.
:::

::: answer exr:f6-01-the-bud-leaves
One line is changed and one is added:

```text file=examples/F6/c01soltwo/session.txt region=run
$ go run .
     .--.
    (    )
     '--'
   .------.
  (        )
 (    ()    )
  (        )
   '------'
```
:::

::: solution exr:f6-01-the-bud-leaves
The third row, with the ring, becomes the bottom of the small cell, `fmt.Println("     '--'")`. A new instruction after it draws the top of the large cell, `fmt.Println("   .------.")`. The other rows stay as they are. The new cell in the drawing has no nucleus. Add one if you like: the row between its walls has room for two signs, and a real daughter cell has a nucleus before it leaves.
:::

::: answer exr:f6-01-numbers-of-the-study
1. 30.9 percent. 2. 7,681. 3. About 6.
:::

::: solution exr:f6-01-numbers-of-the-study
3,436 divided by 11,117 is 0.3091, which is 30.9 percent. The rest is 11,117 minus 3,436, which is 7,681. Of 20 articles, 0.309 times 20 gives 6.2, so about 6. Your own 20 are a small sample, and chance gives sometimes 4 and sometimes 9. Volume F4 showed how much such a count moves from sample to sample.
:::

::: answer exr:f6-01-nothing-changes
Either the file was not saved, or it was saved but not built again. The command `go run .` tells them apart: if it shows the new word, the file is saved and only `go build` was missing.
:::

::: solution exr:f6-01-nothing-changes
`./hellocell` starts a file that was made earlier. It never looks at `main.go`. The command `go run .` calls the compiler on the text as it is saved now. If it shows the old word too, the new text is not in the file in this folder: it was not saved, or it was saved in another place. `cat main.go` shows what is in the file. The program itself was never at fault, so writing it again could not help.
:::

::: answer exr:f6-01-which-gene-was-it
1. `1-Sep` came from SEPT1 and `2-Sep` from SEPT2. `1-Mar` may have been MARCH1 or MARC1, and nothing in the box tells you which. 2. The list as it was before the spreadsheet opened it. 3. The dates stand together at one end.
:::

::: solution exr:f6-01-which-gene-was-it
Two names that lead to one date cannot be told apart from the date. The first description of the problem said it plainly: the change cannot be undone [@zeeberg2004]. Even for September you use knowledge from outside, namely that no other gene symbol of the list gives this date. So the repair begins before the damage, with a copy of the raw list that nobody edits. In a sorted column dates and numbers stand apart from words, and a look at both ends takes a few seconds.
:::

::: answer exr:f6-01-no-message-no-fault
A run without a message shows that the program keeps the rules of the language. The program with the four sentences ran without a message too, and it said that a cell divides before it copies its DNA. The colleague should run the program on a few samples with a known answer and compare.
:::

::: solution exr:f6-01-no-message-no-fault
A good reply names what the compiler checks, what it cannot check, and a way to check the rest. Known answers can come from a sample that someone has worked out by hand, from a control, or from a published value. Chapter 6, Tests, makes a habit of this: the known answers go into the program folder, and one command compares them all.
:::

::: answer exr:f6-01-a-ladder-of-dna
In a Go text the sign `\` announces a special sign and does not stand for itself. To print one, type two: `\\`. For example:

```go file=examples/F6/c01solladder/main.go region=program
// A twisted DNA: the letters are pairs, the slashes two strands.
package main

import "fmt"

func main() {
    fmt.Println("A--T")
    fmt.Println(" \\/")
    fmt.Println(" /\\")
    fmt.Println("G--C")
    fmt.Println(" \\/")
    fmt.Println(" /\\")
    fmt.Println("T--A")
}
```

```text file=examples/F6/c01solladder/session.txt region=run
$ go run .
A--T
 \/
 /\
G--C
 \/
 /\
T--A
```
:::

::: hint exr:f6-01-a-ladder-of-dna
Go says that a text between quotation marks "escapes" from its plain meaning at the sign `\`: the sign after it decides what is printed. Look for the list of such pairs in the Go specification under "Rune literals". One of the pairs prints the sign itself. For the last question, recall which letter stands across from A and which from G.
:::

::: answer exr:f6-01-test-your-spreadsheet
There is no single answer, because programs, versions and languages differ. Often `SEPT1`, `MARCH1`, `DEC1` and `1-2` become dates, `2310009E13` becomes a large number, `007` becomes 7, and nothing warns you. Write down what yours did, with its version and the date.
:::

::: hint exr:f6-01-test-your-spreadsheet
After you type a name, move to another box and back, and look both at what the box shows and at what the line for typing shows. The setting of the second step is often in a menu on the format of cells, under "text". A good rule for a group names three things: how the column is set before the paste, how the list is sorted and looked at after it, and where the untouched original is kept.
:::

::: answer exr:f6-01-recipe-for-a-search
One recipe: 1. Take the next name. 2. Does it begin with one or two digits and then the sign `-`? If not, go to line 5. 3. Are the next three letters one of Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec, and does the name end there? If not, go to line 5. 4. Write the name on the list of dates. 5. If names are left, go to line 1. On the example it catches `2-Sep` and `10-Mar`, and it lets the other four pass.
:::

::: hint exr:f6-01-recipe-for-a-search
Do not write "looks like a date". Say which signs stand first, which come next, and where the name must end. Then test the recipe on the hard cases: `H2-K1` and `MT-CO1` contain the sign `-` and are right. Ask also what the recipe would miss, such as dates written in another order or in another language, and five-digit numbers that stand for a day.
:::

::: answer exr:f6-01-mutation-and-typo
A comment or an empty line alters the text and not the output. Another word between the quotation marks alters the output. A missing quotation mark leaves no program. A gene with an early stop still makes a short protein, or the cell takes the copy apart, and the cell lives on or not with the result. The compiler makes nothing at all and says so before the run.
:::

::: hint exr:f6-01-mutation-and-typo
For the first change, look for signs that the machine passes over. For the last question, ask who notices the change, and when: before anything is built, or while the cell lives with it.
:::
