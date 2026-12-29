# carbon

The simulation of M2, Chapter 6. An acetyl group with one labelled carbon goes into the citric acid cycle. In which turn does the label leave as carbon dioxide?

## The model

The acetyl group has two carbons, the carbonyl carbon and the methyl carbon. It joins oxaloacetate, which has four carbons in a chain. The program numbers these places 1 to 4: the carboxyl group beside the keto group, the keto carbon, the CH2 group, and the other carboxyl group. In each turn:

1. The carbons of the places 1 and 4 leave as carbon dioxide. They come from the old oxaloacetate, never from the new acetyl group.
2. The four other carbons are succinate, in the order old place 3, old place 2, methyl, carbonyl.
3. Succinate is symmetric, so the next enzyme can take it either way round. The next oxaloacetate has this order or the opposite one, each with chance one half.

Only the first acetyl group has a label. The program calculates the shares exactly, as fractions, and then it follows single molecules and throws a coin for each in each turn.

The result follows from the three rules. The carbonyl carbon is at an end after its first turn, so it leaves in the second. The methyl carbon is in the middle after its first turn. After the second turn it is in the middle or at an end, with equal chance. From the third turn on, half of what is left leaves in each turn: (1/2)^(n-2) is left after n turns.

## Run

```sh
cd sims
go run ./M2/carbon -out M2/carbon/out
```

Flags: `-turns` (8); `-turned` (1/2), the chance that succinate is read the other way round; `-leave` (0), the share of oxaloacetate that leaves for other paths at the end of each turn, with an equal amount that comes in without label; `-molecules` (10000) for each of the two labels; `-seed` (20270101) and `-out`. Shares can be written as `1/10` or `0.1`.

## Output

The program prints one row for each turn, with the exact share and the share among the single molecules, for both labels.

- `shares.csv`: the same, with the places of the methyl label (in the middle, at the ends) and the label that has left as carbon dioxide or by other paths.
- `summary.json`: the settings and the main results.

With the default settings the label that is left in the cycle is:

| Turn | Carbonyl carbon, exact | Methyl carbon, exact | Methyl carbon, 10,000 molecules |
| --- | --- | --- | --- |
| 0 | 100% | 100% | 100.00% |
| 1 | 100% | 100% | 100.00% |
| 2 | 0 | 100% | 100.00% |
| 3 | 0 | 1/2 = 50.00% | 50.10% |
| 4 | 0 | 1/4 = 25.00% | 24.47% |
| 5 | 0 | 1/8 = 12.50% | 12.05% |
| 6 | 0 | 1/16 = 6.25% | 6.08% |
| 7 | 0 | 1/32 = 3.13% | 2.97% |
| 8 | 0 | 1/64 = 1.56% | 1.53% |

## Tests

- In each turn six carbons go in, two leave, and the four others fill the four places once each. The two ways to read succinate are mirror images.
- For 40 turns the shares are equal, as fractions, to the statement of the chapter: the carbonyl label is 1 after the first turn and 0 after the second; the methyl label is 1 up to the second turn and then (1/2)^(n-2).
- A list of all 1,024 rows of ten coins gives the same shares.
- The label in the cycle, in the carbon dioxide and on other paths adds up to 1 after each turn. With a share x that leaves in each turn, what is left is (1 - x)^n of the closed cycle.
- When succinate is never turned, the whole methyl label leaves in the third turn.
- The single molecules agree with the exact shares: 200 seeds with 2,000 molecules each, with the mean and the spread of the binomial distribution within 5 standard deviations. The chance of a false alarm is below 1 in 10,000.

## Things to change

- Run `-turned 0`. Succinate is read in one way only, as if an enzyme could tell its ends apart. The methyl label is whole for two turns and gone after the third. So the halving is the mark of a symmetric molecule.
- Run `-leave 1/10`. Say first what is left of the carbonyl label after one turn.
- Run `-molecules 20`, with some other seeds. How far from the exact shares can 20 molecules be?

## What the model leaves out

A real mitochondrion holds many molecules of each substance at the same time, and they are not all in the same turn. The model has no time in it, only turns. In a cell, carbon also leaves the cycle for amino acids, glucose and haem, and comes in again. The flag `-leave` stands for all of this with one number and one place. Some carbon goes backwards from oxaloacetate to fumarate, which is symmetric too, and carbon dioxide can come in again by other enzymes. The model has neither.
