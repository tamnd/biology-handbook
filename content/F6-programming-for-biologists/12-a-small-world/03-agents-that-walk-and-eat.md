---
title: Agents that walk and eat
---

Look at the glass of an old aquarium. A green film covers it, and through the green runs a clear, crooked band. At the end of the band sits a snail. The great pond snail, *Lymnaea stagnalis*, is such a grazer: it feeds on the thin living film that covers things under water [@weise2022]. The snail eats, the film grows back, and some time later the track is gone.

How much of the glass stays green when many snails graze on it? A scale of a lizard stays in its place, and a snail does not. So our world needs a thing that carries its own values and changes its place.

All numbers in this section are made up. The glass has 20 rows of 20 squares, green or bare, and 20 snails. In each hour the following happens, in this order.

1. Each snail moves one square up, down, left or right, each with the same chance. At the edge it stays inside the glass.
2. If its new square is green, the snail eats it bare.
3. Each bare square becomes green again with the chance 0.05.

::: estimate est:f6-12-green-share (How green is the glass after a long time?)
Try one half. Then 200 of the 400 squares are green, and 20 snails find about 10 green squares in an hour. The other 200 squares are bare, and $200 \times 0.05 = 10$ of them grow back. As much grows back as is eaten, so the glass can stay like this. With more green the snails eat more than grows back, and with less green they eat less. So half of the glass should be green.
:::

Keep this number. Here is the snail in Go:

```go file=examples/F6/c12snails/main.go region=snail
type snail struct {
    row, col, meals int
}

// walk moves the snail one square up, down, left or right.
// At the edge of the glass it stays inside.
func (s *snail) walk(rng *rand.Rand) {
    switch rng.IntN(4) {
    case 0:
        s.row = max(s.row-1, 0)
    case 1:
        s.row = min(s.row+1, size-1)
    case 2:
        s.col = max(s.col-1, 0)
    case 3:
        s.col = min(s.col+1, size-1)
    }
}
```

A `snail` is a struct with three numbers: its row, its column, and how many times it has eaten. The method `walk` has a star in front of its type, `(s *snail)`. With the star the method works on the snail itself. Without it the method would move a copy and leave the snail where it was. `rng.IntN(4)` gives 0, 1, 2 or 3, and `switch` turns the number into a direction. With the seed 1, `snails[0]` starts in row 19 and column 2 and draws 3, 2 and 0: one square to the right, one back to the left, one up.

One hour for all snails:

```go file=examples/F6/c12snails/main.go region=hour
// oneHour moves each snail, lets it eat, and lets algae grow.
func oneHour(green [][]bool, snails []snail, rng *rand.Rand) {
    for i := range snails {
        s := &snails[i]
        s.walk(rng)
        if green[s.row][s.col] {
            green[s.row][s.col] = false
            s.meals++
        }
    }
    grow(green, rng)
}
```

The variable `s` is the address of the snail in the slice (Chapter 5, Many things), so `s.meals++` counts for this snail and not for a copy. The function `grow` lets each bare square become green with the chance `regrow`.

::: definition def:f6-12-agent-based-model (Agent-based model) {lean="none: a term of modelling, not a statement of mathematics"}
An **agent-based model** is a small world of single things, the agents. Each agent carries its own state, such as a place or an age, and acts by rules on what is near it. What happens to the whole is not written down. It comes out of the acts of the agents.
:::

An agent can be a snail, a fish in a shoal, a cell in a wound or a tree in a wood. "Acts" says nothing about a mind: a number is drawn, and a value in a box changes.

## The program disagrees

The program starts with a green glass and runs for 10,000 hours. It does so twice: once with snails that walk, and once with snails that jump in each hour to any square of the glass.

```text file=examples/F6/c12snails/session.txt region=run
$ go run .
seed 1, 20 snails, 400 squares
green share of the glass
        hour  walk  jump
           0  1.00  1.00
           1  0.95  0.95
          10  0.76  0.67
         100  0.59  0.52
        1000  0.61  0.54
       10000  0.61  0.50
mean of last  0.64  0.52
9000 hours
```

Look at the last lines. The snails that jump leave 0.52 of the glass green, close to the estimate. The snails that walk leave 0.64, although they are as many. Why? @fig:f6-12-snails shows it.

::: figure fig:f6-12-snails {fig=f6-12-snails width=1 alt="Left, a glass of twenty by twenty squares after 24 hours. Most are green, the bare ones lie in short crooked bands, and a line shows the way of one snail in a corner. Right, the green share from hour 0 to 200. The line for jumping falls from 1 to about 0.5, the line for walking stays near 0.6 to 0.7."}
Left, the glass after one day, with the way of one snail in red. Right, the green share in the first 200 hours. Both from the program with the seed 1.
:::

After two of its first three hours `snails[0]` was back where it began. A snail that walks is surrounded by the squares that it has grazed itself. After 24 hours the snail with the red track is still in its corner. Its next square is bare more often than a square somewhere on the glass. So it eats less, and more of the glass stays green.

Our estimate had an assumption that we did not write down: the chance to meet a green square is the green share of the whole glass. That holds for a snail that jumps. It fails for an animal that has a place and a past.

Is 0.64 a fact about snails? No. No snail was measured here. The smaller statement is: an animal that walks at random meets its own track, so the mean over the whole area predicts too many meals. Whether a living snail walks at random is a question for an aquarium.

::: check chk:f6-12-faster-film
Change one line: `regrow = 0.10`. Do the estimate with the green shares 1/2 and 2/3. Which one can stay? On which side of it do you expect the walking snails?
:::

::: check chk:f6-12-jump-above-half
The jumping snails leave 0.52 and not 0.50. Two snails can jump to the same green square in the same hour. In which direction does that push the green share?
:::
