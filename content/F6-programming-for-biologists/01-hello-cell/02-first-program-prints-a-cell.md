---
title: The first program prints a cell
---

A new microscope gets a test before the first experiment: you look at something that you know. A new language gets one too. The first program does one small thing, so that you can see that all parts of the machine work together. Ours greets a cell.

This book uses the language Go. It is free, it is small, and the same program runs on the usual kinds of computer. To follow along you need three things:

- **Go itself.** Open the page `go.dev/doc/install`, take the file for your computer, and follow the steps on that page [@goinstall2026]. The steps change over the years, so the page is a better guide than a book.
- **A text editor.** This is a program that saves the letters that you type and nothing else. A word processor does not work here, because it adds its own signs and may change your quotation marks.
- **A terminal.** This is a window where you type a command, press Enter, and read the answer. Each kind of computer has one: look for the name Terminal, or for Command Prompt.

In this book a line that starts with `$` is a command. You type what comes after the sign and not the sign itself. The lines below it are the answer. Ask for the version first:

```text file=examples/F6/c01hellocell/session.txt region=version
$ go version
go version go1.27.5 linux/amd64
```

Your numbers and the last words may differ. If a line of this kind appears, Go is ready. If the terminal says that it cannot find `go`, close the window, open a new one, and try again: a window that was open before you installed Go may not have heard of it.

Make a new folder with the name `hellocell`. Type these seven lines in your editor, and save them in that folder in a file with the name `main.go`:

```go file=examples/F6/c01hellocell/main.go region=program
package main

import "fmt"

func main() {
    fmt.Println("Hello, cell")
}
```

Type it by hand and do not copy it. Your fingers notice the small signs that your eyes skip. The line inside the braces starts with one press of Tab.

Now go to the folder in the terminal, with `cd` and the name of the folder. Two commands are left. The first is needed once for each new folder. It makes a small file, `go.mod`, that gives your program its name. The second runs the program.

```text file=examples/F6/c01hellocell/session.txt region=first-run
$ go mod init hellocell
go: creating new go.mod: module hellocell
go: to add module requirements and sums:
    go mod tidy
$ go run .
Hello, cell
```

The machine said two words, and you told it to. (The lines with "to add module requirements" are for programs that borrow tools from other people. You can leave them.) Let us read the program in the same way as the machine.

| Line | What it is for |
| --- | --- |
| `package main` | This text is a program to run, and not a part for other programs. |
| `import "fmt"` | We borrow a kit of tools with the name `fmt`, which comes with Go. It has tools that write to the screen. |
| `func main() {` | Here begins the list of instructions. The machine starts at the first line after this brace. |
| `fmt.Println("Hello, cell")` | From the kit `fmt`, take the tool `Println` and give it the text between the quotation marks. It writes the text and ends the line. |
| `}` | Here the list ends. |

For now, the lines around the instruction are a frame that you type each time. Chapter 4, Functions, comes back to `func`. The instruction in the middle is the part that you change.

## A cell on the screen

A list may hold as many instructions as you like. The next program has seven, and it draws the yeast cell of the last section, bud on top. The first line starts with two slashes. It is a comment: a note for people, which the machine passes over.

```go file=examples/F6/c01yeast/main.go region=program
// This program draws a yeast cell with a bud.
package main

import "fmt"

func main() {
    fmt.Println("     .--.")
    fmt.Println("    (    )")
    fmt.Println("   .-====-.")
    fmt.Println("  (        )")
    fmt.Println(" (    ()    )")
    fmt.Println("  (        )")
    fmt.Println("   '------'")
}
```

Make a new folder for it, `yeast`, with its own `main.go` and its own `go mod init yeast`. Then run it:

```text file=examples/F6/c01yeast/session.txt region=run
$ go run .
     .--.
    (    )
   .-====-.
  (        )
 (    ()    )
  (        )
   '------'
```

There is the bud, there is the ring at the neck, and the two small signs in the middle are the nucleus. The machine has no picture of a cell. It took the instructions from the top down, and each one put one row of signs on the screen, as @fig:f6-01-line-by-line shows.

::: figure fig:f6-01-line-by-line {fig=f6-01-line-by-line width=1 alt="Four small screens from left to right. After instruction 2 the screen shows the two rows of the bud. After instruction 3 the row with the ring of the neck is below them. After instruction 5 the upper half of the mother cell and its nucleus are there. After instruction 7 the whole yeast cell with its bud is on the screen."}
The drawing grows from the top down, one row for each instruction. The machine never goes back to a row that it has printed.
:::

The spaces count too. A space between the quotation marks is a sign like any other, and the machine prints it. Outside the quotation marks, spaces are there for you, to make the text easy to read.

::: check chk:f6-01-which-line
In the yeast program, which instruction draws the ring at the neck? What would the drawing look like if you deleted this line?
:::

::: check chk:f6-01-two-nuclei
Shortly before a yeast cell divides, it holds two nuclei for a short time. Which one line do you change so that the drawing shows two nuclei? Write the new line, and count its signs so that the wall of the cell stays in place.
:::
