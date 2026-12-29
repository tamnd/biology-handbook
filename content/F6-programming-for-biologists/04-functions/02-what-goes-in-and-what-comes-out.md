---
title: What goes in and what comes out
---

A yeast cell lives on sugar, and all its sugar comes in through its surface. The volume says how much life there is to feed, and the surface says how wide the door is. So one width leads to two questions, and one function can answer both.

Do the yeast cell by hand. The surface of a ball is $\pi d^2 = 3.14 \times 25 = \qty{78.5}{\micro m^2}$. The volume is the surface times $d/6$, which gives $78.5 \times 5/6 = \qty{65.4}{\micro m^3}$. Now the program:

```go file=examples/F6/c04skin/main.go region=program
// ballSizes gives the surface (µm²) and the volume (µm³)
// of a ball. widthMicro is its width in µm.
func ballSizes(widthMicro float64) (float64, float64) {
    surface := math.Pi * widthMicro * widthMicro
    volume := surface * widthMicro / 6
    return surface, volume
}

func main() {
    surface, volume := ballSizes(5)
    fmt.Printf("surface %.1f\n", surface)
    fmt.Printf("volume  %.1f\n", volume)
    fmt.Printf("surface for each µm³ %.2f\n", surface/volume)
}
```

```text file=examples/F6/c04skin/session.txt region=run
$ go run .
surface 78.5
volume  65.4
surface for each µm³ 1.20
```

Two types stand in the second pair of brackets, so two values come back. They come in the order of the `return` line, and `surface, volume :=` puts them into two boxes in the same order. The last output line is a number for the life of the cell: each $\qty{1}{\micro m^3}$ of yeast has $\qty{1.2}{\micro m^2}$ of surface to feed it. We come back to it in @sec:functions-across-scales.

## A call, box by box

What does the machine do at `ballSizes(5)`? It makes new boxes for the names of the function, copies the 5 into the first of them, and starts at the top of the function. At `return` the values go back, and the boxes of the function are gone [@gospec2026].

| Line | What the machine does | Boxes of the function now |
| --- | --- | --- |
| `ballSizes(5)` | makes the box `widthMicro` and copies 5 into it | `widthMicro` 5 |
| `surface := ...` | works out $\pi \times 5 \times 5$ | `widthMicro` 5, `surface` 78.54 |
| `volume := ...` | works out $78.54 \times 5/6$ | the same, and `volume` 65.45 |
| `return surface, volume` | sends copies of two values back to `main` | none |

@fig:f6-04-call-strip shows the same call as four pictures. The box `surface` in the function and the box `surface` in `main` have the same name, as two people can, but they are two boxes.

::: figure fig:f6-04-call-strip {fig=f6-04-call-strip width=1 alt="Four panels show memory during a call of ballSizes, with the boxes of main above and those of the function below. Panel a: the function has widthMicro 5. Panel b: it also has surface 78.5 and volume 65.4. Panel c: two arrows carry these values up into the boxes of main. Panel d: main keeps them, and the place of the function is empty."}
One call in four pictures. The function gets boxes of its own when the call begins, and they are gone when it ends. Only the values that `return` names come back.
:::

::: check chk:f6-04-trace-two
Follow `ballSizes(2)` in the same way. Which numbers stand in the three boxes of the function before the `return`? Take $\pi = 3.14$.
:::

## The compiler counts what you give

Forget the width and write `ballSizes()`. The answer is a letter from the machine:

```text file=examples/F6/c04skin/session.txt region=noargs
$ go run ../a/main.go
# command-line-arguments
../a/main.go:17:21: not enough arguments in call to ballSizes
    have ()
    want (float64)
```

"Have" is what your call gave, an empty pair of brackets. "Want" is what the function was written for, one `float64`. The compiler compares the two for each call in the program. If you write `ballSizes("5")`, with quotation marks, it refuses that too, because a text is not a number.

## What the compiler cannot count

Our second task comes from a flask. A culture of yeast held 520,000 cells in each mL at nine in the morning, and 2,100,000 at noon, 180 minutes later. (This is an example with made-up numbers.) How long does one doubling take? The culture grew by the factor $2100000/520000 = 4.04$. Two doublings make a factor of 4, so there were a little more than two in 180 minutes, and one takes a little less than 90 minutes.

The function `math.Log2` tells how many doublings lie in a factor: for 8 it gives 3, since $2 \times 2 \times 2 = 8$.

```go file=examples/F6/c04doubling/main.go region=function
// doublingMinutes gives the doubling time of a culture that
// grew from start to end (cells per mL) in the given minutes.
func doublingMinutes(start, end, minutes float64) float64 {
    return minutes / math.Log2(end/start)
}
```

When inputs have the same type, one `float64` after the last name is enough. Now call it twice. The second call has the first two numbers in the wrong order:

```go file=examples/F6/c04doubling/main.go region=calls
fmt.Printf("%.0f\n", doublingMinutes(520000, 2100000, 180))
fmt.Printf("%.0f\n", doublingMinutes(2100000, 520000, 180))
```

```text file=examples/F6/c04doubling/session.txt region=run
$ go run .
89
-89
```

The first answer, 89 minutes, agrees with our estimate. The second says that a doubling takes 89 minutes less than no time. The compiler was content with three numbers. It does not read their meaning. A changed order gave a changed sign here, as in the story of the pumps, only easier to see.

Three habits help:

- Give each input a name that says what it is, with its unit, and read the call and the first line of the function side by side.
- Look at the sign and the size of each result.
- Let the function refuse what cannot be true. You learn this in @sec:when-a-function-cannot-answer.

::: check chk:f6-04-wrong-order
Someone calls `doublingMinutes(180, 520000, 2100000)`. Does the compiler refuse the line? What did they mix up?
:::
