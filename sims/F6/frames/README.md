# frames

The simulation of F6, Chapter 8. Long pieces of DNA with no stop often hold a gene. How long are they in DNA that chance has written?

## The model

The program draws letters at random. With equal bases each of the 64 codons is equally likely, and 3 of them are stops. So a codon is a stop with the chance 3/64, and the mean number of codons up to and with the first stop is 64/3 = 21.33.

First the program starts to read 10,000 times and counts the codons until a stop comes. Then it writes 100 random strands of 48,502 letters, the length of the genome of phage lambda. In each strand it looks for open frames, in all six ways to read. An open frame starts at the first ATG after a stop and ends before the next stop. The package `lib/seq` finds them.

## Run

```sh
cd sims
go run ./F6/frames -out F6/frames/out
```

Flags: `-gc` (50), how many letters of 100 are G or C; `-readings` (10000); `-letters` (48502), the length of a strand; `-strands` (100); `-seed` (20270101); and `-out`. With no `-out`, the program prints the result and writes no file.

## Output

- `result.txt`: the result with a picture made of signs.
- `stops.csv`: how many readings had their first stop at codon 1, 2, 3 and so on, and how many you expect.
- `frames.csv`: how many open frames of 20, 50, 100, 150 and 200 codons or more a strand has.
- `summary.json`: the main numbers.

The mean number of codons up to the first stop is 21.54, near 21.33. Only 98 of the 10,000 readings have no stop in their first 100 codons.

| Open frames with | First strand | Mean of 100 strands | Exact mean |
| --- | --- | --- | --- |
| 20 codons or more | 462 | 456.72 | 455.57 |
| 50 codons or more | 132 | 106.04 | 107.71 |
| 100 codons or more | 14 | 9.86 | 9.74 |
| 150 codons or more | 0 | 0.86 | 0.88 |
| 200 codons or more | 0 | 0.04 | 0.08 |

The real genome of phage lambda has 67 open frames of 100 codons or more. Chance gives about 10. So most of the 67 are not there by chance.

## Tests

- The mean number of codons up to the first stop is 1/p, where p is the chance of a stop. With equal bases it is 64/3. The test makes 40,000 readings for each of three shares of G and C. The result may be off by 4 standard errors, 0.42 codons for equal bases.
- The formula for the mean number of open frames agrees with a count of all 262,144 rows of three codons.
- In 200 random strands of 9,000 letters, the mean number of open frames is within 4 standard errors of the formula.
- In `lib/seq`: phage lambda has 9, 14, 14, 13, 5 and 12 open frames of 100 codons or more in its six ways to read, 67 in all. A separate program in `data/F6/lambda-genome` counted the same numbers.

## Things to change

- Run it with `-gc 70`. The stops TAA, TAG and TGA are rich in A and T, so they are rare now. The first stop comes after 52 codons in the mean, and a strand has 79 open frames of 100 codons or more by chance.
- Run it with `-gc 30`. The first stop comes after 13 codons in the mean, and the exact mean is 0.39 open frames of 100 codons or more in a strand.
- Run it with another `-seed` and look at the first strand only. One strand can differ much from the mean.

## What the model leaves out

In real DNA the letters depend on their neighbours, and the share of G and C changes along the genome. A random strand also has no genes, so it has no shadows of genes on the other strand. In a real genome these shadows are long open frames too, and they are not there by chance.
