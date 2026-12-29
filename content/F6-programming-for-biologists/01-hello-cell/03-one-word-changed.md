---
title: One word changed
---

To learn what a gene does, a geneticist often changes one thing in it and looks at what happens to the living cell. One change at a time is the rule, because two changes at once leave you guessing which of them did it. The same rule is the fastest way to learn a program.

Take `hellocell` again and change one word, `cell`, to `yeast`. Before you run it, say out loud what the screen will show. Then save the file and run:

```text file=examples/F6/c01hellocell/session.txt region=one-word
$ go run .
Hello, yeast
```

This was not a hard guess, but the habit is the point. Predict, run, compare. When the screen agrees with you, your picture of the machine holds. When it does not, you have found the place where you learn something. @fig:f6-01-change-loop shows the round that you will go through many times in this volume.

::: figure fig:f6-01-change-loop {fig=f6-01-change-loop width=0.85 alt="A round with four stops joined by arrows. At the top, change one thing, with a pencil. On the right, predict, with a sheet of paper that has a sketch of a yeast cell with a question mark. At the bottom, run, with a screen. On the left, compare, with the sketch and the screen side by side. An arrow leads from compare back to change one thing."}
Change one thing, predict, run, compare. The second stop is the one that people skip, and it is the one that teaches.
:::

## The machine copies, it does not read

What does the machine make of the words between the quotation marks? Nothing at all. It copies them, sign by sign. This is dull, and it is also what the table of the opening needed. Here are four gene names, each in its own instruction. Only the lines inside the braces are printed here:

```go file=examples/F6/c01genes/main.go region=program
fmt.Println("SEPT1")
fmt.Println("TP53")
fmt.Println("MARCH1")
fmt.Println("ACTB")
```

```text file=examples/F6/c01genes/session.txt region=run
$ go run .
SEPT1
TP53
MARCH1
ACTB
```

SEPT1 went in, and SEPT1 came out. A spreadsheet looks at what you type and chooses a kind for it: text, a number, a date. This is useful for a list of costs and harmful for a list of genes. In a Go program nobody makes this choice behind your back. The quotation marks say "this is text", and text it stays. When a program must turn text into a number, you will write that step yourself, in Chapter 2, Names and numbers, and in Chapter 7, Files and tables.

::: check chk:f6-01-quoted-date
What does the instruction `fmt.Println("1-Sep")` print? And what does `fmt.Println("2 + 2")` print?
:::

## The same lines in another order

Now a program with four sentences about how a cell divides:

```go file=examples/F6/c01cycle/main.go region=program
package main

import "fmt"

func main() {
    fmt.Println("The cell grows.")
    fmt.Println("It copies its DNA.")
    fmt.Println("The two copies move apart.")
    fmt.Println("One cell becomes two.")
}
```

```text file=examples/F6/c01cycle/session.txt region=run
$ go run .
The cell grows.
It copies its DNA.
The two copies move apart.
One cell becomes two.
```

Suppose that you move the last instruction up, so that it stands second. Predict first: how will the screen change, and will the machine complain? Then look:

```text file=examples/F6/c01falsecycle/session.txt region=run
$ go run .
The cell grows.
One cell becomes two.
It copies its DNA.
The two copies move apart.
```

There is no error message. The program runs to the end, and it says that a cell divides before it copies its DNA. A cell that did this would leave a daughter with half of its instructions. The machine printed the false story with the same calm as the true one.

This is the most important mistake in this volume, so let us name it early. A program can break the rules of the language, and then the machine stops and tells you. Or it can keep all the rules and say something false, and then nobody tells you. The machine checks the grammar. The biology is your part.

::: check chk:f6-01-order-of-lines
In the program with the four sentences, you swap the lines `fmt.Println("The cell grows.")` and `fmt.Println("It copies its DNA.")`. What does the screen show? Which sentence reads badly now, and does the machine notice?
:::

::: check chk:f6-01-who-notices
Three changes to `hellocell`: you write `Helo` for `Hello`; you write `Printn` for `Println`; you write `Hello, stone` for `Hello, cell`. Which of the three will the machine refuse?
:::
