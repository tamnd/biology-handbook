---
title: Solutions
---

## Are you ready?

::: answer chk:f6-16-ready
1. It compares the value that the program gives with an answer that you know from another way, such as a case worked by hand.
2. The number 0 and an error that is not `nil`. The error counts, and the 0 is worth nothing.
3. The zero value of the kind that the map holds, here 0. No error comes.
4. Another team, with your data and a full account of your method, can repeat the analysis and get the same result.
:::

## Check yourself

::: answer chk:f6-16-stranger
Often only one or two. Many files say what the result is, and few say which version it is, from which data it came, and whether you may pass it on.
:::

::: answer chk:f6-16-same-name
The commits hold the same files, to the last letter, and the same story before them. The folders can still differ: each of you may have changes that are not in a commit. `git status` shows them.
:::

::: answer chk:f6-16-same-seal
Look at the table: the seals say that the two files differ. The version of Go and the kind of computer are the same. If both of you stand on the same commit, you do not need to search the program.
:::

::: answer chk:f6-16-may-i
The drawing needs credit for the data, a link to CC BY and a word on what was changed. The sound may not be used in a calendar that is sold, unless its maker agrees. The other way is to take a sound with a freer licence.
:::

::: answer chk:f6-16-average-of-what
`total` is 0 and `counted` is 0. The last line divides 0 by 0 as `float64`, which gives `NaN`, "not a number". A good function would return an error, as in Chapter 4.
:::

::: answer chk:f6-16-silent-status
The new picture differs from the stored one. Perhaps the stranger's table or program is another one, or somebody changed the program and forgot to commit the new picture. In the second case the trail has a gap: run the program, look at both pictures, and commit.
:::

## Recall

::: answer chk:f6-16-recall
1. It checks the text against the rules of the language and turns it into a program for the machine.
2. The machine adds a number in g to a number in kg without a word. The name warns the person who reads.
3. 1,263 times.
4. Give back an error beside the value, and not a number that looks like an answer.
5. A map.
6. That the program is right for all inputs.
7. With the same seed the program gives the same numbers again.
8. With 50 tests one or more small p values are likely by chance. The report must say that there were 50.
:::

## Problems

::: answer exr:f6-16-four-finals
1. Nobody can say from the names. 2. For example the order in time, the reason for each change, and which program was there when the picture was stored.
:::

::: solution exr:f6-16-four-finals
"NEW" was true on the day when the file got its name. The dates of the files help a little, but a copy or a small correction gives an old file a new date. A commit holds the program and its picture together, with author, date and message, so the question of the picture has an answer.
:::

::: answer exr:f6-16-share-of-notebooks
1. 11.6. 2. 3.9. 3. 73.1.
:::

::: solution exr:f6-16-share-of-notebooks
1,203 / 10,388 = 0.116. 879 / 22,578 = 0.039. 879 / 1,203 = 0.731. So of the notebooks that ran to the end, about 27 in 100 gave a result that was not the same. "It runs" is a first step and not the last.
:::

::: answer exr:f6-16-what-breaks-the-seal
1 and 2 do not change it. 3, 4 and 5 do.
:::

::: solution exr:f6-16-what-breaks-the-seal
The hash is computed from the bytes inside the file. A copy has the same bytes, and the name is not among them. An empty line is one more byte. Other dates are other letters. The same rows in another order are the same data for a biologist and another row of bytes for the hash. So a broken seal asks a question, and it does not give the answer.
:::

::: answer exr:f6-16-better-messages
For example: "Read the date from the column eventDate", "Count March once", "Write the unit on the axis of the picture".
:::

::: solution exr:f6-16-better-messages
Each finishes the sentence "This commit will ...". If you know the reason, add it: "because the source gave the column a new name". Your words will differ.
:::

::: answer exr:f6-16-one-sign-changed
1. `180 records`. 2. In which months did people report tree sparrows without a number?
:::

::: solution exr:f6-16-one-sign-changed
With `!=` the loop leaves out each row that has something in the cell. The 1,263 - 1,083 = 180 rows with an empty cell stay. One sign turns the choice around, the program runs, and only the sum gives a hint.
:::

::: answer exr:f6-16-who-may-do-what
1. Yes. 2. No: the credit is missing. 3. No, not without the permission of the maker. 4. No, ask first. 5. Yes, if the text of the licence with the names stays with it.
:::

::: solution exr:f6-16-who-may-do-what
CC0 sets no condition, and a citation is still good practice. CC BY allows the talk as soon as the slide has the credit and the licence. T-shirts for sale are a commercial use. No licence means no permission to copy. The MIT licence allows changes and asks that its text is passed on.
:::

::: answer exr:f6-16-mean-from-the-wrong-mean
1. About 9,280 birds. 2. 8.57. 3. By 1 in 100.
:::

::: solution exr:f6-16-mean-from-the-wrong-mean
7.35 × 1,263 = 9,283, near 9,280 because 7.35 is a rounded number. The right mean shares them among 1,263 - 180 = 1,083 rows: 9,283 / 1,083 = 8.57. The empty rows add nothing to the sum, so the wrong mean is the right mean times the share of the counted rows. With 1 row in 100 empty it is 99 in 100 of the right one.
:::

::: answer exr:f6-16-months-as-text
```text file=examples/F6/c16solmonths/session.txt region=run
$ go run .
[1 10 12 2 9]
[01 02 09 10 12]
```
:::

::: solution exr:f6-16-months-as-text
The names are texts, and `slices.Sort` compares texts letter by letter. `"10"` begins with 1 and so stands before `"2"`. With two digits in each name the order of the texts is the order of the year. This is why our dates have the form `2023-03-17`. The test gives the function the names `"2"` and `"10"` and wants 2 first. It fails. A test with the months 1 to 9 would have passed, and October finds the fault.
:::

::: answer exr:f6-16-works-on-mine
The claim holds for one computer on one day. Another can have another Go (`go.mod`, `run.txt`), other packages (`go.mod`, `go.sum`) and another table (the seal).
:::

::: solution exr:f6-16-works-on-mine
A file that was never committed is a fourth, and a clone in a new folder finds it. Continuous integration finds most of them, because its computer is fresh each time. And passing tests show only that the tested cases are right.
:::

::: answer exr:f6-16-take-back-the-repair
1. The three lines are back, and with them the wrong sum:

```text file=examples/F6/c16sparrows/session.txt region=twice
$ go run . records.csv | tail -1
1083 records
```

2. The test of the empty cell fails.
:::

::: solution exr:f6-16-take-back-the-repair
The commit `b9d014f` took three lines away, so its revert puts them in again. The test was written before the repair and is still in the project. It says at once what is wrong, and it does not need Lan to remember.
:::

::: answer exr:f6-16-two-notes
1. Three: the version of Go, the kind of computer and the seal. The table is the first suspect. 2. Exchange the tables.
:::

::: solution exr:f6-16-two-notes
A different seal means a different table, and two rows more or less would do it. Another Go or another processor rarely changes a count of whole numbers. To decide, change one thing at a time, as in an experiment with a control. The first person runs the table of the second person: if 1,261 comes out, the table explains it all. The second person runs the table of the first, and 1,263 confirms it.
:::

::: answer exr:f6-16-day-of-the-week
Sunday has the most records and Saturday the fewest, so the data do not show more reports at the weekend.
:::

::: solution exr:f6-16-day-of-the-week
```go file=examples/F6/c16solweekday/main.go region=weekday
// weekday gives the day of the week of a date such as 2023-03-17.
func weekday(date string) (time.Weekday, error) {
    day, err := time.Parse("2006-01-02", date)
    return day.Weekday(), err
}
```

```text file=examples/F6/c16solweekday/session.txt region=run
$ go run . records.csv
Sunday     197
Monday     168
Tuesday    192
Wednesday  190
Thursday   179
Friday     179
Saturday   158
```

The seven numbers add up to 1,263, and a day has 1,263 / 7 = 180 on average. The two days of the weekend have (197 + 158) / 2 = 177.5, and the five others have 908 / 5 = 181.6. A statement about habits would need more care, because one person can write many records on one day.
:::

::: answer exr:f6-16-the-stranger-test
The work is done when a second person starts the program with nothing but the README.
:::

::: hint exr:f6-16-the-stranger-test
The first questions are usually about the place: in which folder do I type this, and what should I have installed? Write these answers at the top. Do not answer aloud, because each answer that you speak is missing from the page.
:::

::: answer exr:f6-16-your-milestone
A clone that passes its tests, prints the answer and leaves `git status --short` silent.
:::

::: hint exr:f6-16-your-milestone
Write the question and your guess in the README before you download the table. Make the first commit on the first day, with the raw table and its seal. If the status is not silent after a second run, look for a clock, a random number without a seed, or a loop over a map, whose order changes from run to run.
:::

::: answer exr:f6-16-a-fault-on-purpose
With halves you need about three looks for five or six commits.
:::

::: hint exr:f6-16-a-fault-on-purpose
Write down the right output before you begin. `git switch --detach` with the name of a commit puts its files into your folder, and `git switch main` brings you back. Start with the commit in the middle. When you have it, `git show` with its name prints the change.
:::
