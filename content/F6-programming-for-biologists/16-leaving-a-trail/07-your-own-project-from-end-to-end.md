---
title: Your own project from end to end
---

In the first chapter a program said hello to a cell. The milestone of the volume is a program with tests that reads a public data set, answers one question of biology and draws the figure. It gives the same result on the computer of a stranger. The sparrows show how it looks when it is done.

## The page at the door

A stranger opens the folder and sees a file with the name `README.txt`. It should answer everything that they need in the first minute:

```text file=examples/F6/c16sparrows/session.txt region=readme
$ cat README.txt
Question: in which months of 2023 did people in Viet Nam
report tree sparrows (Passer montanus)?

Run:     go run . records.csv
Expect:  1263 records, the picture months.svg, the note run.txt
Data:    records.csv, asked from GBIF on 29 December 2026
Credit:  see CREDIT.txt (the data are CC BY 4.0)
Code:    see LICENSE.txt
```

The line that begins with `Expect` is the one that most people leave out. Without it a stranger can run the program and still not know whether it worked.

## Be the stranger

You can test this without another person. Make a copy with `git clone`, which gives a new folder with everything that is in the commits and nothing else. Then do what the page says:

```text file=examples/F6/c16sparrows/session.txt region=stranger
$ git clone sparrows stranger
Cloning into 'stranger'...
done.
$ cd stranger
$ go test .
ok      sparrows    0.394s
$ go run . records.csv | tail -1
1263 records
$ git status --short
```

The last command is the strict judge. The run wrote the picture and the note again, and `git status` finds no difference from the stored ones, not in one letter. So the copy gave the same picture, the same note, the same Go and the same table.

If you forgot to commit a file, this is where you find out, while you still have it. The better test is a true stranger with another computer. There the first line of `run.txt` will differ, and this is right, because the computer differs. The picture must not.

## What the picture says

@fig:f6-16-sparrow-months answers the question that we asked, and it tempts you to answer another one.

::: figure fig:f6-16-sparrow-months {fig=f6-16-sparrow-months width=1 alt="Twelve bars for the records of tree sparrows in Viet Nam in 2023. March has the most, with 217 records, and September the fewest, with 16. A tree sparrow stands on the bar of August."}
Records of tree sparrows in Viet Nam in each month of 2023, 1,263 in all. The program of the chapter makes such a picture in the file `months.svg`; this one was drawn again for the page from the same table [@gbifsparrow2026].
:::

There were 217 records in March and 16 in September. Do the sparrows leave in summer? A record needs a bird and also a person with a phone. Tree sparrows live beside houses all year. What changes from month to month may well be the number of people who look, on holidays, on trips and on days when many bird watchers count together.

You could test this guess: divide by the number of records of all birds in the same month.

## The thread of the volume

Each chapter gave one piece. Here they stand in the order of use.

| Step | What you do | Chapters |
| --- | --- | --- |
| 1. Ask | write one question that a table can answer, and what you expect | 1, and Volume F4 |
| 2. Get | find the data, read the licence, seal the raw file | 7, 16 |
| 3. Begin the trail | `git init`, the first commit with the raw data and the README | 16 |
| 4. Try by hand | ten rows on paper: this is your first test | 3, 5, 6 |
| 5. Read | a function that reads the table and notes each row that it leaves out | 4, 7 |
| 6. Answer | a function for the answer, with its test; a commit | 2 to 6; 8 and 9 for sequences |
| 7. Doubt | a permutation, a bootstrap or a simulation, if you need one | 11, 12 |
| 8. Draw | all points if you can, units on the axes | 10 |
| 9. Leave | `run.txt`, licence, credit, clone and run | 16 |

Start small. "Are the leaves on the shady side longer?" is a good question, and 60 rows are enough. For a larger study you also write a [[data-management-plan>|plan for the data]] before the first measurement, and Volume F16 shows how.

::: check chk:f6-16-silent-status
In the copy of the stranger, the last command prints ` M months.svg`. The letter `M` means "modified". What happened, and is this a fault?
:::
