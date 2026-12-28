# selection-ratio

The simulation of E1, Chapter 5. It follows two clones, of which the first has the relative fitness w.

## The model

In each generation a cell of the first clone leaves w times as many offspring as a cell of the second. The place is full, so both numbers are divided by the same total and the two shares add to 1. The division does not change the ratio of the clones. So the ratio of the first to the second is multiplied by w in each generation, and after t generations it is the ratio at the start times w^t. The model has no chance.

## Run

```sh
cd sims
go run ./E1/selection-ratio -out E1/selection-ratio/out
```

Flags: `-w` (1.05), the fitness for the summary of one line; `-start` (0.01), the share of the first clone at the start; `-generations` (300); and `-out`. With no `-out`, the program prints a summary of one line. The files always hold the same five values of w.

## Output

- `clones.csv`: for the generations 0 to 300, the share of the first clone and the ratio of the first to the second, for w = 0.95, 1, 1.02, 1.05 and 1.2. The columns are `share_w_1.05`, `ratio_w_1.05` and so on. On an axis of powers of ten, each ratio is a straight line.
- `summary.json`: the first generation in which the first clone has more than one half. From a share of 1 percent this is generation 233 for w = 1.02, 95 for w = 1.05 and 26 for w = 1.2.

## Tests

- The steps of the model in fractions of whole numbers, with no rounding: the ratio is multiplied by exactly w in each of 50 generations, for five pairs of w and start. The permitted error is zero. The program itself rounds, and its shares agree with the fractions to 1e-12 of the value.
- After t generations the ratio is the ratio at the start times w^t, to 1e-11 of the value, for 300 generations.
- With w = 1.02 the share tends to 1, with w = 1 it stays, and with w = 0.95 it tends to 0.

There is no chance in the model, so each test makes one run for each case and has no standard error.

## Things to change

- Set `-w 1.01`. A small advantage also wins, but it needs about twice as long as 1.02.
- Set `-start 0.0001`. The first clone starts later to be visible, but the ratio grows at the same rate.

## What the model leaves out

It has no mutation, so a clone never changes. It has no chance, so a clone with one cell is never lost by accident. The fitness w stays the same when a clone becomes common, and the clones do not help or harm each other.
