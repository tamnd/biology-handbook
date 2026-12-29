# trade

The simulation of F5, Chapter 14. Cells divide and die. Can the counts of colonies tell how fast they do each of the two?

## The model

Each cell divides at the rate b and dies at the rate d. The program plays each division and each death as one event, with the method of Gillespie in `lib/ssa` and the reactions in `lib/kinetics`. It makes counts of colonies with known rates and then tries to find the rates again from the counts. The mean of many colonies from n0 cells is

    mean = n0 exp((b - d) t)

It holds the difference b - d and nothing else. So a pair with more divisions and more deaths fits the means as well as the true pair does: one rate can be traded for the other, and the fit has a long flat valley. The variance between the colonies is

    variance = n0 (b + d) E (E - 1)/(b - d), with E = exp((b - d) t)

It holds the sum b + d too. With the difference and the sum, both rates are known.

The program fits in two steps. The difference comes from the means by least squares, where each mean counts with its standard error. Then the variance of each day gives a value of the sum, and the program takes the mean of these five values. The colonies of each day are new ones, so the days are independent.

The numbers are made up and belong to no species: b = 0.5 and d = 0.3 for each day, 10 cells in each colony at the start, and 200 colonies on each of the days 2, 4, 6, 8 and 10. One seed gives one result.

## Run

```sh
cd sims
go run ./F5/trade -out F5/trade/out
```

Flags: `-b` (0.5), `-d` (0.3), `-start` (10), `-colonies` (200, on each day), `-days` (10, the last day), `-seed` (1) and `-out`. With no `-out`, the program prints one line.

## Output

- `days.csv`: the mean and the variance of the counts of each day, beside the fit and the exact values, and the sum of the rates from the variance of this day.
- `pairs.csv`: the mean and the spread of three pairs of rates with the difference 0.2: (0.2, 0), (0.5, 0.3) and (1.2, 1.0). Each pair has its own colonies.
- `colonies.csv`: the cells of each colony of these three pairs on the last day.
- `valley.csv`: the misfit of 41 x 41 pairs of rates, with the means and with the variances added.
- `summary.json`: the main numbers.

The means give b - d = 0.198 with a standard error of 0.003. The variances give b + d = 0.79 with a standard error of 0.04. So b = 0.49 and d = 0.30, each with a standard error of 0.02. The three pairs all have the misfit 4.21 with the means. With the variances added, the misfits are 253, 8.4 and 1,417. On day 10 the exact mean of all three is 73.9 cells, and the exact spreads are 21.7, 43.5 and 72.1.

## Tests

The first and the third test have no chance in them. The other two have fixed seeds and a limit of 4 standard errors.

- With exact means, 101 pairs of rates with the true difference have the misfit 0, for deaths from 0 to 10 each day. A difference that is wrong by 0.01 has a misfit above zero. The variances give the true sum.
- Over 60 experiments the errors of the difference and of the sum are zero on average. They are as large as the standard errors that the program states, within 37 and 45 percent.
- Worked by hand: after 10 days the mean is 10 e² = 73.89 and the variance is 1888.4. With b = 0.2 and no deaths the variance is a quarter of this.
- The share of 8,000 colonies that die out is the exact one, 56.5 percent from 1 cell and 31.9 percent from 2 cells.

## Things to change

- Run `-colonies 20`. The standard error of the sum grows from 0.04 to 0.09, and the program finds b = 0.46 and d = 0.25.
- Run `-colonies 20000`. It finds b = 0.500 and d = 0.300.
- Run `-b 0.2 -d 0`. The means grow as before, and the variances give b + d = 0.194. So the program finds that there are almost no deaths.

## What the model leaves out

Each count is exact. Real counts have errors, and these errors add to the variance. The sum of the rates then comes out too large. All cells have the same two rates, and a cell can divide again at once after a division. Real cells need time between two divisions, and this makes the variance smaller. A colony has no limit. When the colonies differ for some other reason, the variance no longer tells the sum of the rates.
