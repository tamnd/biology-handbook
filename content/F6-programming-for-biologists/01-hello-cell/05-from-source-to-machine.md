---
title: From source to machine
---

A yeast cell keeps its genes as a long text in four letters, the [[dna>|DNA]]. The text does no work by itself. The cell first copies a gene and builds a protein from the copy, and the protein does the work: it burns sugar, or it joins a ring at the neck of a bud. A text on one side, a thing that works on the other, and a step between them.

Your program has the same three parts. The file `main.go` is a text for people. The heart of a computer cannot use it, because it obeys a language of numbers only, with small steps such as "fetch this" and "add that". Something must stand between the two.

::: definition def:f6-01-source-and-compiler (Source code and compiler) {lean="none: a term of programming, not a statement of mathematics"}
**Source code** is the text of a program in the form in which people write and read it. A **compiler** is a program that reads source code, checks it against the rules of the language, and translates it into instructions that a machine can carry out. If it finds a mistake against the rules, it gives a message and makes no program.
:::

You have used the compiler since the first run. The command `go run .` calls it, keeps the result in a hidden place, starts it, and throws it away. The error messages came from it, too: that is why one missing sign stopped the whole program and not only one line. The compiler reads all of the text before the machine carries out any of it.

With `go build` you keep the result and can look at it:

```text file=examples/F6/c01hellocell/session.txt region=build
$ go build
$ ls
go.mod
hellocell
main.go
$ ./hellocell
Hello, cell
```

The command `ls` lists the files of the folder. There are three now. Next to `go.mod` and your text `main.go` stands a new file, `hellocell`, which a machine can run directly. The last command starts it. On Windows the file is `hellocell.exe`, and you list the folder with `dir`.

How large are the two files? The next command counts bytes. One byte holds one plain letter or sign.

```text file=examples/F6/c01hellocell/session.txt region=sizes
$ wc -c main.go hellocell
     72 main.go
2342281 hellocell
2342353 total
```

Your text has 72 bytes. The file for the machine has more than 2.3 million. It holds your one instruction, the tools of `fmt`, and the parts that each Go program carries with it to start, to run and to stop [@gofaq2026]. On your computer the second number will be another one. @fig:f6-01-source-to-machine draws the way from one file to the other.

::: figure fig:f6-01-source-to-machine {fig=f6-01-source-to-machine width=1 alt="A path in steps from left to right. A sheet with the name main.go, marked for people, leads to a box with the word compiler. From the compiler one arrow leads right to a dark block with the name hellocell, marked for the machine, and from there an arrow with the word run leads to a screen that says Hello, cell. A second arrow leads down from the compiler to an envelope, marked a message and no program."}
The way of a program. The compiler has two ways out: a file that a machine can run, or a letter to you.
:::

::: check chk:f6-01-before-running
You have a program with twenty instructions, and instruction 19 has a missing quotation mark. How many of the twenty does the machine carry out, and why?
:::

## The old file does not know about the new text

Here is a trap that has cost many people an afternoon. Change `cell` to `yeast` in `main.go` and save it. Then start the file that you built before:

```text file=examples/F6/c01hellocell/session.txt region=old-file
$ ./hellocell
Hello, cell
$ go build
$ ./hellocell
Hello, yeast
```

The first answer is the old one. The file `hellocell` was made from the earlier text, and it does not change when the text does. Only a new `go build` makes a new one. If you change a program and nothing changes on the screen, ask this first: did I save the file, and did I build it again? With `go run .` the second question does not come up, because it calls the compiler each time. This is why the book uses it.

## How far does the comparison with the cell go?

@fig:f6-01-two-texts puts the two roads next to each other. The likeness helps, so let us also say where it ends.

::: figure fig:f6-01-two-texts {fig=f6-01-two-texts width=1 alt="Two rows with three pictures each. The upper row is the yeast cell: a double helix of DNA, a ribosome with a growing chain, and a budding cell with a ring of septins at the neck. The lower row is the program: a sheet of source code, a box with the word compiler, and a screen that says Hello, cell. The columns have the headings a text, a translator, and the work."}
A text, a translator, and the work. The rows are alike in this order of parts. They differ in who wrote the text and in what happens to a mistake. The pictures are not to scale.
:::

- A program has an author who wanted something. The DNA of yeast has no author and no aim. It is as it is because cells with this text left offspring.
- The compiler reads the whole text first and refuses it for one wrong sign. A cell has no such check of the whole. It builds from a changed gene, too, and many changes make no difference that you could see.
- The compiler works once, and then the program runs without it. A cell goes on translating as long as it lives.

So one changed letter is an experiment in both, but the answers come in different ways. The compiler answers at once. The cell answers by how it lives.

::: check chk:f6-01-which-file
A colleague would like to change what your program prints. Which file do you send, `main.go` or `hellocell`? Give the reason.
:::
