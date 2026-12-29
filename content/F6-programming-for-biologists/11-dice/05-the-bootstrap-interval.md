---
title: The bootstrap interval
---

Ten penguins stood on the balance, and their mean mass is 4,975 g. The boat has left. How far may this number lie from the mean of the whole colony?

If you could go back a thousand times and weigh ten new birds each time, you would see it at once: a thousand means, and their spread. You cannot go back. All that you have is ten numbers in a notebook.

In 1979 Bradley Efron gave a method for this case a name, the bootstrap [@efron1979bootstrap]. The name comes from people in a saying who pull themselves up by the straps of their own boots. The idea is this. Your ten birds are the best picture of the colony that you have. So let them stand for the colony, and draw your new samples from them.

::: definition def:f6-11-bootstrap (Bootstrap)
The **bootstrap** finds out from the sample itself how sure a result is. It draws many new samples from the sample, with putting back, each with as many values as the sample has. It works out the result for each of them and looks at how the results spread. One such new sample is called a resample.
:::

::: algorithm alg:f6-11-bootstrap-interval (The 95 percent bootstrap interval of a mean)
1. Take the sample with its $n$ values.
2. Draw $n$ values from it with putting back, and work out their mean.
3. Do step 2 again and again, 10,000 times, and keep each mean.
4. Sort the 10,000 means.
5. Leave out the 250 smallest and the 250 largest. The interval goes from the smallest to the largest of those that remain, and holds 95 percent of the means.
:::

`resample` comes from the last section and `mean` from Chapter 5. What is new is a loop around them:

```go file=examples/F6/c11bootstrap/main.go region=means
// bootstrapMeans gives the means of many resamples, in order.
func bootstrapMeans(dice *rand.Rand, xs []float64,
    rounds int) ([]float64, error) {
    var means []float64
    for range rounds {
        m, err := mean(resample(dice, xs))
        if err != nil {
            return nil, err
        }
        means = append(means, m)
    }
    slices.Sort(means)
    return means, nil
}
```

```go file=examples/F6/c11bootstrap/main.go region=interval
const seed, rounds = 11, 10000
dice := rand.New(rand.NewPCG(seed, 1))
means, err := bootstrapMeans(dice, sample, rounds)
if err != nil {
    log.Fatal(err)
}
// Leave out the 250 smallest and the 250 largest means.
low, high := means[250], means[rounds-251]
fmt.Printf("from %.1f to %.1f g, seed %d\n", low, high, seed)
```

The sorted slice has the indexes 0 to 9,999. The 250 smallest means stand at 0 to 249, so the first that stays has the index 250. The last that stays has the index $10000 - 251 = 9749$.

```text file=examples/F6/c11bootstrap/session.txt region=run
$ go run .
from 4660.0 to 5295.0 g, seed 11
standard deviation of the means: 161.4 g
```

So our ten birds say: 4,975 g, with a 95 percent interval from 4,660 g to 5,295 g. @fig:f6-11-bootstrap-means shows all 10,000 means.

::: figure fig:f6-11-bootstrap-means {fig=f6-11-bootstrap-means width=1 alt="A histogram of 10,000 means. The bars from 4,660 to 5,295 are dark, with a bracket marked 95 percent of the means. A solid line at 4,975 is marked our ten birds, and a dashed line at 5,076 is marked all 123 birds."}
The means of 10,000 resamples, simulated with the seed 11. The dark bars lie in the interval, and about 250 means lie on each side of it. The dashed line is the answer that a real study never sees.
:::

This time we can look behind the curtain, because our colony is a table. The mean of all 123 gentoo penguins is 5,076 g, and the interval holds it.

What does F4 give for the same ten birds? The standard deviation with the divisor $n - 1$ is 532 g, the [[standard-error]] is $532 / \sqrt{10} = 168$ g, and with the factor 2.262 for ten values the [[confidence-interval]] goes from 4,594 g to 5,356 g. The interval of F4 is a little wider, and for ten birds it is the better one. The next section says why.

Why use the bootstrap, then? Because it asks for no formula. For the mean, F4 has one. For the median or for the ratio of two means a formula is hard to find or needs assumptions, and the program needs one changed line (@exr:f6-11-median-interval).

## Why the spread is right

The second line of the output gives the standard deviation of the 10,000 means. No dice are needed to know what it must be near. For three values you can write down all resamples.

::: example ex:f6-11-all-resamples (All 27 resamples of three leaves)
Three leaves have the lengths 1, 2 and 6, in cm (made-up numbers). Their mean is 3. The squared distances from it are 4, 1 and 9, with the mean $\frac{14}{3}$.

For a resample you draw three times, and each time there are three leaves to draw. That makes $3 \times 3 \times 3 = 27$ resamples, from 1, 1, 1 with the mean 1 to 6, 6, 6 with the mean 6.

Work out all 27 means, or let a program do it (@exr:f6-11-all-27). Their mean is 3 again, and their variance is $\frac{14}{9}$. That is the $\frac{14}{3}$ from above, divided by 3.
:::

The same holds for each sample.

::: proposition prop:f6-11-bootstrap-variance (Mean and variance of the bootstrap mean)
Let $x_1, \dots, x_n$ be $n \ge 1$ numbers with the mean $m$, and let
$$s^2 = \frac{1}{n} \sum_{i=1}^{n} (x_i - m)^2 .$$
Draw $n$ values from them with putting back, so that the draws are independent and each $x_i$ has the same chance $\frac{1}{n}$ in each draw. Then the mean of the drawn values has the expected value $m$ and the variance $\frac{s^2}{n}$.
:::

::: proof
Look at one draw first. It gives each $x_i$ with the chance $\frac{1}{n}$. So its expected value is $\frac{1}{n}(x_1 + \dots + x_n) = m$. Its variance is the mean of the squared distances from $m$, and that is $s^2$.

Now take the sum of $n$ draws. Expected values add up, so the sum has the expected value $n m$. The draws are independent, so their variances add up too, and the sum has the variance $n s^2$.

The mean is the sum divided by $n$. This divides the expected value by $n$, which gives $m$. It divides the variance by $n^2$, which gives $\frac{n s^2}{n^2} = \frac{s^2}{n}$.
:::

For our ten birds $s^2 = 255125$. Divided by 10 that is 25,512.5, and the root is 159.7 g. The program found 161.4 g with its dice. So the program has passed a test with a known answer.

::: simulation sim:f6-11-bootstrap (Ten penguins, ten thousand resamples) {sim=bootstrap}
The program `bootstrap` takes the masses of ten gentoo penguins [@gorman2014; @horst2020]. Their mean is 4,975 g. It draws ten values from the ten, with putting back, and works out the mean. It does this 10,000 times. The means have a variance of \qty{25407}{g^2}. @prop:f6-11-bootstrap-variance gives the exact value with no dice: the variance of the sample with the divisor $n$, divided by $n$. That is one tenth of \qty{255125}{g^2}, or \qty{25512.5}{g^2}. The standard deviation of the means is 159.4 g, and the exact value is 159.7 g. Of all the means, 95 in 100 lie from 4,665 to 5,290 g. The program writes the means to `sims/F6/bootstrap/out/`.

*What it leaves out.* The program takes the ten birds as a fair picture of the colony. If only the tame ones came to the scales, all resamples have the same fault. Ten values are also few, and the interval comes out a little too narrow.

*What to change.* In the folder `sims`, run `go run ./F6/bootstrap -rounds 100000`. Ten times as many resamples give a standard deviation of 159.9 g. It has not become ten times smaller, because no new penguin has come. Then run it with `-what largest`, which keeps the largest mass of each resample and not the mean. Before you look, say if a resample can ever give more than 5,800 g, the heaviest bird of the ten.
:::

The proposition also shows a small fault of the method. The formula of F4 divides by $n - 1$ where $s^2$ divides by $n$. For ten birds the bootstrap spread is therefore too small by about 5 percent. For a hundred birds it is half a percent.

## Other dice, other rounds

How much of the interval is the work of the seed? Change 11 to 12:

```text file=examples/F6/c11bootstrap/session.txt region=other
$ go run .
from 4670.0 to 5285.0 g, seed 12
standard deviation of the means: 159.3 g
```

Both ends moved by 10 g, and the interval is 635 g wide. With only 100 rounds, and the seed 11 again, the ends are less steady: they move by 45 g and 20 g, to 4,705 g and 5,275 g.

More rounds calm the dice. They do not calm the penguins. After a million rounds it would still be ten birds. For a narrower interval, weigh more of them.

Do not mix this up with the [[permutation-test]] of F4. That one shuffles the labels of two groups and asks what chance could do if the treatment did nothing. The bootstrap asks how far a result would move with other animals.

::: check chk:f6-11-what-spreads
The ten masses spread from 4,200 g to 5,800 g, and the interval goes only from 4,660 g to 5,295 g. A friend says that the interval must be wrong, because eight of the ten birds lie outside it. What do you answer?
:::

