# beads

The simulation of L5, Chapter 13. A jar holds beads that you cannot count one by one, as a pond holds newts. Two handfuls are enough for an estimate. How good is it, and when does it go wrong?

## The model

A jar holds N white beads. You take M of them, mark them red, put them back and mix. Then you take a second handful of C beads and count the red ones, R. The Chapman estimate of N is (M + 1)(C + 1)/(R + 1) - 1. The beads of the second handful do not go back one at a time, so the chance of each R is the hypergeometric distribution.

The program takes the second handful many times. Beside this it works out, with no chance, the probability of each R, the exact mean of the estimate, and the range of N that fits with one count R. A number N is in the range when a count as low as R, and a count as high as R, each have a chance of more than 2.5 percent.

The mean of the estimate over all second handfuls is exactly N when M + C is at least N. When it is less, the second handful can miss all the red beads, and the mean falls below N by (N + 1) times the chance that a handful of C + 1 beads from N + 1 beads has no red one.

## Run

```sh
cd sims
go run ./L5/beads -out L5/beads/out
```

Flags: `-n` (200), the true number of beads; `-marked` (50); `-second` (50); `-lost` (0), the share of the marks that fall off before the second handful; `-runs` (10000), the number of second handfuls; `-seed` (20270101); and `-out`. With no `-out`, the program prints a summary of one line.

## Output

- `handfuls.csv`: the first 20 second handfuls, each with its count of red beads, its estimate and its range.
- `distribution.csv`: for each count, the estimate, the exact chance and the share in the 10,000 handfuls.
- `means.csv`: the exact mean and the standard deviation of the estimate for eleven pairs of handfuls, in jars of 200 and of 10 beads.
- `ranges.csv`: the estimate and the range for each count from 0 to 50, with 50 marked beads and a handful of 50.
- `summary.json`: the main numbers.

For 200 beads, 50 of them marked, and a second handful of 50, the mean of 10,000 estimates is 199.7, with a standard deviation of 44.5. The exact mean is 200. The most likely count is 12 red beads: the estimate is then 199 and the range goes from 141 to 364.

| Marked and second handful, of 200 beads | Chance of no red bead | Exact mean | Standard deviation |
| --- | --- | --- | --- |
| 10 and 10 | 59 percent | 93.5 | 32.3 |
| 20 and 20 | 11 percent | 182.6 | 101.3 |
| 50 and 50 | 4 in 100 million | 200.0 | 44.5 |
| 100 and 100 | 1 in 10^59 | 200 exactly | 14.2 |

## Tests

- The exact mean is a fraction with no rounding. The test takes all 10,415 jars with 1 to 30 beads, every M and every C. The mean is N in the 5,455 jars where M + C is at least N, and below N, by the amount of the formula above, in the other 4,960.
- The chances of all counts add up to exactly 1.
- The mean of 40,000 handfuls agrees with the exact mean for three jars. It may be off by 4 exact standard errors, which is 0.9 for the jar of 200 beads with 50 and 50. With a new seed, a correct program would fail one of the comparisons about once in 5,000 times.
- The range holds the true number with a chance of at least 95 percent for each true number from 50 to 600. The least chance is 95.16 percent. The test adds up exact chances.
- When a mark falls off with the chance q, the mean count is CM(1 - q)/N, within 4 standard errors of 20,000 handfuls.

## Things to change

- Run it with `-marked 10 -second 10`. The mean of the estimates falls to about 93, less than half of the truth. More than half of the handfuls have no red bead, and the estimate is then 120, the greatest that these handfuls can give.
- Run it with `-lost 0.2`. One mark in five falls off, and the mean estimate goes up to about 250. The handfuls give no sign of this.
- Run it with `-marked 100 -second 100`. The standard deviation falls from 44.5 to 14.2: twice the work makes the estimate three times as exact.

## What the model leaves out

The jar is closed: no bead is born, dies, comes or goes between the two handfuls. In the field animals do all four. Each bead has the same chance to be in the second handful. A real animal can learn to stay away from a trap, or to come back for the food in it, and then the estimate is too high or too low. The beads mix fully, and marked animals may stay near the place where they were let go. A mark must also not harm the animal or make it easier for a hunter to see. A bead has no such trouble.
