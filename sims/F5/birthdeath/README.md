# birthdeath

The simulation of F5, Chapter 12. All cells have the same rates. Why do they not have the same number of molecules?

## The model

    nothing -> molecule    at the rate k
    molecule -> nothing    at the rate g n

The mean number n follows dn/dt = k - g n and comes to rest at k/g. The program does not use this equation. In each cell it plays each making and each loss as one event, at a time that chance decides, with the exact method of Gillespie (1977, doi:10.1021/j100540a008) in `lib/ssa`. The reactions are in `lib/kinetics`. At rest the numbers have a Poisson distribution, so the mean and the variance are both k/g.

The numbers are made up and belong to no gene: k = 1 molecule each minute and g = 0.1 for each minute, so a molecule lives for 10 minutes on average and k/g is 10. One seed gives one result.

## Run

```sh
cd sims
go run ./F5/birthdeath -out F5/birthdeath/out
```

Flags: `-k` (1), `-g` (0.1), `-start` (0), `-cells` (10000), `-minutes` (100), `-seed` (1) and `-out`. With no `-out`, the program prints one line.

## Output

- `events.csv`: the first 20 events of one cell, with the waiting time, the number before and after, and the two rates.
- `paths.csv`: 20 cells in time, beside the exact mean.
- `moments.csv`: the mean and the variance of all cells in time, beside the exact values.
- `counts.csv`: how many cells have n molecules at the end, and how many the Poisson distribution expects.
- `summary.json`: the main numbers.

After 100 minutes the 10,000 cells have a mean of 9.97 molecules and a variance of 9.77. The exact value of both is 10. The standard error of the mean is 0.03. The cells have from 0 to 24 molecules, and the spread is 31 percent of the mean.

## Tests

The seeds are fixed. The limit is 4 standard errors, unless a line says something else.

- At rest the mean and the variance are both k/g, for k/g = 0.5, 10 and 20 with 8,000 cells each.
- Over 100 seeds with 200 cells each, the errors of the mean and of the variance are zero on average.
- On the way to rest, from a start of 30 molecules, 20,000 cells have the exact mean and variance at three times.
- Worked by hand: with the mean 2, the chance of 0 molecules is 0.1353 and that of 3 molecules is 0.1804.
- In the list of events each number follows from the one before, and the waiting times add up to the time.

## Things to change

- Run `-k 100 -cells 1000`. The mean goes up to 999, and the spread falls to 3 percent of it.
- Run `-k 0.2`. The mean is 1.99 molecules, and the spread is 72 percent of it.
- Run `-k 10 -g 1 -minutes 10`. Both rates are ten times as large, and the mean and the variance stay at 10. Only the time is ten times as short.
- Run `-seed 2`. The mean is 10.01 and the variance 10.02.

## What the model leaves out

A real gene is often made in bursts: it is on for a time and then off. Then the variance is larger than the mean. Real cells grow, divide and share their molecules between two daughters, and they differ in size. Here all cells are alike, no molecule acts back on its own making, and there is one kind of molecule only.
