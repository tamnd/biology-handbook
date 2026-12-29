---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Do your trials with git in a new folder that you can delete.

::: exercise exr:f6-16-four-finals {level=1 kind=context}
A folder holds `leaf.go`, `leaf_final.go`, `leaf_final2.go`, `leaf_NEW.go` and a picture `leaves.png`.

1. Which of the four programs is the newest? Which one drew the picture?
2. Name three things that a list of commits would tell you here and the names of the files do not.
:::

::: exercise exr:f6-16-share-of-notebooks {level=1 kind=computation}
Use the numbers of @fig:f6-16-notebooks.

1. Of the notebooks for which everything could be installed, how many in 100 ran without an error?
2. Of all notebooks in Python, how many in 100 gave the same result?
3. Of those that ran without an error, how many in 100 gave the same result? What does this third share tell a person whose program runs?
:::

::: exercise exr:f6-16-what-breaks-the-seal {level=1 kind=context}
You wrote down the SHA-256 of `records.csv`. Which of these change it? Explain each in a few words.

1. You copy the file to another computer.
2. You give the file the name `sparrows.csv`.
3. You add one empty line at the end.
4. A spreadsheet writes the dates as 17/03/2023 when it saves.
5. You put the rows in another order.
:::

::: exercise exr:f6-16-better-messages {level=1 kind=context}
Three commits have the messages "changes", "fix" and "works now". Behind them stand these changes: the program reads the date from a column with a new name; March was counted twice; the picture got a unit on its axis. Write a message for each that a stranger understands.
:::

::: exercise exr:f6-16-one-sign-changed {level=1 kind=computation}
In the lines with a plus of the first `git diff` in @sec:a-mistake-and-its-repair somebody types `!=` in place of `==`.

1. Predict the last line of the output of the program.
2. Which question about the table does this program answer?
:::

::: exercise exr:f6-16-who-may-do-what {level=2 kind=context}
Say yes, no or yes with a condition, and name the condition.

1. Print a table under CC0 in a book that is sold.
2. Put a photograph under CC BY into a talk at school, without a name on the slide.
3. Sell T-shirts with a drawing under CC BY-NC.
4. Copy a function from a page that says nothing about a licence into your published program.
5. Change a program under the MIT licence and give it to a friend.
:::

::: exercise exr:f6-16-mean-from-the-wrong-mean {level=2 kind=computation}
The faulty function of @sec:a-machine-that-writes-code gave 7.35 birds per record for 1,263 rows, of which 180 have an empty cell.

1. How many birds did it add up? Two or three digits are enough.
2. Get the right mean from this number, without the program.
3. In another table 1 row in 100 is empty. By what share is the wrong mean too small there?
:::

::: exercise exr:f6-16-months-as-text {level=2 kind=computation}
Another person wrote this function. The comment promises the order of the year.

```go file=examples/F6/c16solmonths/main.go region=order
// busyMonths lists the months of a map in the order of the year.
func busyMonths(counts map[string]int) []string {
    names := []string{}
    for month := range counts {
        names = append(names, month)
    }
    slices.Sort(names)
    return names
}
```

1. What does it give for a map with the names `"1"`, `"2"`, `"9"`, `"10"` and `"12"`?
2. What does it give when the names are `"01"`, `"02"`, `"09"`, `"10"` and `"12"`?
3. Write a test that would have caught the fault.
:::

::: exercise exr:f6-16-works-on-mine {level=2 kind=context}
A colleague says: "The tests pass on my computer, so the program works." Judge the claim. Name three things that can differ on another computer, and the part of the trail that shows each.
:::

::: exercise exr:f6-16-take-back-the-repair {level=2 kind=context}
Minh, another invented person, works in the copy of the project and runs `git revert` on the commit `b9d014f`, which is itself a revert.

1. Predict the last line of `go run . records.csv`.
2. What does `go test .` say, and why is that a comfort?
:::

::: exercise exr:f6-16-two-notes {level=2 kind=data}
Two people ran the same commit. One got 1,263 records and the other 1,261. Here are their notes, an example with made-up numbers, with the seals cut short:

```text
go1.27.5 linux/amd64       go1.28.1 darwin/arm64
records.csv                records.csv
d06f2827...                91be40c3...
```

1. How many things differ? Which one can explain the two records, and which is unlikely to?
2. Plan two runs that decide the question.
:::

::: exercise exr:f6-16-day-of-the-week {level=2 kind=data}
Do people report more tree sparrows at the weekend? Write a function that gives the day of the week for a date such as `2023-09-02`, which was a Saturday, and count the 1,263 records by day. The package `time` of the standard library helps: `time.Parse("2006-01-02", date)` reads a date, and the result has a method `Weekday()`. Write down your guess first. What do you say about the weekend after the run?
:::

::: exercise exr:f6-16-the-stranger-test {level=3 kind=context}
Take a program that you wrote in an earlier chapter, with its data. Add a README of at most ten lines, a licence, and a note of the run. Give the folder to a person who was not there, sit beside them and say nothing for ten minutes. Write down each question that they ask. Then repair the folder until a second person has no question.
:::

::: exercise exr:f6-16-your-milestone {level=3 kind=data}
Do the milestone with a question of your own. Choose a public table with an open licence, not larger than a few thousand rows, about living things and without names or addresses of people. Follow the nine steps of the table in @sec:your-own-project-from-end-to-end.

You are done when a clone in a new folder runs its tests, prints your answer, draws the same picture, and `git status --short` prints nothing.
:::

::: exercise exr:f6-16-a-fault-on-purpose {level=3 kind=context}
Play this with a friend. Each of you makes a clone of the sparrow project, plants one fault that runs without an error, and makes at least four more commits with harmless changes and honest messages, except one. Then exchange the folders. Find the commit with the fault without reading the whole program, write a test that fails, and take the commit back. How many versions did you have to look at?
:::
