---
title: A machine that writes code
---

How many tree sparrows sit together when somebody writes them down? Take three records from the table: four birds, an empty cell, two birds. You have the answer in your head. Two records were counted, and six birds divided by two is three.

There are machines that write code. You type a request in plain words, and a program comes back. Let us ask such a machine for "a function that gives the average number of birds per record". The function below was written for this book, with a fault that we chose, because it is the fault that Chapter 7 taught you to see. Read it before you read on:

```go file=examples/F6/c16machine/main.go region=faulty
// meanBirds returns the average number of birds per record.
func meanBirds(cells []string) float64 {
    total := 0
    for _, cell := range cells {
        birds, _ := strconv.Atoi(cell)
        total += birds
    }
    return float64(total) / float64(len(cells))
}
```

It has a comment and good names, and it compiles. Would you use it?

## Read, then test

Treat this text like the work of any other person whom you do not know. They cannot know your table, and you will sign the result.

Go through it line by line. `strconv.Atoi` gives back a number and an error, and the error went into the blank name `_`. That is where a reader stops. What does `Atoi` give for an empty cell? The number 0, and an error that nobody looks at. So an empty cell becomes a flock of zero birds.

If you do not see it, a test does. You have the right answer already, because you worked it out by hand before you saw the code:

```go file=examples/F6/c16machine/testdata/known_test.go.txt region=known
func TestMeanBirds(t *testing.T) {
    got := meanBirds([]string{"4", "", "2"})
    if got != 3 {
        t.Errorf("4, empty, 2: got %v birds, want 3", got)
    }
}
```

```text file=examples/F6/c16machine/session.txt region=test
$ go test .
--- FAIL: TestMeanBirds (0.00s)
    known_test.go:9: 4, empty, 2: got 2 birds, want 3
FAIL
FAIL    machine 0.305s
FAIL
```

@fig:f6-16-three-cells shows what happened to the three records.

::: figure fig:f6-16-three-cells {fig=f6-16-three-cells width=1 alt="Three records. In the first somebody counted four sparrows, in the second the number is empty, in the third there are two. Six birds in two counted records give 3, and six birds in three records give 2."}
The same six birds, shared among two records or among three. Both sums are easy. Only the meaning of the empty cell decides between them.
:::

The repair leaves the empty cells out, and it says how many records it used:

```go file=examples/F6/c16machine/main.go region=repaired
// meanCounted leaves out the records without a number of birds.
func meanCounted(cells []string) (mean float64, counted int) {
    total := 0
    for _, cell := range cells {
        birds, err := strconv.Atoi(cell)
        if err != nil {
            continue
        }
        total += birds
        counted++
    }
    return float64(total) / float64(counted), counted
}
```

On the real table the two functions give this:

```text file=examples/F6/c16machine/session.txt region=run
$ go run . records.csv
first version: 7.35 birds per record
repaired:      8.57 birds in 1083 records
```

The first number is too small by more than one bird, and it looks as good as the second.

Notice also that the empty cells must be counted for the question of @sec:a-mistake-and-its-repair and left out for this one. The machine got only the words of the request. The question is yours.

## Four rules

1. **Know an answer first.** Work out a small case by hand before you ask for code, and turn it into a test. If you ask the machine for the test too, both can hold the same fault.
2. **Read each line.** If you cannot explain a line to a friend, it does not go into your project.
3. **Keep the licence.** If you see that a piece comes from the work of somebody, its licence still holds. If you do not know where a longer piece comes from, leave it out.
4. **Say that you used it.** One sentence in the message of the commit or in the methods is enough: for which part, and how you checked it. Schools and journals have their own rules. Read them first.

And one rule of care: what you type into such a service may go to a computer of somebody else. Names of people, places of rare animals and data that are not published do not belong there.

What these machines can do changes. The reason for the rules does not: a result with your name on it is yours, whoever typed the program.

::: check chk:f6-16-average-of-what
You give `meanCounted` a table in which every cell is empty. Which two values does it hold when the loop ends, and what does the last line then divide?
:::
