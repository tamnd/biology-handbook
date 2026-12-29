---
title: When a test fails
---

On 9 September 1947 the people at a large computer in Cambridge, Massachusetts, found out why a relay of the machine did not work. A moth had been caught in it. They took the moth out, taped it into the logbook, and wrote beside it: "First actual case of bug being found" [@chmmoth]. Engineers already called a fault in a machine a bug, and the moth was the first real one.

The search for a fault has a name. **Debugging** is the work of finding the cause of a wrong result in a program and repairing it. Such faults do not fly in from outside. We typed them.

There is a calm way to search, and biologists know it well. Treat the fault like an unknown cause in an experiment: observe, make the case small, cut the possibilities in half, and change one thing at a time.

## Yeast under a grid

You want to know how many yeast cells there are in \qty{1}{mL} of a culture. You use the counting chamber of Chapter 4, Functions: over each large square stands \qty{0.1}{mm^3}, so 10,000 squares make \qty{1}{mL}. The culture is too dense to count, so you first mix \qty{1}{mL} of it with \qty{9}{mL} of water.

An example with made-up numbers: four squares hold 52, 48, 55 and 45 cells. By hand:

- the mean is 200 / 4 = 50 cells on each square;
- the mixture has 50 times 10,000 = 500,000 cells in \qty{1}{mL};
- \qty{1}{mL} of culture became \qty{10}{mL} of mixture, so the culture is 10 times as dense: 5,000,000 cells in \qty{1}{mL}.

The program does the same with `mean` from Chapter 5, Many things.

```go file=examples/F6/c06chamber/testdata/fault.go region=cells
// timesDiluted tells how many times weaker the mixture is than
// the culture.
func timesDiluted(cultureML, waterML float64) float64 {
    return waterML / cultureML
}

// cellsPerML gives the yeast cells in 1 mL of the culture. counts
// holds the cells over each large square of the chamber.
func cellsPerML(counts []float64,
    cultureML, waterML float64) (float64, error) {
    perSquare, err := mean(counts)
    if err != nil {
        return 0, err
    }
    mixture := perSquare * 10000 // 10,000 squares hold 1 mL
    return mixture * timesDiluted(cultureML, waterML), nil
}
```

You turn the work by hand into a test, with the four counts, 1, 9, and the wanted answer 5000000. And it fails (`| head -2` shows only the first two lines):

```text file=examples/F6/c06chamber/session.txt region=fail
$ go test | head -2
--- FAIL: TestCellsPerML (0.00s)
    main_test.go:14: got 4500000 cells in 1 mL; want 5000000
```

## Five steps to the fault

**Read the message, and look at the number.** It is nine tenths of the right answer. A ratio is a trace: a factor of 10 or of 1,000 points to a unit, and a negative number to a swapped subtraction.

**Make the case small.** Take the smallest culture that you can think of: one square, one cell, no water. Then the answer must be 10,000. We add this test and run it by its name:

```text file=examples/F6/c06chamber/session.txt region=small
$ go test -run TestOneCell | head -2
--- FAIL: TestOneCell (0.00s)
    main_test.go:28: got 0 cells in 1 mL; want 10000
```

Now the fault shouts: there is a cell in the chamber, and the program finds none.

**Look in the middle.** The result passes through three stations: mean, mixture, culture. Print the value in the middle, and half of the path is cleared at once. For a short while the line `fmt.Println("cells in 1 mL of the mixture:", mixture)` goes in below `mixture`:

```text file=examples/F6/c06chamber/session.txt region=look
$ go test -run TestOneCell | head -3
cells in 1 mL of the mixture: 10000
--- FAIL: TestOneCell (0.00s)
    main_test.go:28: got 0 cells in 1 mL; want 10000
```

The mixture is right. So the fault stands after it, as @fig:f6-06-search-strip shows. One function is left: `timesDiluted`.

::: figure fig:f6-06-search-strip {fig=f6-06-search-strip width=1 alt="Three steps of a search from left to right, joined by arrows. One, the chamber: a grid with one yeast cell, and 1 cell on a square, with a tick. Two, the mixture: a tube with few cells and 10,000 cells in 1 mL, with a tick, and a magnifying glass that looks at this place first. Three, the culture: a flask, with 0 cells in 1 mL, where 10,000 are wanted, with a cross. A bracket under the first two says cleared, and one under the third says the fault is here."}
The path of the smallest case through the program. A look in the middle clears everything before it.
:::

**Repair one thing.** The function divides the water by the culture: 9 divided by 1 is 9, and 0 divided by 1 is 0. But one part of culture and nine parts of water make ten parts. People make this mistake with a pipette in their hand as well. The repair is one line: `return (cultureML + waterML) / cultureML`.

**Keep the test.** Remove the line that printed the middle, and run all tests. They pass, and the program gives 5000000 cells in \qty{1}{mL}. The small case of one cell and no water stays in the file. If the same fault ever comes back, the test meets it at the door.

When you are stuck, tell a friend, a plant or a rubber duck what each line does. Many faults fall out while you talk, because you read what stands there and not what you meant.

**One line to change.** In the repaired function, write `cultureML - waterML` in place of the sum. Which of the two tests fails, and what does it get?

::: lab lab:f6-06-three-planted-faults (Three planted faults) {kind=activity kit=kitchen hazard=0 minutes=40 people=none}
*Question.* Three faults are hidden in a small program. Can you find them all with tests?

*Your prediction.* The program counts the visits of birds to a feeder, from 6:00 on, hour by hour. The numbers are made up. Read the last function, `main`, and work out by hand what the program should print. Write the three answers down before you look at its output.

::: safety
There is no hazard in this activity beyond a screen and a keyboard.
:::

*You need.* A computer with Go, paper and a pencil. The program is `examples/F6/c06feeder` in the files of this handbook, or you type it.

```go file=examples/F6/c06feeder/main.go region=program
// Visits of birds to a feeder, hour by hour. Made-up numbers.
package main

import "fmt"

func total(visits []int) int {
    sum := 0
    for i := 1; i < len(visits); i++ {
        sum += visits[i]
    }
    return sum
}

// busiestHour: visits[0] is for the hour that starts at 6:00.
func busiestHour(visits []int) int {
    best := 0
    for i := range visits {
        if visits[i] > best {
            best = i
        }
    }
    return best + 6
}

func percentBefore(visits []int, hour int) float64 {
    early := total(visits[:hour-6])
    return 100 * float64(early) / float64(total(visits)-early)
}

func main() {
    visits := []int{0, 3, 9, 14, 8, 5, 2, 1}
    fmt.Println("visits:", total(visits))
    fmt.Println("busiest hour:", busiestHour(visits))
    fmt.Printf("before 9:00: %.1f%%\n", percentBefore(visits, 9))
}
```

*Steps.*

1. Run the program and compare each line with your answer. How many lines are wrong?
2. Write a test for each of the three functions, with a small case that you can work out in your head. Two or three hours of visits are enough.
3. Run the tests. Take one that fails, and make its case still smaller.
4. Look in the middle, repair one thing, and run all tests again.
5. When all pass, try each function on a slice in which the first hour is the busiest.

*What to look at.* For each function, note which case found the fault, and whether the output of the whole program had shown it.

*What can go wrong.* You see a fault while you type, and you repair it at once. Write the test all the same, and see it fail with the fault.

*Next.* Plant one fault of your own in a program that is right, and give it to a friend.
:::

::: check chk:f6-06-feeder-faults
Which three faults did you find in the lab, and which cases show them? One fault leaves no trace in the output of the whole program. Which one, and why?
:::
