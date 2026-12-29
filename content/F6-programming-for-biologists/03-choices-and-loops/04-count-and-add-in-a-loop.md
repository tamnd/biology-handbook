---
title: Count and add in a loop
---

Pour a handful of beans into a bowl on a kitchen balance, one after another. The display climbs: 200, 493, 879. It never tells you the mass of a single bean, and it does not remember the beans. It holds one number, the sum so far. A loop can do the same with one box.

Add up the first four beans of our made-up drawer: 200, 293, 386 and 479 mg. Before the first bean the bowl is empty, so the box starts at 0.

| Round | `seed` | `massMilligrams` | what the line `sum += massMilligrams` does | `sum` now |
| --- | --- | --- | --- | --- |
| before | none | none | nothing yet | 0 |
| 1 | 0 | 200 | 0 + 200 | 200 |
| 2 | 1 | 293 | 200 + 293 | 493 |
| 3 | 2 | 386 | 493 + 386 | 879 |
| 4 | 3 | 479 | 879 + 479 | 1358 |

The new sign `+=` means: take what is in the box on the left, add what stands on the right, and put the result back into the box. The line `sum += massMilligrams` is a short form of `sum = sum + massMilligrams`. In mathematics that would be nonsense. In a program it is an order: first work out the right side with the old value, then store it.

The mean is the sum divided by the number of beans, as in F4:

$$ \bar{x} = \frac{200 + 293 + 386 + 479}{4} = \frac{1358}{4} = 339.5. $$

You will use this pattern often:

::: algorithm alg:f6-03-count-and-add (Count and add)
1. Before the loop, make a box for each result and put the starting value into it, 0 for a count or a sum.
2. In the loop, look at one thing in each round. Ask whether it counts. If yes, add to the box: 1 for a count, the value for a sum.
3. After the loop, use the box: print it, or divide the sum by the count.
:::

Here is the mean of all ten thousand beans.

```go file=examples/F6/c03mean/main.go region=loop
const seeds = 10000
sum := 0
for seed := range seeds {
    massMilligrams := 200 + seed*93%301
    sum += massMilligrams
}
mean := float64(sum) / seeds
fmt.Println("sum: ", sum, "mg")
fmt.Printf("mean: %.2f mg\n", mean)
```

```text file=examples/F6/c03mean/session.txt region=run
$ go run .
sum:  3499923 mg
mean: 349.99 mg
```

Is it plausible? The masses lie evenly between 200 and 500 mg, so the middle is \qty{350}{mg}, and the mean is a hair away from it.

## The box that is emptied in each round

Now the mistake that nearly each beginner makes once. In this version, one line has slipped to the wrong place:

```go file=examples/F6/c03falsemean/main.go region=loop
for seed := range seeds {
    sum = 0
    massMilligrams := 200 + seed*93%301
    sum += massMilligrams
}
```

```text file=examples/F6/c03falsemean/session.txt region=run
$ go run .
sum:  318 mg
mean: 0.03 mg
```

The program ran, and nothing on the screen says that the numbers are wrong. But the lightest bean has 200 mg, and a mean cannot be smaller than the smallest value.

@fig:f6-03-sum-boxes shows what happened. The line `sum = 0` empties the box at the start of each round. So the box forgets, and in the end it holds only the last bean, 318 mg.

::: figure fig:f6-03-sum-boxes {fig=f6-03-sum-boxes width=1 alt="Two rows of boxes, each with four rounds, below four beans with the masses 200, 293, 386 and 479. In the upper row, emptied once, before the loop, the box sum holds 200, 493, 879 and 1358. In the lower row, emptied in each round, it holds 200, 293, 386 and 479."}
The same four beans, and one line in two places.
:::

How would you catch this without knowing where to look? Run the loop on four beans, for which you know the answer: 1358. The wrong program gives 479. A small case that you have worked by hand is the best test, and Chapter 6, Tests, makes a habit of it.

::: check chk:f6-03-before-inside-after
You want the mean mass of only the heavy beans, those over 350 mg. Which boxes do you need? Say for each line whether it stands before the loop, inside the loop, inside the `if`, or after the loop.
:::

## Be the loop

This activity lets you feel how much work a loop does.

::: lab lab:f6-03-bean-loop (Be the loop) {kind=home kit=kitchen hazard=0 minutes=35 replicates=5 control="the same 60 beans in each run, and one run in which you only count them all without any question" people=none}
*Question.* You treat 60 beans with one question, five times over. Do you get the same count each time?

*Your prediction.* Write down two numbers before you begin: how many of the 60 beans will be longer than your limit, and by how much your largest and your smallest count will differ.

::: safety
Dried beans are small and hard. Keep them away from children under four and from pets, because they can choke on them. Do not eat raw dried beans: they can make you ill. Pick up beans that fall on the floor, since people slip on them.
:::

*You need.* About 60 dried beans of one kind, a ruler with millimetres, a strip of card, a cup, a plate, paper and a pencil. If you have no beans, take buttons or dry pasta.

*Steps.*

1. Count the beans once without any question. Write the number down. This is your control.
2. Measure five beans and choose a limit near the middle, for example \qty{13}{mm}. Mark this length on the strip of card.
3. Write your program on paper: take a bean from the cup, hold it against the mark, make a stroke if it is longer, put it on the plate, go back. Decide now what you do with a bean that is exactly as long as the mark.
4. Draw two boxes, `seen` and `long`. Do the first five beans slowly. After each bean, write the new value into the boxes and cross out the old one.
5. Go on to the last bean, with strokes. Write down `seen` and `long`.
6. Put all beans back into the cup, mix them, and do the whole run four more times.

| Run | seen | long | Beans that you were not sure about |
| --- | --- | --- | --- |
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |

*Analysis.* Is `seen` the same in all runs, and equal to the control? How far apart are the largest and the smallest value of `long`? Compare this distance with the number of beans that you were not sure about.

*What could be wrong.* A stroke is easily forgotten, or made twice, so `seen` may differ. The beans near the limit change sides, because your eye and the angle of the bean are not the same each time.

*Cleaning.* Put the beans back into their bag for the kitchen, or sow them. Nothing has to be thrown away.

*Next.* Choose a limit that no bean is close to, and do it again. Does `long` still change?
:::

In a program the first kind of fault is gone: the machine drops no stroke. The second kind stays, since a balance has its own doubt near the limit, and a third kind is new. If your rule is wrong, all ten thousand beans get the wrong treatment, and they get it in the same way.
