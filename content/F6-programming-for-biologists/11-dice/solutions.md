---
title: Solutions
---

## Are you ready?

::: answer chk:f6-11-ready
1. It is 6, the rest of the division: $38 - 2 \times 16 = 6$.
2. The last value has the index 9. `masses[:4]` holds the first four values, with the indexes 0 to 3.
3. The message is printed and the test counts as failed. The rest of the test function still runs.
4. It speaks about the method. Of 100 intervals that are made in this way from 100 samples, about 95 hold the true mean.
:::

## Check yourself

::: answer chk:f6-11-even-odd
The numbers are odd and even in strict turn: 7, 6, 1, 8, 11, 10 and so on. This coin shows tails, heads, tails, heads. The right share of heads is not enough. The order must pass for chance too.
:::

::: answer chk:f6-11-one-throw-more
Her pods are different. The die used up the first step of the walk, so all her peas move up by one place. The seed fixes the result only together with the program.
:::

::: answer chk:f6-11-red-test
Perhaps the seed is new in each run, for example taken from the clock. And perhaps the limits are too narrow. The friend should fix the seed and use limits of four standard deviations. A test that is run again until it passes tests nothing.
:::

::: answer chk:f6-11-which-way
(a) Without putting back: a plant cannot stand at the window twice. (b) With putting back: a die can show the same face again. (c) Without: shuffle the nine frogs, the first three get the new food and the next three the old one.
:::

::: answer chk:f6-11-what-spreads
The interval speaks about the mean of the colony and not about single birds. Means of ten birds lie much closer together than birds do, because light and heavy ones balance out.
:::

::: answer chk:f6-11-million-rounds
The ends of the interval now hardly change from seed to seed. The interval does not get narrower, and it does not hold the true mean more often. There are still only five birds in it.
:::

::: answer chk:f6-11-funnel
By about 1.5 percentage points. A hundred times as many peas make the share ten times steadier.
:::

## Recall

::: answer chk:f6-11-recall
1. `copy` puts the values into a second slice. After `again := xs` both names stand for the same values, and a change in one shows in the other.
2. Otherwise you may take whatever the program prints for the right answer.
3. Leave the bird out of the mean, count it, and say so. An empty cell is not the mass 0.
4. It becomes half as large, because the root of 4 is 2.
5. A random sample chooses which individuals you study, and lets you speak about the population. Random assignment deals the treatments out to them, and makes the comparison fair.
:::

## Problems

::: answer exr:f6-11-another-ring
1\. 13, 4, 7, 6. 2\. After 1 come 7 and 15, and then 15 for ever.
:::

::: solution exr:f6-11-another-ring
$5 \times 2 + 3 = 13$. $5 \times 13 + 3 = 68$, and $68 - 64 = 4$. $5 \times 4 + 3 = 23$, and $23 - 16 = 7$. After 7 comes 6, as before. It is the same ring, entered at another place.

With 4 in place of 5: $4 \times 1 + 3 = 7$, then $31 - 16 = 15$, then $63 - 48 = 15$. The walk stands still. A small change of the rule makes a useless generator, so take one that many people have tested.
:::

::: answer exr:f6-11-mean-of-the-die
1\. 3.5. 2\. The `+ 1` is missing.
:::

::: solution exr:f6-11-mean-of-the-die
The mean of 1 to 6 is $21 / 6 = 3.5$. The mean of 0 to 5 is $15 / 6 = 2.5$. So the line has `dice.IntN(6)` where `dice.IntN(6) + 1` is right. The program runs without a message, and only the comparison with your own sum shows the fault.
:::

::: answer exr:f6-11-two-equal-groups
Both generators start with the same seed, so both groups have the same ten heights. Make one generator and draw both groups from it, one after the other.
:::

::: solution exr:f6-11-two-equal-groups
The two groups are one group written down twice, and their difference is 0 for each seed. With one generator, the second group goes on where the first one stopped. A difference that is exactly 0 each time is a warning, like the means that did not move in @sec:samples-from-a-list.
:::

::: answer exr:f6-11-mix-the-pots
1\. With the seed 42, the pots 2, 3, 7 and 1 get light. 2\. Then you choose the groups, and chance does not.
:::

::: solution exr:f6-11-mix-the-pots
Make a slice with the numbers 1 to 8, shuffle it, and print `pots[:4]` and `pots[4:]`:

```text file=examples/F6/c11sol1/session.txt region=run
$ go run .
light: [2 3 7 1]
dark:  [6 8 5 4]
seed 42
```

If you try seeds until the groups please you, your own idea of "nicely" decides which plant goes where. The [[random-assignment]] was meant to prevent that. If height matters, make pairs of equal height and let the dice decide within each pair.
:::

::: answer exr:f6-11-small-test
The fault gets through nearly always with 80 peas, in about one run of twelve with 800, and never with 8,000.
:::

::: solution exr:f6-11-small-test
The standard deviation is $\sqrt{n \times \frac{3}{16}}$. For 80 peas it is 3.87, so the test allows 5 to 35. For 800 peas it is 12.2, and the test allows 152 to 248. For 8,000 it allows 1,845 to 2,155.

```text file=examples/F6/c11sol5/session.txt region=run
$ go run .
peas   faulty function passes, seed 11
  80    984 of 1000
 800     82 of 1000
8000      0 of 1000
```

With 80 peas the wrong program gives about 27, and that lies inside. The test is green and worth nothing. With 800 peas the wrong count is about 267, near the limit, and chance brings it inside now and then.
:::

::: answer exr:f6-11-weldons-patience
About 184,000 dice, or 15,300 throws of twelve. That takes more than 42 hours.
:::

::: solution exr:f6-11-weldons-patience
The difference is 0.0044. One die has the standard deviation $\sqrt{\frac{1}{3} \times \frac{2}{3}} = 0.471$, and the share among $n$ dice has $0.471 / \sqrt{n}$. Four of these shall be 0.0044. So $\sqrt{n} = 4 \times 0.471 / 0.0044 = 428$ and $n$ is about 184,000. Divide by 12 to get 15,300 throws, which take 153,000 seconds. With 120 dice you can only find a die that is far from fair.
:::

::: answer exr:f6-11-median-interval
From 4,525 g to 5,425 g, around the median 4,975 g. The interval is 900 g wide, and that of the mean is 635 g wide.
:::

::: solution exr:f6-11-median-interval
Write a function `median` that sorts a copy of the values and takes the middle, or the mean of the two in the middle. Then only one line of the loop changes, `median` in place of `mean`.

It is chance that the median of these ten birds equals their mean. The median of a resample is always one of the ten masses or the middle between two of them, so there are few possible values.
:::

::: answer exr:f6-11-all-27
The mean is 3 and the variance is 1.5556, which is $\frac{14}{9}$. 1\. No. 2\. $10^{10}$, too many to write down.
:::

::: solution exr:f6-11-all-27
Each loop runs over the three leaves, and the inner line works out `(a+b+c)/3`.

Nothing is left to chance here, so there is no seed. @prop:f6-11-bootstrap-variance says the same. For ten birds there are ten choices in each of ten draws. The dice take 10,000 of these resamples as a sample, and that is enough to see the spread.
:::

::: answer exr:f6-11-sprouted-seeds
1\. From 0.70 to 1.00 for 17 of 20, and from 1.00 to 1.00 for 20 of 20. 2\. It says that each seed will sprout, and 20 seeds cannot prove that.
:::

::: solution exr:f6-11-sprouted-seeds
```text file=examples/F6/c11sol4/session.txt region=run
$ go run .
17 of 20: from 0.70 to 1.00, seed 11
20 of 20: from 1.00 to 1.00, seed 11
```

On the second tray all values are 1, so each resample has the mean 1. But if only 9 of 10 seeds of this kind sprout, a tray of 20 is still full with the chance $0.9^{20} = 0.12$. The sample has no picture of the seeds that fail, and the bootstrap cannot invent one.
:::

::: answer exr:f6-11-read-the-cover
1\. With 3 birds, in 27 of 100 samples. 2\. About 0.49 percentage points. 3\. It could be chance.
:::

::: solution exr:f6-11-read-the-cover
With 3 birds, $2000 - 1465 = 535$ intervals miss the true mean. That is 27 in 100, where 5 in 100 were promised.

The standard deviation of the share is $\sqrt{0.95 \times 0.05 / 2000} = 0.0049$. With 50 birds, 1,882 of 2,000 intervals hold the mean, which is 94.1 percent. That is 0.9 below 95, or 1.8 standard deviations. Chance does this now and then. More samples would tell: with 20,000 of them the standard deviation is 0.15 percentage points.
:::

::: answer exr:f6-11-three-whales
Three values are too few for this interval, more rounds do not make it more precise, and the greatest length of a species cannot come from a bootstrap.
:::

::: solution exr:f6-11-three-whales
With three animals the interval misses the true mean far more often than it promises. A million rounds make the ends steady and tell nothing new about the whales. The greatest length in any resample is the greatest of the three. The data support this: "The longest of the three whales that we measured had 13.0 m, and three animals are too few to give a mean for the population."
:::

::: answer exr:f6-11-with-plant-food
The fed shoots are 10.9 mm taller on average, with an interval from 2.1 to 19.5 mm. Draw eight values from each group for itself. With eight plants in a group the interval promises a little too much.
:::

::: hint exr:f6-11-with-plant-food
Draw two resamples in each round, one from the fed shoots and one from the plain ones, and keep the difference of their means. Never mix the groups: that is the game of the [[permutation-test]].

```text file=examples/F6/c11sol6/session.txt region=run
$ go run .
difference 10.9 mm, from 2.1 to 19.5 mm, seed 11
```
:::

::: answer exr:f6-11-chicks-in-nests
With single chicks: from 391.7 to 412.1 g. With whole nests: from 383.3 to 423.2 g, about twice as wide. The second one is honest. Chicks of one nest are alike, so there are five independent values and not twenty. Even so, five nests are few.
:::

::: hint exr:f6-11-chicks-in-nests
Give each nest a structure with a slice of masses, as in Chapter 5. Draw the index of a nest five times with putting back, and add all chicks of the nest to the resample.

```text file=examples/F6/c11sol7/session.txt region=run
$ go run .
seed 11
chicks drawn: 391.7 to 412.1 g
nests drawn:  383.3 to 423.2 g
```
:::

::: answer exr:f6-11-orders-and-seeds
There are $25! = 1.55 \times 10^{25}$ orders and $2^{64} = 1.84 \times 10^{19}$ seeds. So at most one order in about 840,000 can come out. For the experiment it does not matter.
:::

::: hint exr:f6-11-orders-and-seeds
For the first place there are 25 pots, for the second 24, and so on. Each seed gives one order. A fair experiment needs that each pot has the same chance of light, and that nobody chose. Ask whether a missing order could favour one of the pots.
:::

::: answer exr:f6-11-middle-square
1\. 44, 93, 64, 9, 8, 6, 3, 0. 2\. 24 gives 57, and 57 gives 24 again. 3\. 62 of the 100 starts end at 0.
:::

::: hint exr:f6-11-middle-square
`number * number / 10 % 100` cuts off the last digit and keeps the next two. A hundred steps are enough for each start, because there are only 100 numbers.

```text file=examples/F6/c11sol8/session.txt region=run
$ go run .
44 93 64 9 8 6 3 0
62 of 100 starts end at 0
```
:::
