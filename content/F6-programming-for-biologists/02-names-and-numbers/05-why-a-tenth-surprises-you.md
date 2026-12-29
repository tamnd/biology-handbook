---
title: Why a tenth surprises you
---

A pipette is a biologist's third hand. You set it to \qty{0.1}{mL} and put yeast cells into a tube. You set it to \qty{0.2}{mL} and add sugar water. Now there are \qty{0.3}{mL} in the tube, and a child could tell you so. Ask the machine:

```go file=examples/F6/c02tenth/main.go region=program
func main() {
    fmt.Println(0.1 + 0.2)

    firstMillilitres := 0.1
    secondMillilitres := 0.2
    totalMillilitres := firstMillilitres + secondMillilitres
    fmt.Println(totalMillilitres)
    fmt.Println(totalMillilitres == 0.3)
    fmt.Printf("%.2f mL\n", totalMillilitres)
    fmt.Printf("%.20f\n", firstMillilitres)
}
```

```text file=examples/F6/c02tenth/session.txt region=run
$ go run .
0.3
0.30000000000000004
false
0.30 mL
0.10000000000000000555
```

First a word about the point. In many countries people write a decimal comma on paper. In a program it must be a point: Go reads `0,1` as a 0 and a 1.

The first line says `0.3`. The second says `0.30000000000000004`. The third says that the sum is not equal to `0.3`. Your computer is not broken, and every computer that you can buy will say the same. So what happened between line 1 and line 2?

## A ruler with the wrong marks

Do it with paper. You may use only a half, a quarter, an eighth, a sixteenth and so on, each at most once. Add some of them to build exactly one tenth.

| You add | The sum so far | Still missing |
| --- | --- | --- |
| 1/16 | 0.0625 | 0.0375 |
| 1/32 | 0.09375 | 0.00625 |
| 1/256 | 0.09765625 | 0.00234375 |
| 1/512 | 0.099609375 | 0.000390625 |
| 1/4096 | 0.099853515625 | 0.000146484375 |

You come closer with each step, and you never arrive. You know this from thirds: 0.3, 0.33, 0.333, and no row of threes is ever one third.

A machine keeps its numbers in switches that are on or off, so it builds everything from halves. A `float64` has room for 53 such steps, and then it must stop. What sits in the box is the nearest number that it can build, as @fig:f6-02-tenth shows [@goldberg1991].

::: figure fig:f6-02-tenth {fig=f6-02-tenth width=1 alt="Two rulers. On the upper one an arrow at 0.1 falls between 3/32 and 4/32. The lower one enlarges this piece with closer marks, and the arrow falls between two marks again."}
The marks of a machine are halves of halves. (a) With marks at each 1/32, one tenth lies between two marks. (b) The same piece with marks eight times as close. One tenth still lies between two marks, and so it goes on at each scale.
:::

The last line of the output shows the box itself: `%.20f` prints 20 digits after the point, and what is in there is `0.10000000000000000555`. It is a little more than a tenth. The box for 0.2 is a little too full as well. The sum of the two lands on the next mark of the ruler above 0.3, and `Println` shows it.

And line 1? There the two numbers stood in the text of the program, with no box. Go calculates with such numbers exactly, before the program runs [@pikeconstants2014; @gospec2026]. So the machine got a finished `0.3`. The surprise needs boxes, and measured numbers always sit in boxes.

## How large is the error?

The sum is off by about \qty{0.00000000000000004}{mL}. Your pipette is off by far more: suppose that it is good to \qty{0.001}{mL}. Then the pipette is wrong by more than ten million million times as much as the machine. For the biology, the machine is exact.

So do not fear the digits. The danger is somewhere else, in line 3. A program that asks "is the volume equal to 0.3?" gets the answer no, and does the wrong thing with a tube that is right. The repair is the question that you would ask at the bench: is it close enough?

```go file=examples/F6/c02close/main.go region=program
func main() {
    firstMillilitres := 0.1
    secondMillilitres := 0.2
    totalMillilitres := firstMillilitres + secondMillilitres
    gapMillilitres := math.Abs(totalMillilitres - 0.3)
    toleranceMillilitres := 0.001 // the pipette is no better
    fmt.Println(gapMillilitres)
    fmt.Println(gapMillilitres < toleranceMillilitres)
}
```

```text file=examples/F6/c02close/session.txt region=run
$ go run .
5.551115123125783e-17
true
```

Put `import "math"` on a line of its own below `import "fmt"`. The kit `math` holds tools for calculation. `math.Abs` drops the minus sign of a number, so the gap is positive whichever of the two is larger, and `math.Sqrt` takes a square root [@gomath2026]. The sign `<` asks "is it less than?" and gives a `bool`.

The number `5.551115123125783e-17` is the way the machine writes a tiny one. The `e-17` means: move the point 17 places to the left.

The tolerance does not come from the machine. It comes from your pipette, scale or ruler.

**Change one line.** In the first program of this section change `0.2` to `0.4` in both places, and change `0.3` to `0.5`. Predict whether the third line of the output says `true` or `false`. This time the errors happen to cancel, which is why such faults hide for so long.

::: check chk:f6-02-exact-numbers
Which of these can a machine keep exactly in a `float64`: 0.5, 0.25, 0.75, 0.3, 17? Use halves and quarters to decide.
:::

::: check chk:f6-02-tolerance
The smaller spring scale of the penguin study was good to \qty{25}{g} [@gorman2014]. Suppose that two weighings of one bird give \qty{3800}{g} and \qty{3825}{g}. Which tolerance would you put into a program that asks whether the mass has changed, and why not a smaller one?
:::
