---
title: The rule you did not mean
---

A farmer lets the hens out to one trough, and opens the same door first every day. Imagine how the hens behind that door grow fat. Nobody decided to favour them. It came out of the order of the doors.

Your program holds every rule that you meant, and some that you did not mean, and no error message tells you. Here are two of them, and a way to look for more.

## The grid that changed while it was read

In @sec:gliders-on-the-grid the function `next` made a new grid for the answers. A friend finds this wasteful and changes one line:

```go file=examples/F6/c12false/main.go region=fault
after := g
```

It compiles. But from Chapter 5, Many things, you know that this gives two names for one row of boxes, and here for one whole grid. The program plays a blinker both ways:

```text file=examples/F6/c12false/session.txt region=run
$ go run .
steps 0 to 3, a new grid       | the same grid
.....  .....  .....  .....     | .....  .....  .....  .....
.....  ..#..  .....  ..#..     | .....  ..##.  ..##.  ..##.
.###.  ..#..  .###.  ..#..     | .###.  .#.#.  ..##.  ..##.
.....  ..#..  .....  ..#..     | .....  .....  .....  .....
.....  .....  .....  .....     | .....  .....  .....  .....
```

On the left it blinks. On the right it turns into a lopsided shape at step 1, and from step 2 on into a block that never changes again. The rule in `lives` is the same. Follow the machine in @fig:f6-12-in-place.

::: figure fig:f6-12-in-place {fig=f6-12-in-place width=1 alt="Upper strip: a row of three living squares becomes a column of three in a new grid. Lower strip: the same start, changed in place row by row. In row 1 two squares come alive in place of one, and the end is a lopsided shape. A frame marks the first wrong square."}
One step of a blinker. Above, the answers go into a new grid. Below, they go into the grid that is still being read. The frame marks the first square that gets a wrong answer.
:::

The machine goes row by row, and from left to right in each row. In row 1 it comes to the square above the middle of the blinker. Three living neighbours: alive, and this is right. The next square has two living neighbours in the old world. But its left neighbour has come alive a moment ago, in the same grid. So the machine counts three, and the square comes alive. That is wrong.

In this world the news from the left and from above arrives before the news from the right and from below. That is a rule, and nobody meant it.

## The snail that is always first

The second one is harder to see. We put 100 snails on the glass, so that green squares are few, and count how much each snail eats in 1,000 days. All have the same rule. In each hour the loop `for i := range snails` lets `snails[0]` go first and `snails[99]` last.

```text file=examples/F6/c12order/session.txt region=run
$ go run .
seed 1, 100 snails, 1000 days
meals of one snail in a day
place in slice  fixed order  new order
      0 to 19          4.15       3.84
     20 to 39          3.98       3.84
     40 to 59          3.85       3.85
     60 to 79          3.70       3.85
     80 to 99          3.56       3.85
```

With the fixed order a snail from the first 20 places eats 4.15 times a day, and one from the last 20 places 3.56 times. The first ones get 17 percent more. When two snails reach a green square in the same hour, it is always the one with the smaller number that eats it. A report about "strong and weak grazers" would be about the numbers of their boxes.

The repair is one line. `rng.Perm(100)` gives the numbers 0 to 99 in a random order [@gorandv2], so that each hour has its own order:

```go file=examples/F6/c12order/main.go region=fair
for _, i := range rng.Perm(len(snails)) {
    s := &snails[i]
```

Now all places eat 3.84 or 3.85 times a day. The mean over all 100 snails is 3.85 in both columns, so anyone who looks only at the mean sees no fault.

A fixed order is not always wrong. In a herd the strongest animal may well eat first. Then write it as a rule, with a reason.

## How to look for a rule that nobody wrote

Ask the program questions whose answers you know from the rules that you did mean.

::: algorithm alg:f6-12-unmeant-rule (Search for a rule that you did not mean)
1. Play a small case by hand, and compare each step: a blinker, a glider, four copies of a gene.
2. Turn the world or look at it in a mirror. If the rule has no favourite direction, the result must be turned in the same way.
3. Change the names, the places in the slice or the order. What should make no difference must make no difference.
4. Set the numbers so that you know the end: no snails, no growth, a chance of 0 or of 1.
5. Compare with an estimate or a proof, and find the reason for each difference.
:::

The second step finds the fault of the grid: the blinker looks the same from left and right, and the shape at step 1 does not. The third step finds the fault of the snails.

Researchers met the same trouble. In 1992 Martin Nowak and Robert May wrote about players on a grid who help or cheat their neighbours [@nowak1992]. A year later two others reported that such results differ greatly when time does not go in common steps [@huberman1993]. Nowak, May and a co-worker answered that their main results hold without common steps too [@nowak1994].

::: check chk:f6-12-mirror-the-blinker
A program changes its grid in place, but it goes through the rows from the bottom up and through each row from right to left. Without running it: how will the lopsided shape of the blinker differ from the one in @fig:f6-12-in-place?
:::
