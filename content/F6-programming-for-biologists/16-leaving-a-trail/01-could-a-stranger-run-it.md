---
title: Could a stranger run it?
---

A tree sparrow (*Passer montanus*) sits on the wire above a noodle shop in Hanoi. It has a brown cap, a white cheek and a black spot on the cheek. A person with a cup of tea looks up, takes a phone, and writes: one sparrow, today. Many people do this, and their notes meet in large public collections. The network GBIF had 1,344 such records for Viet Nam in 2023, on the day when we asked it [@gbifsparrow2026].

We keep 1,263 of them in the file `records.csv`. (@sec:a-licence-for-code-and-data tells what happened to the other 81.) Each row is a record: somebody saw tree sparrows on a day, and in most rows also wrote how many. Our question is small. In which months did people report them?

By hand you would write twelve names on paper and make a stroke for each row. The program does this with a record and a map, the tools of Chapter 5:

```go file=examples/F6/c16sparrows/main.go region=record
// A record says that somebody saw tree sparrows on a day.
type record struct {
    date  string // year, month, day: 2023-03-17
    count string // number of birds, or an empty text
}
```

```go file=examples/F6/c16sparrows/main.go region=count
// countByMonth counts the records of each month, "01" to "12".
func countByMonth(records []record) map[string]int {
    counts := map[string]int{}
    for _, r := range records {
        counts[r.date[5:7]]++
    }
    return counts
}
```

`r.date[5:7]` cuts the month out of the date: from `2023-03-17` it takes `03`. The rest of the program reads the table as in Chapter 7, prints the twelve numbers and adds them up. All of it is in `examples/F6/c16sparrows` of this handbook.

```text file=examples/F6/c16sparrows/session.txt region=first
$ go run . records.csv
Jan 161  Feb 139  Mar 217  Apr 121  May  71  Jun 134
Jul  88  Aug  44  Sep  16  Oct  45  Nov  77  Dec 150
1263 records
```

March has the most records and September the fewest. The sum is 1,263, so no row was lost. Keep one thing in mind for the end of the chapter: these are months of people with phones, not months of sparrows.

## The folder in five years

Now look at the folder in which such a program often lives:

```text
count.go   count_final.go   count_final2.go   records.csv
records(1).csv   months.png   months_new.png
```

This list of names is made up, and yet you have seen it. Which program drew `months_new.png`? From which of the two tables? What is different in `count_final2.go`, and why?

So the stranger of this chapter is not only a reader in another country. It is also you in five years, with a new computer and without any memory of last Tuesday.

## What happened to the notebooks

How often does it go wrong? Sheeba Samuel and Daniel Mietchen asked this question for thousands of programs at once [@samuel2024]. They looked at notebooks: files that hold a program, its output and its explanation together. (Chapter 14 reads one.) The notebooks belonged to papers of biology and medicine, and a computer tried to run them again. @fig:f6-16-notebooks shows how many were left after each step.

::: figure fig:f6-16-notebooks {fig=f6-16-notebooks width=0.95 alt="Five bars that become shorter from top to bottom: 22,578 notebooks were written in Python, 15,817 list what they need, for 10,388 all of it can be had, 1,203 run without an error, and 879 give the same result."}
From 22,578 published notebooks to 879 that gave the same result again. Each bar is a part of the bar above it. Drawn from the numbers in [@samuel2024].
:::

Take the third bar. For 10,388 notebooks the computer could install every package that they asked for. Of these, 1,203 ran to the end without an error, and 879 gave the result that stood in the file. That is $879 / 10{,}388$, or 8.5 in 100.

The authors were not careless people, and most of these notebooks once ran on their own computers. The most frequent error was that a package was missing. A study of more than 9,000 files in the language R found the same kind of trouble: 74 in 100 stopped with an error on a clean computer [@trisovic2022].

A result that did not come back is not proved wrong, and a result that came back is not proved right. Volume F4 made this point about [[reproducibility]]. But when a program does not run, nobody can begin to check.

## What to leave

A recipe that has to work in another kitchen says more than "bake it as usual". The stranger of a program has five questions. Which version made this picture? What went wrong on the way? Which Go, which packages and which table do I need? May I use this? How do I start? The next sections answer them in this order. None of the answers is hard today. A year later, all of them are.

::: check chk:f6-16-stranger
Think of the last file that you gave to another person: a report, a table, a recipe. Which of the five questions could they answer without asking you?
:::
