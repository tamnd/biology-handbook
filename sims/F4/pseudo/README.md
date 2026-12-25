# pseudo

The simulation of F4, Chapter 4. It shows how repeated looks at one animal understate the spread of a mean, the error that Chapter 4 calls pseudoreplication.

## What it does

The program builds animals that each give `m` cells. The cells of one animal share a common offset, so two cells from the same animal are alike with a chosen correlation `r`. A single cell has variance one, so `r` is the share of that variance the animal offset carries.

The mean of `m` cells from one animal has variance `(1 + (m-1)r)/m`, not the `1/m` that `m` independent looks would give. The ratio of the two is the factor `1 + (m-1)r`. The program measures the variance of the animal mean over many animals and checks it against the factor.

## Run it

	go run ./F4/pseudo -out F4/pseudo/out

With no `-out` it prints a one line summary for the `-cells` and `-r` given:

	go run ./F4/pseudo -cells 100 -r 0.1

## Flags

- `-seed` the seed of the random numbers (default 20270101)
- `-cells` the number of cells measured from each animal (default 100)
- `-r` the correlation between two cells of one animal, from 0 to 1 (default 0.1)
- `-animals` the number of animals drawn to measure the spread (default 200000)
- `-out` the folder for the output; with none, the program prints a one line summary

## Output

- `factor.csv` for a sweep of `m` and `r`, the naive variance `1/m`, the predicted variance, the measured variance, and the predicted and measured factors.
- `summary.json` the `m` of 100 and `r` of 0.1 cell of the text, where the factor is 10.9.

## Test it

	go test ./F4/pseudo
