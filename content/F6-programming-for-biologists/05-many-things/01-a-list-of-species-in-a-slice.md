---
title: A list of species in a slice
---

Sit at a window for ten minutes after sunrise and write down the birds in the order in which they come. A tree sparrow (*Passer montanus*) lands on the wall. Then a spotted dove (*Spilopelia chinensis*). Then a tree sparrow again, perhaps the same one. Your list has three lines, and you do not know how many there will be in the end.

On paper this is easy, because a page has room below the last line. In a program you cannot write `bird1`, `bird2`, `bird3` for birds that have not come yet. What you need is one name for the whole list, and a way to make the list longer. Here is an example with a made-up morning:

```go file=examples/F6/c05birds/main.go region=program
// A morning list of birds, in the order in which they came.
package main

import "fmt"

func main() {
    birds := []string{"sparrow", "dove", "sparrow"}
    birds = append(birds, "egret")
    fmt.Println(len(birds), "birds, the first was a", birds[0])
    for i, name := range birds {
        fmt.Println(i, name)
    }
}
```

```text file=examples/F6/c05birds/session.txt region=run
$ go run .
4 birds, the first was a sparrow
0 sparrow
1 dove
2 sparrow
3 egret
```

::: definition def:f6-05-slice (Slice)
A **slice of values**, or slice for short, is a row of values of one type under one name. The places of the row are numbered from 0.
:::

| Part | What it does |
| --- | --- |
| `[]string` | The type: a row of texts. `[]float64` is a row of measured numbers. |
| `{"sparrow", ...}` | The values at the start, with commas between them. |
| `append(birds, "egret")` | Gives a row with one more box at the end. The program puts it back under the name `birds`. |
| `len(birds)` | The number of boxes, here 4. |
| `birds[0]` | The value in the box with the number 0, which is the first one. |
| `for i, name := range birds` | One round for each box. `i` is its number, and `name` is a copy of what it holds. |

@fig:f6-05-slice shows the memory. The name `birds` stands on a small box. It does not hold the birds. It holds the place where the row begins, and the number of boxes.

::: figure fig:f6-05-slice {fig=f6-05-slice width=1 alt="(a) A small box with the name birds and the words 3 boxes points to a row of three boxes with the numbers 0, 1 and 2, which hold sparrow, dove, sparrow. (b) The box birds says 4 boxes. The fourth box has the number 3, stands on a tint and holds egret. Above each box stands its bird."}
(a) The slice before `append`. (b) The slice after it. The row has four boxes, and the last one has the number 3.
:::

## One box too far

The great egret (*Ardea alba*) is the fourth bird, and its box has the number 3. Suppose you want the last bird and write `birds[len(birds)]`. The compiler accepts the line. When the program runs, it stops there, with the words `index out of range [4] with length 4`.

Read this as a letter with two facts in it. You asked for the box with the number 4. The row has 4 boxes, so its numbers go from 0 to 3. The repair is `birds[len(birds)-1]`. The message begins with the word `panic`, but the stop is a help: a program that read some other part of the memory and went on would be worse.

## The mean of a row

A function can take a slice, and then it works for five values or for five thousand. Volume F4 taught you the mean. Here it is as a function that this volume will use many times:

```go file=examples/F6/c05mean/main.go region=mean
// mean gives the mean of the values, or an error if there are none.
func mean(xs []float64) (float64, error) {
    if len(xs) == 0 {
        return 0, fmt.Errorf("mean of no values")
    }
    sum := 0.0
    for _, x := range xs {
        sum += x
    }
    return sum / float64(len(xs)), nil
}
```

The loop has the sign `_` where the number of the box would stand. It says that we do not need the number. Look at the first question of the function. The mean of no values does not exist, because 0 divided by 0 is no number. So the function returns an error, as in Chapter 4, Functions.

Five penguins in a table of real birds from Antarctica weighed 3,750, 3,800, 3,250, 3,450 and \qty{3650}{g} [@gorman2014]. Their sum is 17,900, and a fifth of it is 3,580. The program prints 3580 as well. For an empty slice, `[]float64{}`, it prints a zero and the words `mean of no values`.

::: check chk:f6-05-numbers-of-boxes
A slice `seeds` holds 12 masses. Which number does the last box have? Which does the first? What happens with `seeds[12]`?
:::

::: check chk:f6-05-empty-start
You want to collect the names of all birds that weigh more than \qty{100}{g}, and you do not know how many there are. What does the slice hold before the loop, and which line inside the loop makes it longer?
:::
