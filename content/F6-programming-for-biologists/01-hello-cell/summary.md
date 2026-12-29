---
title: Summary
---

- A program is a text of instructions that a machine carries out one after another. The machine fills no gaps, so a good instruction leaves no choice (@sec:a-recipe-for-a-machine).
- A Go program stands in a file `main.go` in its own folder. `go mod init` gives it a name, once, and `go run .` runs it. The tool `fmt.Println` prints the text between the quotation marks and ends the line (@sec:first-program-prints-a-cell).
- Change one thing, predict, run, compare. The machine copies a text in quotation marks sign by sign, so a gene name stays as it is. It does not check whether a sentence is true (@sec:one-word-changed).
- An error message has an address, which is the file, the line and the sign in the line, and a reason. The address is the place where the machine could not go on. Start with the first message (@sec:an-error-message-is-a-letter).
- The compiler reads the source code, checks it, and either makes a file that a machine can run or gives a message. A file that you built does not change when the text does (@sec:from-source-to-machine).
- In 3,436 of 11,117 articles with gene lists in spreadsheet files, at least one gene name had changed without a message. A small silent mistake travels far (@sec:hello-cell-across-scales).

@fig:f6-01-summary puts the chapter on one picture.

::: figure fig:f6-01-summary {fig=f6-01-summary width=1 alt="One picture of the chapter. On the left a pencil and a sheet of source code, main.go. An arrow leads to the compiler in the middle. From the compiler one arrow leads up to a screen with a budding yeast cell drawn in signs, and one leads down to an envelope with a message. From the screen an arrow leads to a question at the far right, is it true, beside a drawn yeast cell. From the envelope an arrow leads back to the sheet."}
The chapter in one picture. Cover the words and tell the story: who writes, who checks, what comes out in each case, and which question is left for you.
:::

You can now write, run and repair a program that prints text. So the program of this volume has its first lines: a comment that says what it is for, and an output that greets its reader and keeps each gene name as it was typed.

## New terms

| New term | Section |
| --- | --- |
| source code | @sec:from-source-to-machine |
| compiler | @sec:from-source-to-machine |

## Recall

Close the book and answer on paper.

::: check chk:f6-01-recall
1. What does a machine do with an instruction that has two meanings?
2. Which two commands do you need to run a new `main.go` for the first time, and what is each for?
3. What do the numbers in `./main.go:9:3:` mean?
4. Name one mistake that the compiler finds and one that it cannot find.
5. Why does a program that you built with `go build` still print the old words after you change the text?
6. What did the 30.9 percent of the opening count?
7. Volume F4 asks you to look at the data before you compute. Which habit of this chapter is like it?
:::
