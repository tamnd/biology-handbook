---
title: From number to place on paper
---

The first penguin of the table has a flipper of \qty{181}{mm}. You have a sheet of paper and a pencil. Where do you put the dot?

First fix two things. Which values must fit on the paper? The shortest flipper of the 342 birds is \qty{172}{mm} and the longest is \qty{231}{mm}, so an axis from 170 to \qty{235}{mm} has room for all. And where on the paper do these two ends lie? Say that the paper is 400 small steps wide, with some room left for numbers and words. Then \qty{170}{mm} lies at step 60 and \qty{235}{mm} at step 385.

The rest is a question that you know from any ruler: what share of the way have we gone?

::: example ex:f6-10-first-penguin (The place of the first penguin)
From one end of the axis to the other it is $235 - 170 = 65$, in mm.

Our bird has gone $181 - 170 = 11$ of them, and $11 / 65 = 0.169$ is its share of the way.

On the paper the whole way is $385 - 60 = 325$ steps. The share of it is $325 \times 11 / 65 = 55$ steps.

The axis begins at step 60, so the dot stands at $60 + 55 = 115$.
:::

@fig:f6-10-value-to-place shows the same three moves for the same bird.

::: mechanism mech:f6-10-value-to-place (How a value gets its place)
1. Mark the value on an axis whose two ends you have chosen.
2. Ask for its share of the way. At the low end the share is 0, at the high end it is 1.
3. Go the same share of the way on the paper. The share is what moves from the penguin to the paper, and the unit stays behind.

::: figure fig:f6-10-value-to-place {fig=f6-10-value-to-place width=1 alt="Three panels under one another. Panel 1: an axis in mm from 170 to 235 with a flipper laid along it, whose tip stands at 181. Panel 2: a bar from share 0 to share 1, filled up to 0.169. Panel 3: an axis of paper steps from 60 to 385 with a dot at 115."}
One bird on its way from the island to the paper. The dot stands at the same share of the way in all three panels.
:::
:::

What you did by hand is a small function:

```go file=examples/F6/c10place/main.go region=place
// place turns a value into a place on the paper. The value lo
// goes to the place from, and the value hi goes to the place to.
func place(v, lo, hi, from, to float64) float64 {
    share := (v - lo) / (hi - lo)
    return from + share*(to-from)
}

func main() {
    for _, mm := range []float64{170, 181, 200, 235} {
        x := place(mm, 170, 235, 60, 385)
        fmt.Printf("flipper %.0f mm: x = %.0f\n", mm, x)
    }
}
```

```text file=examples/F6/c10place/session.txt region=run
$ go run .
flipper 170 mm: x = 60
flipper 181 mm: x = 115
flipper 200 mm: x = 210
flipper 235 mm: x = 385
```

The function takes a value `v`, the two ends `lo` and `hi` of the values, and their places `from` and `to` on the paper. The last line goes this share of the way from `from` to `to`.

The program agrees with the work by hand: 181 mm stands at 115. The two ends and one value that you know are a good test for any axis.

Now a prediction. In the line that calls `place`, change `60, 385` into `385, 60`, and nothing else. Where will the shortest flippers stand? At the right end, because the way now begins there and leads to the left. So `from` may be larger than `to`, and you will need that in @sec:axes-by-program.

::: check chk:f6-10-gentoo-place
A Gentoo penguin has a flipper of \qty{222}{mm}. Work out its place on the same axis by hand. Is it to the right or to the left of the middle of the axis?
:::
