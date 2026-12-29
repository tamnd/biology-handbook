---
title: When the bootstrap fails
---

Three penguins stand near a hut. A visitor weighs them and lets the bootstrap run, ten thousand rounds. The program prints an interval, and it looks as good as any other. How the three birds got into the notebook, the machine cannot tell you.

The bootstrap lets the sample stand for the colony. So it fails where the sample is a bad picture of the colony. Four cases are worth knowing.

## Few values

Take only three birds. How often will the 95 percent interval hold the true mean? We can find out, because our colony is a table. Draw a sample from it, make the interval, and look whether 5,076 g lies inside. Then do it again, 2,000 times:

```go file=examples/F6/c11cover/main.go region=hits
// hits draws many samples of n birds from the island, and counts
// the intervals that hold the true mean.
func hits(dice *rand.Rand, island []float64, truth float64,
    n, samples int) (int, error) {
    const rounds = 1000
    count := 0
    for range samples {
        sample := make([]float64, n)
        for i := range sample {
            sample[i] = island[dice.IntN(len(island))]
        }
        means, err := bootstrapMeans(dice, sample, rounds)
        if err != nil {
            return 0, err
        }
        if means[25] <= truth && truth <= means[rounds-26] {
            count++
        }
    }
    return count, nil
}
```

The dice are used for two things here. The inner loop draws birds from the colony, as a zoologist does (with putting back, as if the colony were much larger). `bootstrapMeans` draws again from the sample, as the zoologist's computer does.

```text file=examples/F6/c11cover/session.txt region=run
$ go run . penguins-raw.csv
birds  intervals with the true mean, seed 11
    3  1465 of 2000, 73 %
    5  1702 of 2000, 85 %
   10  1810 of 2000, 90 %
   20  1841 of 2000, 92 %
   50  1882 of 2000, 94 %
```

An honest 95 percent interval would hold the true mean in 95 samples of 100. With 50 birds ours comes close. With three birds it does so in 73 of 100, and it says "95 percent" all the same. The left half of @fig:f6-11-failures shows this. Two causes work together. The spread is too small by the factor $\sqrt{(n-1)/n}$, as you saw. And three birds from the middle of the colony tell nothing about the light and the heavy ones. For small samples from a colony like this one, take the interval of F4.

## The largest value

How heavy is the heaviest gentoo penguin of the colony? The heaviest of our ten has 5,800 g. Let the bootstrap say how sure that is. In place of the mean, the loop now takes `slices.Max(resample(dice, masses))`:

```text file=examples/F6/c11largest/session.txt region=run
$ go run .
heaviest of the ten: 5800 g
the same in 6454 resamples of 10000
heavier in 0 of them, seed 11
```

In about 65 of 100 resamples the heaviest bird is the same one. In the others it is a lighter one, and never a heavier one. How could it be? A resample has only birds of the sample. The table of the colony has a bird with 6,300 g, and no number of rounds will bring it into our notebook.

::: figure fig:f6-11-failures {fig=f6-11-failures width=1 alt="Graph a shows the percentage of intervals that hold the true mean against the number of birds, from 3 to 50. The points climb to near a dashed line at 95. Graph b shows the heaviest bird of a resample: a tall bar at 5,800 g, shorter bars to its left, and far to the right a dashed line at 6,300 g, marked the true heaviest."}
Two failures. (a) With few birds the 95 percent interval holds the true mean too seldom (simulated, 2,000 samples for each point). (b) The heaviest bird of 10,000 resamples, simulated, never gets past the heaviest bird of the sample.
:::

::: estimate est:f6-11-largest-again (Why 65 of 100)
A resample misses the heaviest bird with the chance $0.9^{10} = 0.35$, so it contains this bird with the chance 0.65. With a hundred birds it would still be $1 - 0.99^{100} = 0.63$.
:::

Peter Bickel and David Freedman showed for a simple case that the bootstrap does not find the spread of the largest value, however large the sample is [@bickel1981bootstrap; @bickel2008extrema]. The largest value hangs on one bird at the edge.

## One bird, ten times

A student weighs one penguin ten times. The balance shows 4,990, 5,010, 5,000 g and so on. The slice has ten values, the program runs, and out comes an interval that is 10 g wide. It tells how steady the balance is. About the colony it says nothing.

You know this from F4 as [[pseudoreplication]]. The function `resample` treats all values as if each came from its own bird. If you have five nests with four chicks each, draw among the five nests, and let the chicks of a drawn nest come along together (@exr:f6-11-chicks-in-nests).

## A sample that leans

Our visitor took the three birds that stood nearest to the hut. Perhaps the heavy birds are out at sea at that hour. The bootstrap measures how far chance moves a result. It does not measure how far a bad choice moves it.

So ask three questions before you trust such an interval. Are there more than a handful of values? Does the result come from the middle of the sample and not from its edge? Was each value drawn by chance and for itself?

::: check chk:f6-11-million-rounds
A colleague has five birds and lets the program run one million rounds, "to make up for the small sample". What does that change, and what does it not change?
:::
