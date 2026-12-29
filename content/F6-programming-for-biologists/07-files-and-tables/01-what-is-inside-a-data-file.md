---
title: What is inside a data file
---

A field notebook from the penguin island is a thing that you can turn over in your hands. The data file made from it is not, so it helps to know what it is. It is a row of letters, one after another, and nothing else. Even the end of a line is a sign in that row, a sign that you do not see.

The table of the penguins is such a file. Its name is `penguins-raw.csv`, and it holds 53,098 letters. You can look at it with any program that shows plain text. Here is the start of three of its lines, copied by hand with a cut at the right:

```text
studyName,Sample Number,Species,Region,Island,Stage, ...
PAL0708,1,Adelie Penguin (Pygoscelis adeliae),Anvers, ...
PAL0708,2,Adelie Penguin (Pygoscelis adeliae),Anvers, ...
```

The first line gives the names of the columns and is called the header. Each line after it is one bird. Commas separate the cells, and this gives the format its name: CSV means "comma-separated values". The letters PAL0708 stand for the summer of 2007 to 2008 at Palmer Station.

## Reading with a small window

How would you count the lines if you could see only one of them at a time? You would cut a window in a sheet of card, lay it on the first line, make a stroke on paper, move the window down, and go on until nothing comes any more. A program can do the same. @fig:f6-07-tape shows the row of letters and the window.

::: figure fig:f6-07-tape {fig=f6-07-tape width=1 alt="At the top the file is one long strip of letters, with a dark box at each line end. Below it the same letters stand in three lines, plant and day, A and 3, A and 6. A frame lies on the second line, and a box with the name lines holds the number 2."}
A file is one row of letters, and the dark boxes are the signs that end a line. The scanner lays its window on one line after another. The box `lines` holds the count so far.
:::

This function opens a file, moves the window through it, prints the start of the first lines and counts them all:

```go file=examples/F6/c07peek/main.go region=peek
func peek(name string, show int) (int, error) {
    file, err := os.Open(name)
    if err != nil {
        return 0, err
    }
    defer file.Close() // happens when peek ends, in each case

    lines := 0
    scanner := bufio.NewScanner(file)
    for scanner.Scan() {
        lines++
        if lines <= show {
            fmt.Printf("%d: %.54s\n", lines, scanner.Text())
        }
    }
    return lines, scanner.Err()
}
```

Read it in the order in which the machine does it.

| Line | What the machine does |
| --- | --- |
| `os.Open(name)` | asks the computer for the file and gives back a file and an error, like the functions of Chapter 4 |
| `defer file.Close()` | puts a note aside: close the file when `peek` ends, whichever way it ends |
| `bufio.NewScanner(file)` | makes the window, which lies above the first line |
| `scanner.Scan()` | moves the window to the next line and gives `true`, or gives `false` when no line is left |
| `scanner.Text()` | gives the text in the window, without the sign that ends the line |
| `scanner.Err()` | says whether the reading stopped at the end or because something went wrong [@gobufio2026] |

The word `defer` is new. Think of the door of a cold room. You tie a string to the door when you walk in, so that it closes behind you, also when you must leave in a hurry. The `%.54s` in the instruction `Printf` prints at most 54 letters of a text.

The name of the file does not stand in the function. The reader of the program gives it, in the terminal, and `main` picks it up:

```go file=examples/F6/c07peek/main.go region=main
func main() {
    log.SetFlags(0) // messages without the time of day
    if len(os.Args) != 2 {
        log.Fatal("use: go run . FILE")
    }
    lines, err := peek(os.Args[1], 3)
    if err != nil {
        log.Fatal(err)
    }
    fmt.Println(lines, "lines")
}
```

```text file=examples/F6/c07peek/session.txt region=run
$ go run . penguins-raw.csv
1: studyName,Sample Number,Species,Region,Island,Stage,In
2: PAL0708,1,Adelie Penguin (Pygoscelis adeliae),Anvers,T
3: PAL0708,2,Adelie Penguin (Pygoscelis adeliae),Anvers,T
345 lines
```

`os.Args` is a slice with the words of the command. Its place 0 holds the name of the program itself, so the first word after `go run .` is `os.Args[1]` [@goos2026]. One program can now look at any table, and nobody has to change its text.

The answer is 345 lines. One of them is the header, so the table has 344 birds, the number that the authors give. A count of the rows is the first thing to check with any table. A copy that broke off halfway looks as good as a whole one.

::: check chk:f6-07-lines-and-rows
You change the `3` in `peek(os.Args[1], 3)` to `1`. Which lines of the output change?
:::

## A letter when the file is not there

Now a small mistake. The name of the file loses one letter:

```text file=examples/F6/c07peek/session.txt region=no-file
$ go run . penguin-raw.csv
open penguin-raw.csv: no such file or directory
exit status 1
```

This is a letter from the computer, passed on by `log.Fatal`. That tool prints its message and ends the program, and the program tells the terminal that it failed: this is the line `exit status 1`. The message has three parts: what was tried (`open`), with which file, and what came back. Compare the name with the real one, letter by letter. If the name is right, you stand in the wrong folder.

By habit `log.Fatal` puts the date and the time in front of its message. The first line of `main`, `log.SetFlags(0)`, switches this off [@golog2026].

When you give no name at all, the program prints `use: go run . FILE`. Such a line is kind to the next person, and in three months that person is you.

