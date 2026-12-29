# plates

The simulation of B1, Chapter 7. A person thins a culture step by step, puts a little on a plate and counts the colonies. If nobody makes a mistake, how much do two such counts differ?

## The model

The flask holds 100 million living cells of *Escherichia coli* K-12, a harmless laboratory strain, in each millilitre.

- **Dilution.** One millilitre goes into nine millilitres of clean water, one millilitre of that into the next nine, and so on. After five tubes the culture is 100,000 times thinner.
- **Plate.** A tenth of a millilitre of a tube goes on a plate. Each cell on the plate makes one colony.
- **Chance.** Each cell has the same chance to be in the volume that the pipette takes, whatever the other cells do. If a tenth of the liquid is taken, each cell goes along with a chance of one tenth.

The program makes 10,000 dilution series, each from a full flask. In each series it puts one plate from tube 4, one from tube 5 and one from tube 6. The mean counts should be 1,000, 100 and 10. The chance of one cell to end on a plate is tiny, so the variance of the counts should be equal to their mean.

With `-pipette` the hand is unsteady. Each volume is then too large or too small by chance, with this standard deviation. For a mean of m and an error of s, as a share, in each of k steps, the variance is m + m²((1 + s²)^k - 1).

## Run

```sh
cd sims
go run ./B1/plates -out B1/plates/out
```

| Flag | Default | Meaning |
| --- | --- | --- |
| `-sample` | 100000000 | the living cells in a millilitre of the flask |
| `-tubes` | 5 | the tube to count from; the one before and the one after are counted too |
| `-plates` | 10000 | the plates from each of the three tubes |
| `-pipette` | 0 | the error of each pipette step, in percent |
| `-seed` | 20270107 | the seed of the random numbers |
| `-out` | none | the folder for the output; with none, the program prints the result |

## Output

- `result.txt`: the mean and the spread for each tube, the first five plates, and a drawing of all counts with signs.
- `plates.csv`: the colonies on the three plates of the first 100 series.
- `counts.csv`: how many plates of tube 5 had each count, and the number that the distribution of Poisson gives.
- `summary.json`: the mean, the variance, the standard deviation, the least and the largest count for each tube.

| Tube | Mean count | Variance | Variance over mean | Standard deviation |
| --- | --- | --- | --- | --- |
| 4 | 999.88 | 986.7 | 0.987 | 31.41 |
| 5 | 99.95 | 100.8 | 1.008 | 10.04 |
| 6 | 10.04 | 10.2 | 1.018 | 3.20 |

The standard deviation is about 3 percent of a count of 1,000, 10 percent of a count of 100 and 32 percent of a count of 10. The first five plates of tube 5 have 99, 106, 123, 113 and 102 colonies. Of all plates of this tube, 96.1 in 100 have from 80 to 120.

## Tests

All limits are 4.5 standard errors. With a new seed, all the checks together go wrong by chance less than once in a thousand times.

- The variance is equal to the mean for means of 1,000, 100 and 10, with four seeds and 20,000 plates each. For a mean of 100 the standard deviation is 10 within 0.25.
- Each count from 80 to 120 comes as often as Poisson says (chi squared, 50,000 plates).
- With a mean of 3, the share of empty plates is e^(-3), 5.0 percent.
- With an unsteady hand the variance follows the formula above, for errors of 3 and 10 percent.
- The draw of the cells has the right mean and variance for 5 cells and for a billion, and no cell gets lost at a pipette step.

## Things to change

- Run it with `-pipette 5`. The mean stays at 100, and the standard deviation grows from 10 to 15.8. A spread that is larger than the root of the mean says that something other than luck is at work.
- Run it with `-sample 3000000`. The mean of tube 5 is now 3, and about 5 of 100 plates have no colony, though the flask holds three million cells in each millilitre.

## What the model leaves out

Two colonies that touch look like one, and on a plate with 1,000 many touch. The program counts them all. Real cells can hang together in pairs, chains or clumps, and then one colony stands for several cells. Some living cells form no colony on the plate that they get. No cell divides or dies between the flask and the plate.
