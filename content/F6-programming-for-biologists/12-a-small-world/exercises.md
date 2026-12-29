---
title: Exercises
---

You need squared paper, a pencil and the programs of this chapter. One star is a short problem, and three stars are a small project.

::: exercise exr:f6-12-three-in-a-corner {level=1 kind=computation}
Three living squares form an L: one square, the square below it, and the square to the right of that one. All others are empty. Draw the world after one step and after two steps.
:::

::: exercise exr:f6-12-count-the-looks {level=1 kind=estimation}
A world has 30 rows and 40 columns. For each square, `neighbours` looks at the square itself and at those around it.

1. About how many looks does one step of the world need?
2. A machine does 100 million looks in a second. About how long does it need for 100 steps?
:::

::: exercise exr:f6-12-a-generation-by-hand {level=1 kind=computation}
A population has the copies a, b, c, d, e and f in the places 0 to 5. For the next generation `rng.IntN(6)` gives 4, 0, 4, 2, 5, 4.

1. Which letters does the next generation have, in the order of the alphabet, and which are lost?
2. From this sorted row, the next six numbers are 3, 2, 5, 3, 1, 4. Write down the third generation.
3. What is the chance that a new copy of the fourth generation is an e?
:::

::: exercise exr:f6-12-corner-and-edge {level=1 kind=computation}
The grid has 6 rows and 6 columns.

1. Which rows and columns do the loops visit for `g.neighbours(0, 0)`?
2. How many neighbours has a square in a corner, and how many has one on an edge?
3. A colleague leaves out `max` and writes `for r := row - 1`. What happens?
:::

::: exercise exr:f6-12-plus-sign {level=1 kind=data}
A program plays a blinker. After step 1 five living squares form a plus sign. After step 2 only the four corners around the middle are alive. After step 3 the world is empty.

1. Which squares of step 1 are wrong?
2. One small piece is missing in the function `neighbours`. Which one? Show it with the left end of the blinker.
:::

::: exercise exr:f6-12-read-the-islands {level=1 kind=data}
Look at the table of the 10,000 islands in @sec:a-gene-in-a-small-world.

1. How many islands still have both variants after 20 generations, and after 50?
2. Show that the mean share after 100 generations follows, nearly to the last digit, from the column "fixed".
:::

::: exercise exr:f6-12-camouflage-claim {level=1 kind=context}
A web page shows a program that turns a brown lizard into a green and black one with a rule for each scale. The text says: "The simulation shows that the pattern hides the lizard from hawks." What can the program show at best, and what would you have to observe for this sentence?
:::

::: exercise exr:f6-12-forty-snails {level=2 kind=estimation compute=true}
Put 40 snails on the glass in place of 20.

1. Test the green shares 1/2 and 1/3 with the estimate of @sec:agents-that-walk-and-eat. Which one can stay?
2. Run the program with walking and with jumping snails. Which should be near your number?
:::

::: exercise exr:f6-12-no-young {level=2 kind=derivation}
Each of $m$ new copies of a gene takes one of the $m$ old copies at random.

1. Show that a certain old copy leaves no new copy at all with the chance $\left(\frac{m-1}{m}\right)^m$.
2. Work it out for $m = 12$. How many of the letters a to l do you expect to be lost in the first generation? How many were lost in the run with the seed 1?
:::

::: exercise exr:f6-12-which-colour-wins {level=2 kind=data}
After 19 generations 30 of Buri's bottles had only the white variant, and 28 had only the orange one [@buri1956]. Each bottle began with 16 of 32 copies of each.

1. What share of the decided bottles went to orange, and which share does the rule for neutral variants predict in the end?
2. A second fly room starts with 8 orange copies among 32. What do you expect after a long time?
3. What do the 28 and the 30 support, and what do they leave open?
:::

::: exercise exr:f6-12-how-long {level=2 kind=data compute=true}
A program lets 10,000 populations run until all copies come from one copy of the start, and counts the generations.

```text file=examples/F6/c12sol3/session.txt region=run
$ go run .
copies  mean generations  shortest  longest
     6               9.7         2       54
    12              21.4         3      168
    24              45.1         7      244
    48              92.3        16      484
```

1. By what factor does the mean time grow when the number of copies is doubled? Give a rough mean time for 960 copies.
2. For 12 copies, compare the shortest and the longest time with the mean. What does this say about a report with one run?
3. Write the program. The one with the letters has nearly all of it.
:::

::: exercise exr:f6-12-world-without-edges {level=2 kind=computation compute=true}
In a world without edges the last column touches the first one, and the last row touches the first one. A glider that leaves at the right comes in at the left.

1. What does `(c + cols) % cols` give for 6 columns and `c` equal to $-1$, 3 and 6?
2. Change `neighbours` with it. Why do you no longer need `max` and `min`?
3. After how many steps is a glider back at its first place on 6 by 6 squares, and on 10 by 10? Say it first, then run it.
:::

::: exercise exr:f6-12-lizard-skin {level=3 kind=computation compute=true}
Make a skin of 40 by 40 scales, each green or black at the start with the same chance. In each step a scale changes its colour with the chance 0.2 if more than half of its neighbours have its colour, and with the chance 0.01 if not. These chances are made up.

1. What mean share of neighbours with the same colour do you expect at the start? Will it rise or fall?
2. Print this share after 0, 1, 10 and 100 steps. Print the skin too, and look at it.
3. Name three differences between your skin and that of a lizard.
:::

::: exercise exr:f6-12-generation-in-place {level=3 kind=data compute=true}
A friend finds the line `next := make([]string, len(now))` in the program with the letters wasteful and writes `next := now`. We ran both programs in 20,000 worlds with 12 copies. With the new slice each place at the start had from 1,579 to 1,728 winners. With `next := now` place 0 had 294, place 6 had 1,809 and place 11 had 3,091.

1. What number do you expect for each place if all copies have the same chance?
2. Why does the first place do so badly? Think of what is in box 0 when the copy for place 11 is drawn.
3. Why would nobody see the fault in a single run, and which step of @alg:f6-12-unmeant-rule finds it?
:::

::: exercise exr:f6-12-two-copies {level=3 kind=derivation}
The smallest world with drift has $m = 2$ copies, a and b.

1. List the four pairs that the next generation can be. In how many of them is a letter lost?
2. Let $T$ be the mean number of generations until one letter is left. Explain why $T = 1 + \frac{1}{2} T$, and find $T$.
3. Somebody guesses that the mean time is about $2(m - 1)$. Test the guess with this result and with the four means of @exr:f6-12-how-long.
:::
