---
title: Gliders on the grid
---

A ring of mushrooms stands in a lawn, and a year later the ring is wider. No mushroom has walked. The old ones are gone, and new ones came up farther out. A shape can travel although none of its parts does.

Can that happen on squared paper? Draw five living squares as in the upper left of @fig:f6-12-glider, write the number of living neighbours into each square, and apply the rule.

::: figure fig:f6-12-glider {fig=f6-12-glider width=1 alt="Above, a world with the number of living neighbours in each square, dots on the five squares that are alive next, and an arrow to the next world. Below, the worlds at steps 0 to 4. At step 4 the first shape is back, one square lower and one to the right."}
A glider. Above is one step by hand: the numbers count the living neighbours, and a dot marks each square that is alive in the next step. Below are the steps 0 to 4.
:::

After four steps the same shape is back, one square lower and one square to the right. It is called a glider. The rule has no word for "move". By hand each step takes minutes, so let the machine do it.

## A slice of rows

First we need a place for the grid. A slice is a row of boxes (Chapter 5, Many things). A grid is a slice whose boxes hold slices, as in @fig:f6-12-grid-memory.

::: figure fig:f6-12-grid-memory {fig=f6-12-grid-memory width=1 alt="A small box named g points to a column of four boxes with the numbers 0 to 3. Each of them points to its own row of five boxes, some of them dark. The box in row 1 and column 2 has a frame and the name g[1][2]."}
A grid of four rows and five columns in the memory. Dark means `true`. The first number in `g[1][2]` chooses the row, the second one the box in this row, and both count from 0.
:::

```go file=examples/F6/c12life/main.go region=grid
// A grid is a slice of rows, and a row is a slice of squares.
type grid [][]bool

func newGrid(rows, cols int) grid {
    g := make(grid, rows)
    for row := range g {
        g[row] = make([]bool, cols)
    }
    return g
}
```

The line with `type` gives the name `grid` to a slice of slices of `bool`. The first `make` gives the outer row, with one small box for each row of the grid. The loop then makes the rows themselves, each with `cols` boxes that hold `false`. If you leave out the loop, the program compiles, and it stops with a panic as soon as it touches `g[0][0]`. There is an outer row, but there are no squares in it.

## Count, then decide

```go file=examples/F6/c12life/main.go region=neighbours
// neighbours counts the living squares around one square.
// Nothing lives outside the grid.
func (g grid) neighbours(row, col int) int {
    count := 0
    for r := max(row-1, 0); r <= min(row+1, len(g)-1); r++ {
        for c := max(col-1, 0); c <= min(col+1, len(g[r])-1); c++ {
            itself := r == row && c == col
            if g[r][c] && !itself {
                count++
            }
        }
    }
    return count
}
```

One thing is new in the first line of this function: `(g grid)` stands before its name. Such a function is called a method. It belongs to the type `grid`, and you call it with a point, `g.neighbours(1, 2)`, as you did with `t.Errorf` in the tests.

The two loops run over the three rows and three columns around the square. `max` gives the larger of two numbers and `min` the smaller one, so the loops never ask for row $-1$. The square itself is in the middle of the nine, and `!itself` leaves it out of the count.

Now one step for the whole world:

```go file=examples/F6/c12life/main.go region=next
// next gives the world one step later, in a new grid.
func (g grid) next() grid {
    after := newGrid(len(g), len(g[0]))
    for row := range g {
        for col := range g[row] {
            n := g.neighbours(row, col)
            after[row][col] = lives(g[row][col], n)
        }
    }
    return after
}
```

The answers go into a new grid, `after`, while the questions are asked of the old one. Keep this in mind. In @sec:the-rule-you-did-not-mean we take it away.

The rest of the program puts the five squares into a grid of six by six, calls `next` four times, and prints `#` for a living square and a point for an empty one.

```text file=examples/F6/c12life/session.txt region=run
$ go run .
step 0   step 1   step 2   step 3   step 4
.#....   ......   ......   ......   ......
..#...   #.#...   ..#...   .#....   ..#...
###...   .##...   #.#...   ..##..   ...#..
......   .#....   .##...   .##...   .###..
......   ......   ......   ......   ......
......   ......   ......   ......   ......
```

These are the worlds of @fig:f6-12-glider. The test `TestGliderMoves` in the program folder compares the last one with a glider drawn one square lower and to the right. That is the known answer from your pencil.

::: check chk:f6-12-without-its-top
Change one thing: take away the topmost square of the glider. Four living squares are left. The first two steps give a block of two columns and three rows. What happens at step 3, and after that?
:::

::: check chk:f6-12-end-of-the-world
Nothing lives outside our grid. Does a glider that reaches the corner go on for ever? Which line of the program decides it?
:::

::: simulation sim:f6-12-grid (A glider, and a fault that stops it) {sim=grid}
The program `grid` plays the Game of Life on 8 by 8 squares, and it starts with a glider of five living squares. It prints the worlds side by side. After 4 steps the glider has its shape again, 1 row down and 1 column to the right. No square has moved. With the flag `-in-place` the program makes a fault: it writes the answers into the grid that it still reads. After the first step 2 squares are wrong. After the second step a block of four squares is left, and it never moves again. The rule for one square is the same in both runs, and no error message comes. The program writes its tables to `sims/F6/grid/out/`.

*What it leaves out.* Nearly all of biology. No square eats, ages or has young. Nothing lives outside the grid, so its edge is part of the model too.

*What to change.* In the folder `sims`, run `go run ./F6/grid -in-place -start blinker` and compare it with the run with no `-in-place`. The blinker ends as a block too. Then go back to the glider and run `go run ./F6/grid -steps 40`. The program now draws only the first world and the last one. Before you look, say what is left of the glider when it has come to the corner.
:::

## Life with rice

::: lab lab:f6-12-rice-life (The Game of Life with rice) {kind=home kit=kitchen hazard=0 minutes=30 replicates=3 control="a blinker, whose steps you know, played before each new start" people=none}
*Question.* Does a small random start vanish, stand still, or stay in motion for 10 steps?

*Your prediction.* Write down how many of three starts will vanish.

::: safety
Dry grains on the floor are slippery, so sweep them up at once. Keep lentils away from children under four and from pets, because they can choke on them.
:::

*You need.* Paper with 10 by 10 squares of about \qty{2}{cm}, rice, lentils, a coin, a pencil.

*Steps.*

1. Play a blinker for two steps. Rice marks a living square. Put a lentil on each empty square that will come alive, and push the rice to the edge of its square where a square will be empty.
2. When you have looked at all squares, and not before, take the pushed rice away and put rice in place of the lentils. This was one step.
3. If the blinker stands up and lies down again, you work correctly. Clear the paper.
4. Throw the coin for each of 9 squares in the middle, three rows of three. Heads means rice. Play 10 steps, and write down the number of living squares after each, and the end.
5. Do steps 1 to 4 three times.

*Where the error comes from.* A grain is taken away too early, and the next square is judged by a world that is half old and half new.

*Clean up.* Put the grains in the bin and not in the sink. Wash your hands.
:::
