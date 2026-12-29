---
title: Say it once, in a function
---

Take three cells that are close to round. A small round bacterium is about $\qty{1}{\micro m}$ wide, a cell of baker's yeast about $\qty{5}{\micro m}$, and a human egg cell about $\qty{120}{\micro m}$ [@milo2015]. How much room is there inside each of them?

A ball of the width $d$ has the volume $V = \pi d^3/6$. Work it out by hand first. For the bacterium $d^3$ is 1, so the volume is $\pi/6$, or $\qty{0.52}{\micro m^3}$. For the yeast cell $d^3$ is 125, and the volume is $\qty{65.4}{\micro m^3}$. For the egg $d^3$ is 1,728,000, and the volume is about $\qty{905000}{\micro m^3}$.

Now the machine. You know everything that it needs from Chapter 2, Names and numbers. The only new thing is `math.Pi`, the number $\pi$ from the kit `math`. Here are the lines inside `main`. The first instruction with the rule was typed, and the other two were copied from it and changed:

```go file=examples/F6/c04copies/main.go region=copies
bacterium := 1.0 // width in µm
yeast := 5.0
egg := 120.0
fmt.Println(math.Pi / 6 * bacterium * bacterium * bacterium)
fmt.Println(math.Pi / 6 * yeast * yeast * bacterium)
fmt.Println(math.Pi / 6 * egg * egg * egg)
```

```text file=examples/F6/c04copies/session.txt region=run
$ go run .
0.5235987755982989
13.089969389957474
904778.6842338605
```

Compare with your work by hand before you read on. Which cell is wrong?

The yeast cell should hold 65.4 and the screen says 13.09, with many more digits. Look at the second instruction: the last factor is still `bacterium`. When you copied the line, you had three words to change, and you changed two. The machine did not complain, because the line is good Go. And 13 looks harmless: it stands between the bacterium and the egg, where a yeast cell belongs.

## One rule with a name

The rule for the ball is one thought, so write it in one place. Give it a name, and leave a gap where the width goes:

```go file=examples/F6/c04cellsize/main.go region=program
// ballVolume gives the volume of a ball in µm³.
// widthMicro is the width of the ball in µm.
func ballVolume(widthMicro float64) float64 {
    return math.Pi / 6 * widthMicro * widthMicro * widthMicro
}

func main() {
    fmt.Printf("bacterium %.2f\n", ballVolume(1))
    fmt.Printf("yeast     %.2f\n", ballVolume(5))
    fmt.Printf("human egg %.2f\n", ballVolume(120))
}
```

```text file=examples/F6/c04cellsize/session.txt region=run
$ go run .
bacterium 0.52
yeast     65.45
human egg 904778.68
```

Now all three cells are right. The name `func` is an old friend: you have typed `func main()` since Chapter 1, Hello, cell. A **function of a program**, called a function from here on, is a part of it with a name of its own. You give it values, it carries out its instructions, and it gives a value back. Here is ours, piece by piece:

| Piece | What it says |
| --- | --- |
| `func ballVolume` | Here begins a function, and this is its name. |
| `(widthMicro float64)` | It needs one value, a `float64`. Inside, this value has the name `widthMicro`, a width in µm. |
| `float64` before the brace | It gives one value back, and this one is a `float64` too. |
| `return` | Work out what stands here, give it back, and leave the function. |
| `ballVolume(5)` | A **call**: carry out the function now, with 5 in the gap. |

The program still begins at `main`. The function above it is a recipe that waits for a call. The value that comes back takes the place of `ballVolume(5)`, as if you had typed 65.45 there.

@fig:f6-04-one-wrong-copy shows what we gained. On the left each copy of the rule can go wrong without the others. On the right a fault would spoil all three cells, so you would see it at the first cell that you know. After one repair, all three are right.

::: figure fig:f6-04-one-wrong-copy {fig=f6-04-one-wrong-copy width=1 alt="Panel a, three copies: a bacterium, a yeast cell and an egg cell each have a box with the rule d times d times d. In the box of the yeast cell one d is a b, and the box is marked. The results are 0.52, 13.1 and 904779. Panel b: the three cells lead to one box, ballVolume, and the results are 0.52, 65.4 and 904779."}
The same three cells, with three copies of the rule (a) and with one function (b). In (a) the yeast cell uses the width $b$ of the bacterium in one place. The cells are not to scale.
:::

## How many yeast cells fit in an egg?

A call can stand wherever a number can stand, also in the middle of a sum. Put this line at the end of `main`, and predict what it prints. The egg is 24 times as wide as the yeast cell.

```go file=examples/F6/c04cellsize/testdata/ratio.go region=ratio
fmt.Printf("%.0f\n", ballVolume(120)/ballVolume(5))
```

```text file=examples/F6/c04cellsize/session.txt region=ratio
$ go run ../ratio/main.go
13824
```

The egg holds as much as 13,824 yeast cells, which is $24 \times 24 \times 24$. If you said 24, you are in good company: we see the width, and the cell lives in its volume.

::: check chk:f6-04-ten-wide
Another yeast cell is $\qty{10}{\micro m}$ wide, twice as wide as ours. Predict `ballVolume(10)` from the output of this section, without a new calculation from the start.
:::
