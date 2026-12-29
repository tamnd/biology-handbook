---
title: What a function may change
---

A dish holds 100 young cells, and each of them divides once. Then there are 200. This function should do it:

```go file=examples/F6/c04dish/main.go region=program
// divide lets each cell in the dish divide once.
func divide(cells int) {
    cells = cells * 2
    fmt.Println("in the function:", cells)
}

func main() {
    cells := 100
    divide(cells)
    fmt.Println("in main:        ", cells)
}
```

Predict both lines of the output. Then look:

```text file=examples/F6/c04dish/session.txt region=run
$ go run .
in the function: 200
in main:         100
```

Inside the function the cells divided. Back in `main` there are 100, as if nothing had happened, and no message came. Where are the other 100 cells?

## A copy goes in

You have seen the answer in the four pictures of @sec:what-goes-in-and-what-comes-out. At the call the machine makes a new box for the function and copies the 100 into it. The box has the name `cells`, like the box in `main`, but it is another box. The function doubles the number in its own box. Then it ends, and its box is gone, with the 200 in it. @fig:f6-04-copy-box shows both boxes.

::: figure fig:f6-04-copy-box {fig=f6-04-copy-box width=1 alt="Panel a, nothing comes back: an arrow with the word copy leads from the box cells of main, 100, to a box cells in the function divide, where 100 is crossed out and 200 stands below. Main still has 100. Panel b, the result comes back: an arrow with the word return carries 200 into the box of main, where 100 is crossed out."}
In (a) the function changes its own copy, and `main` keeps the old number. In (b) the function returns the new number, and `main` puts it into its box.
:::

An enzyme takes in a molecule, changes it, and lets it go. The old molecule no longer exists. A function gets a copy of a number, and the original stays where it was. This is good news. After `divide(cells)` you can be sure that `cells` is the same number as before, whatever the function does inside.

The rule of the copy holds for numbers, texts and truth values. Chapter 5, Many things, brings long rows of values, and a function can reach into such a row and change it.

## The way back is `return`

If the new number should come back, the function has to return it, and `main` has to put it into a box:

```go file=examples/F6/c04rounds/main.go region=program
// divide gives the number of cells after one round of division.
func divide(cells int) int {
    return cells * 2
}
```

```go file=examples/F6/c04rounds/main.go region=loop
cells := 100
for round := range 3 {
    cells = divide(cells)
    fmt.Println("round", round+1, "cells", cells)
}
```

```text file=examples/F6/c04rounds/session.txt region=run
$ go run .
round 1 cells 200
round 2 cells 400
round 3 cells 800
```

Three rounds of division make 800 cells from 100. Read `cells = divide(cells)` from right to left: copy the number into the function, take what comes back, and write it into the box `cells`.

Leave out `cells =` and write only `divide(cells)`, and the compiler accepts the line. The function works out 200, gives it back, and nobody takes it. Each round prints 100. When a number should change and does not, look for a result that nobody caught.

## What is inside stays inside

Suppose that the function puts the new number into a box `after` before it returns it, and that a line in `main` prints `after`. The compiler refuses it with the words `undefined: after`. For `main` this name does not exist. It belongs to the function, as the inside of a cell belongs to the cell. So you can call a box `count` in ten functions, and none of them disturbs another.

::: check chk:f6-04-four-rounds
What do you change in the second program so that it follows a dish of 30 cells through four rounds? What is the last line of the output?
:::

## Play the function yourself

::: lab lab:f6-04-function-box (A friend is the function) {kind=activity kit=kitchen hazard=0 minutes=20 people=none}
*Question.* What does a person see of a function when only paper goes in and out?

*Your prediction.* You will send numbers to a function whose rule you do not know. Guess how many calls you need until you can say the rule.

::: safety
There is no hazard in this activity beyond paper and pencils. Use an empty cardboard box without staples.
:::

*You need.* One other person, a cardboard box, slips of paper, two pencils, and a sheet of paper as your memory.

*Steps.*

1. Your friend sits behind the box and is the function. In secret they write a rule for one number, about a living thing. For example: "The input is the number of insects. Return the number of their legs." The rule also says for which inputs there is no answer.
2. On your sheet draw a box, give it the name `x`, and write a number in it. This is your memory, and it stays with you.
3. Copy the number onto a slip and push it into the box. The sheet does not move.
4. Your friend may write on this slip. Then they push out a new slip with the result and tear up the old one. If there is no answer, the new slip says "error" and why.
5. Write input and result in a table, and call again with another number.
6. When you know the rule, write the first line of the function and its comment. Then change places.

*What to look at.* Look at your sheet after each call. Did the number in the box `x` change? Which of your inputs told you most?

*What can go wrong.* Your friend explains the rule or nods. A function speaks only through the slip that comes out.

*Next.* Play with two friends and two boxes, so that the result of the first function is the input of the second. Put the paper into the paper bin at the end.
:::
