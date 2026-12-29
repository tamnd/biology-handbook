---
title: Fix the versions
---

A bottle of agar in a laboratory has a number that says from which production it came. When the colonies on this week's plates look odd, the first question is whether a new bottle was opened. Without the number in the notebook nobody can answer.

A program has bottles too. It was turned into a machine program by one version of Go, it may use packages that other people wrote, and it read one table. If any of the three changes, the result may change, and your own text did not change at all.

## Which Go, and which packages

A package that your program needs and that you did not write is a **dependency of a program**. In Go the file `go.mod` lists them. Ours is short:

```text file=examples/F6/c16sparrows/session.txt region=gomod
$ cat go.mod
module sparrows

go 1.27.5
```

The first line is the name of the project, and the line `go` gives the oldest Go that may compile it. The makers of Go intend that a program written for Go 1 goes on working, unchanged, with later versions of Go 1 [@gocompat2026]. We used only the standard library, which comes with Go, and so nothing else is on the list.

If you use a package of somebody else, a line that begins with `require` appears, with the name of the package and its exact version. A second file, `go.sum`, holds a hash of each of them. When another computer fetches the package later and gets a text that differs in one letter, the hashes differ, and Go stops with an error [@gomodules2026]. Commit both files. They are part of the program.

## A seal on the data

The table can change as well. Somebody opens it in a spreadsheet, looks, and saves it. Or you download it again in a year, and GBIF has 40 records more. The name of the file is still `records.csv`.

A hash works as a seal. SHA-256 is a hash function that turns a file of any size into 256 bits, written as 64 signs [@gosha2562026]. Here is the seal of our table, and then the seal of a copy in which the date 17 March became 18 March. The sign `<` hands the file to the program:

```text file=examples/F6/c16sparrows/session.txt region=seal
$ sha256sum < records.csv
d06f2827a672cf6afa9290f4d3b5e7a2ca4adeb280d6662ec200860d77c78baa  -
$ sed 's/2023-03-17/2023-03-18/' records.csv | sha256sum
f58cb6be0a33c898a7d9bdd2011b8d4d2e23a47feb67733951e3848f8c75c4a9  -
```

The two seals have nothing in common, although almost all of the 127,956 bytes are the same. So you compare two short lines, and not two tables. The seal does not say that the data are right. It says that they are the same.

## A note about each run

You will not write such numbers down by hand every time. So a short function in the file `trail.go` does it. It asks for three things and writes them into the file `run.txt`:

| Call | What it gives |
| --- | --- |
| `runtime.Version()` | the version of Go that made the program |
| `runtime.GOOS`, `runtime.GOARCH` | the kind of system and of processor |
| `sha256.Sum256(data)` | the seal of the table, and `%x` prints it in 64 signs |

```text file=examples/F6/c16sparrows/session.txt region=note
$ cat run.txt
go1.27.5 linux/amd64
records.csv
d06f2827a672cf6afa9290f4d3b5e7a2ca4adeb280d6662ec200860d77c78baa
```

Add what your program needs besides: the [[random-seed|random seed]] of Chapter 11, or the limits of a filter. We left out the time of the run on purpose. The commit has a date, and without a clock in the note two runs with the same Go and the same table give the same note, letter for letter. That makes them comparable.

## A computer that checks each commit

A test that nobody runs finds nothing. Many sites that keep projects can run the tests for you on a computer of their own, after each change that you send. This is **continuous integration**. You ask for it with a text file in the project. For one such site the file lies in the folder `.github/workflows` [@ghworkflows2026]:

```text file=examples/F6/c16sparrows/test.yml.txt region=workflow
name: test
on: [push]
jobs:
  test:
    runs-on: ubuntu-24.04
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-go@v7
        with:
          go-version-file: go.mod
      - run: go vet ./...
      - run: go test ./...
```

Read it from the top. When somebody sends commits (`push`), take a fresh computer with the system `ubuntu-24.04`, fetch the project, install the Go that `go.mod` names, and run two commands. You know both from Chapter 6. (We ran the two commands on our own computer. The file does its work only when the project lies on such a site.)

The fresh computer is the point. It has none of your packages and none of your other files. It is a stranger that comes after each commit.

::: check chk:f6-16-same-seal
A friend runs your program and gets 1,270 records in place of 1,263. The friend's `run.txt` and yours have the same first line and different seals. Where do you look first, and which part of the project do you not need to search?
:::
