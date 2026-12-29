# heatkill

The simulation of B1, Chapter 8. Heat acts on many cells, and each one dies by chance. How many are alive after a while, and when is the last one dead?

## The model

The cells are spores of a harmless spore former that is made up. One hit kills a cell. At each moment each living cell has the same chance of a hit, whatever happened before.

The decimal reduction time D is the time after which a tenth of the cells is expected to be alive. The person who runs the program types D. The default of 2 minutes is a round number. It belongs to no microbe, no food and no real process, and nobody may take it as advice.

The program follows 1,000 flasks with 1,000 cells each, cell after cell. For each cell it draws the time of its hit. The share 10^(-t/D) of the cells lives longer than the time t, so after n decimal reduction times the share 10^(-n) should be alive. When less than one cell for each flask is left, the share turns into a chance: a flask with N cells still holds a living one with the chance 1 - (1 - 10^(-n))^N.

## Run

```sh
cd sims
go run ./B1/heatkill -out B1/heatkill/out
```

| Flag | Default | Meaning |
| --- | --- | --- |
| `-d` | 2 | the decimal reduction time in minutes, a made-up number |
| `-cells` | 1000 | the living cells in each flask at the start |
| `-flasks` | 1000 | the number of flasks |
| `-steps` | 6 | the number of decimal reduction times to follow |
| `-tough` | 0 | the share of tough cells, from 0 to 1 |
| `-times` | 5 | how many times as long the D of the tough cells is |
| `-seed` | 20270108 | the seed of the random numbers |
| `-out` | none | the folder for the output; with none, the program prints the result |

## Output

- `result.txt`: the living cells after each full decimal reduction time.
- `survival.csv`: the same four times in each D, with the expected numbers.
- `summary.json`: the rows of `result.txt` for a program.

| n | Living in the first flask | Living in all flasks | Share alive | 10^(-n) | Flasks with a living cell |
| --- | --- | --- | --- | --- | --- |
| 0 | 1,000 | 1,000,000 | 1 | 1 | 1,000 |
| 1 | 93 | 99,776 | 0.0998 | 0.1 | 1,000 |
| 2 | 12 | 9,916 | 0.00992 | 0.01 | 1,000 |
| 3 | 0 | 938 | 0.000938 | 0.001 | 608 |
| 4 | 0 | 86 | 0.000086 | 0.0001 | 83 |
| 5 | 0 | 11 | 0.000011 | 0.00001 | 11 |
| 6 | 0 | 0 | 0 | 0.000001 | 0 |

The first flask is free of living cells after three decimal reduction times, but 608 of the 1,000 flasks are not. So one clean flask does not show that all are clean. The zeros in the last row do not say that the chance is zero: with 10^(-6) and a million cells, one living cell was expected.

## Tests

All limits are 4.5 standard errors.

- After n decimal reduction times the share 10^(-n) is alive, for n from 1 to 4, with four values of D and a million cells each.
- One half is alive after 0.301 decimal reduction times.
- The cells have no memory: of those that live after 1, 2 or 3 D, a tenth lives one D later.
- The program draws the time of death in one go. The long way, which asks each living cell in each second whether it is hit, gives the same share.
- The share of flasks with a living cell follows the formula above, with 20,000 flasks of 100 cells.
- With a few tough cells the share is the sum of two such laws.

## Things to change

- Run it with `-tough 0.01`. One cell in 100 now has a D that is five times as long. After 5 decimal reduction times 1,000 of the million cells are alive and not 11, and nearly all of them are tough. On a log scale the line bends and has a tail.
- Run it with `-cells 10`. The flasks are cleaner at the start. After 3 decimal reduction times only 12 of the 1,000 flasks hold a living cell, and not 608.

## What the model leaves out

The heat is there at once and is the same in each corner of the flask. Real things warm up slowly, and the inside later than the outside. Real cells can need more than one hit, can recover from damage, and can sit in clumps that protect them. The program shows a law of chance. It does not tell how to make food or tools safe.
