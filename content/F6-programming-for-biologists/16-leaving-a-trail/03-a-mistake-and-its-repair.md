---
title: A mistake and its repair
---

It is ten in the morning, and Lan, the invented person of our project, reads through the table. In 180 rows the cell for the number of birds is empty. Somebody saw tree sparrows on the wire and did not count them. "Rows with an empty cell are bad rows," Lan thinks, and puts three lines into the loop.

## Look before you commit

Before a commit, `git diff` shows what changed since the last one:

```text file=examples/F6/c16sparrows/session.txt region=diff
$ git diff
diff --git a/main.go b/main.go
index 20e4f21..4df9f21 100644
--- a/main.go
+++ b/main.go
@@ -21,6 +21,9 @@ type record struct {
 func countByMonth(records []record) map[string]int {
    counts := map[string]int{}
    for _, r := range records {
+       if r.count == "" {
+           continue // nobody wrote a number of birds
+       }
        counts[r.date[5:7]]++
    }
    return counts
```

The first lines name the file and the two versions. The line between the `@@` signs gives the place in the file: line 21, near the type `record`. Then come the lines of the program. A plus in front marks a line that is new, and a minus would mark a line that is gone. The lines without a sign did not change. The word `continue` sends the loop on to the next record, so a row with an empty cell is not counted.

Here is what the loop does with three records:

| Record | `r.count` | Before | With the new lines |
| --- | --- | --- | --- |
| 2023-05-02 | `"4"` | May gets 1 | May gets 1 |
| 2023-05-02 | `""` | May gets 1 | nothing |
| 2023-07-01 | `"2"` | July gets 1 | July gets 1 |

It looks sensible, and the tests pass. Lan types `git commit -am "Leave out rows without a number of birds"`. The letter `a` puts all changed files on the tray, if git knows them already.

Then work goes on. The program learns to draw, and the picture of the twelve months gets a commit too.

## How it came to light

At two in the afternoon Lan runs the program once more and reads all of its output:

```text file=examples/F6/c16sparrows/session.txt region=less
$ go run . records.csv
Jan 150  Feb 105  Mar 181  Apr  87  May  64  Jun 132
Jul  67  Aug  34  Sep  11  Oct  43  Nov  67  Dec 142
1083 records
```

No error, and a picture that looks right: March is still the highest and September still the lowest. Only the last line is wrong. In the morning the program said 1,263 records, and now it says 1,083. The 180 records that are missing are the ones without a number.

Were they bad rows? The question was in which months people *reported* tree sparrows. A person who saw the birds and did not count them did report them. For another question, how many birds sit together, the empty cell would indeed be a hole (@sec:a-machine-that-writes-code asks that one). Whether a row is good depends on the question.

In March the wrong program lost 36 records of 217, and in June 2 of 134. So the loss is not the same in all months, and the picture is false in its shape as well as in its height.

## Find the version

When did it happen? Without a trail you would now read the whole program. With a trail you read four lines:

```text file=examples/F6/c16sparrows/session.txt region=history
$ git log --oneline
f98b074 Draw the months
eadb47c Leave out rows without a number of birds
7dbf6de Say where the records come from
5a208dc Count the records of 2023 by month
```

`--oneline` prints one line for each commit, the newest first. The second line confesses. The sentence that Lan wrote in the morning has now paid for itself.

With a long story you use halves. Run the program of a commit in the middle: if its number is right, the mistake is younger. Each look halves the search, so 1,000 commits need about 10 looks.

## First the test, then the repair

A mistake that happened once can happen again. So the first step is a test that fails, as in Chapter 6. The right answer is made by hand: two records in May, one of them without a number, are two records.

```go file=examples/F6/c16sparrows/known_test.go region=known
func TestRecordWithoutCount(t *testing.T) {
    counts := countByMonth([]record{
        {"2023-05-02", "4"},
        {"2023-05-02", ""}, // seen, and nobody wrote how many
    })
    if counts["05"] != 2 {
        t.Errorf("May: got %d records, want 2", counts["05"])
    }
}
```

```text file=examples/F6/c16sparrows/session.txt region=fails
$ go test .
--- FAIL: TestRecordWithoutCount (0.00s)
    known_test.go:11: May: got 1 records, want 2
FAIL
FAIL    sparrows    0.464s
FAIL
```

The test says what we knew: the empty cell was not counted. Now the repair. We could delete the three lines by hand. But the story should say what happened, so we let git do it:

```text file=examples/F6/c16sparrows/session.txt region=revert
$ git revert --no-edit HEAD~1
Auto-merging main.go
[main b9d014f] Revert "Leave out rows without a number of birds"
 Date: Tue Dec 29 14:20:00 2026 +0700
 1 file changed, 3 deletions(-)
$ go test .
ok      sparrows    0.087s
$ go run . records.csv | tail -1
1263 records
```

`git revert` makes a new commit that takes back the changes of an old one [@gitrevert2026]. `HEAD` is the last commit, the one on which we stand, and `HEAD~1` is the one before it. The picture that was drawn in between stays: only the three lines go. Then the test passes, and the sum is 1,263 again.

Nothing was rubbed out. The mistake is still there, with a line through it, as in the field notebook. The command `git log --oneline --graph --all` draws the whole story with stars and strokes, and you have seen it as @fig:f6-16-tree.

