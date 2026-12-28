# drift-beads

The simulation of E1, Chapter 7. It shows genetic drift: how the share of a variant changes by chance when no variant is better.

## The model

A bag holds n beads, the n copies of a gene. Some beads are red: they are the neutral variant. To make the next generation, draw a bead at random, note its colour, put it back, and do this n times. The program uses the package `lib/wf` with no selection.

Two results are exact. The chance that the variant becomes fixed is its share at the start. The chance that two copies differ, 2p(1 - p) for two draws with replacement, has a mean that is multiplied by 1 - 1/n in each generation.

## Run

```sh
cd sims
go run ./E1/drift-beads -out E1/drift-beads/out
```

Flags: `-small` (20) and `-large` (1000), the number of copies in the two populations; `-start` (0.2), the share at the start; `-paths` (20) for each population; `-generations` (100); `-runs` (10000), the runs behind the share that is fixed and the mean variety; `-seed`; and `-out`. With no `-out`, the program prints a summary of one line.

## Output

- `paths.csv`: the share of the variant in the generations 0 to 100. The columns `small_1` to `small_20` are populations of 20 copies, and `large_1` to `large_20` are populations of 1,000 copies.
- `variety.csv`: for the small population, the mean chance that two copies differ, its standard error, and the exact value, in the generations 0 to 60.
- `summary.json`: the variant was fixed in 20.7 percent of 10,000 small populations. The standard error is 0.4 percent, so this fits 20 percent. Of the 20 small paths, 2 are fixed and 18 are lost by generation 100. Of the 20 large paths, all have both variants left. About 4 fixed paths of 20 are expected, and 2 or fewer come in about one set of 20 in five.

## Tests

- The variant is fixed in 20 percent of 20,000 runs, for 10, 20 and 50 copies. The result may be off by 4 standard errors, 1.13 percent.
- One generation multiplies the variety by 1 - 1/n, for each number of copies from 1 to 19 of 20, with 40,000 runs each and a limit of 4 standard errors, at most 0.0028.
- The fall goes on at this rate for 40 generations, for 10 and 50 copies, with 20,000 runs and the same kind of limit.
- After 20 generations the spread of the share fits the exact value within 10 percent, for 20 and 1,000 copies, with 2,000 runs.

## Things to change

- Set `-large 100`. Some of the large populations now lose the variant too.
- Set `-start 0.5`. The variant is fixed in one half of the runs.

## What the model leaves out

It has no selection, no mutation and no migration. The number of copies stays the same, and the generations do not overlap. A real population has fewer parents than members, so it drifts faster than a bag with one bead for each copy.
