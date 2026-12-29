---
title: A rule for one square
---

Look at one scale on the back of a lizard. It has a colour and about six neighbours. Now forget the lizard and keep the idea: a thing with a state, some neighbours, and a rule that gives the next state. What is the simplest world of this kind that is worth watching?

The mathematician John Conway found one, and Martin Gardner made it known in a magazine column in 1970 [@gardner1970]. It is called the Game of Life. It is played on squared paper. A square is either alive or empty. It has eight neighbours: the squares that touch it on a side or at a corner. The rule has two parts, and @fig:f6-12-rule shows four cases.

- A living square stays alive if two or three of its neighbours are alive. If not, it is empty in the next step.
- An empty square comes alive if exactly three of its neighbours are alive.

"Alive" is only a name here for a dark square. No lizard follows this rule. It is a toy to learn on, since you can check each step with a pencil.

::: figure fig:f6-12-rule {fig=f6-12-rule width=1 alt="Four patches of three by three squares, each with an arrow down to one square. A living square with one living neighbour becomes empty, with three it stays alive, with four it becomes empty. An empty square with three comes alive."}
The rule on four cases. The square in the frame is the one that you ask about. The numbers count its living neighbours.
:::

The rule needs two facts, "is it alive now?" and "how many neighbours are alive?", and gives one answer. That is a function with two parameters and one result.

```go file=examples/F6/c12square/main.go region=whole
package main

import "fmt"

// lives gives the state of one square in the next step.
func lives(alive bool, neighbours int) bool {
    if alive {
        return neighbours == 2 || neighbours == 3
    }
    return neighbours == 3
}

func main() {
    fmt.Println("neighbours  alive now  empty now")
    for n := range 9 {
        fmt.Printf("%10d  %9v", n, lives(true, n))
        fmt.Printf("  %9v\n", lives(false, n))
    }
}
```

If the square is alive, `lives` gives back the answer to "2 or 3?", which is `true` or `false`. If it is not, the machine goes on to the last line of the function, with the question "3?". The function `main` tries all cases, from no living neighbour to eight.

```text file=examples/F6/c12square/session.txt region=run
$ go run .
neighbours  alive now  empty now
         0      false      false
         1      false      false
         2       true      false
         3       true       true
         4      false      false
         5      false      false
         6      false      false
         7      false      false
         8      false      false
```

There are 18 cases, two states times nine numbers, and only three of them end alive. You can check all 18 in a minute.

Now change one line. Write `return neighbours == 2` in the last line of `lives`. Which entries of the table change? Only the right column is touched: the row for 2 becomes `true` and the row for 3 becomes `false`.

## A row of three

One square is not a world. Put three living squares in a row on squared paper, with empty squares all around, and do one step by hand.

| Square | Living neighbours | Now | Next |
| --- | --- | --- | --- |
| left or right end of the row | 1 | alive | empty |
| middle of the row | 2 | alive | alive |
| above or below the middle | 3 | empty | alive |
| above or below an end | 2 | empty | empty |

The row that lay flat now stands up. Do one more step, and it lies flat again. People call it a blinker. It blinks for ever, and the rule does not say a word about blinking.

::: definition def:f6-12-cellular-automaton (Cellular automaton) {lean="none: a term of modelling, not a statement of mathematics"}
A **cellular automaton** is a world made of many places, such as the squares of a grid. Each place has one of a few states. In each step every place gets its next state from the same rule, which looks at the place itself and at its neighbours.
:::

"Cellular" means the squares of the grid, not the cells of a body. The skin of the ocellated lizard has been described as a living cellular automaton, with scales as places and two colours as states [@manukyan2017]. Its rule differs in one important point: it gives a chance and not a yes or no. For each of two colours and each number of neighbours of the same colour, from 0 to 7, it needs a chance. That makes 16 chances, and the researchers counted them from their scans [@jahanbakhsh2022].

::: check chk:f6-12-corner-of-a-square
Four living squares form a block of two by two. How many living neighbours has each of them, and what does the block look like after one step?
:::

::: check chk:f6-12-rule-with-chance
A rule for a scale says: change colour with the chance 0.25 if more than half of your neighbours have your colour, and with the chance 0.01 if not. A green scale has six neighbours, two of them green. Which chance holds, and how does a program use it? (Chapter 11, Dice, has the tool.)
:::
