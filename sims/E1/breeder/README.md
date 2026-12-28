# breeder

The simulation of E1, Chapter 6. A breeder keeps the animals with the largest value of a trait. How far does the mean of the next generation move?

## The model

The value of an animal is a + e. The part a comes from its genes and the part e from its surroundings. Over the population the trait has the mean 0 and the standard deviation 1. The variance of a is h2, the heritability, and the variance of e is 1 - h2.

The breeder keeps the top share of the animals as parents (truncation selection). Each young has two different parents from this group. Its part a is the mean of the parts a of its parents, plus a random part with the variance h2/2 for the shuffle of the genes in eggs and sperm. Its part e is new and does not come from the parents.

The selection differential S is the mean of the kept parents minus the mean of all animals before selection. The response R is the mean of the young minus that same mean. The breeder's equation says that R is h2 times S on average.

## Run

```sh
cd sims
go run ./E1/breeder -out E1/breeder/out
```

Flags: `-h2` (0.5), `-keep` (0.2), the share of the animals that become parents; `-animals` (500) in each generation; `-runs` (2000) behind each mean; `-families` (300) in `families.csv`; `-seed` and `-out`. With no `-out`, the program prints a summary of one line.

## Output

All values are in standard deviations of the trait.

- `animals.csv`: one generation of 500 animals. `value_before` is the value of an animal before selection, with the largest first, and `kept` is 1 for a parent. `value_young` is the value of one of the 500 young. The young in a row is not the young of the animal in that row. Use the columns for two histograms.
- `families.csv`: 300 families with no selection, with the mean of the two parents and the value of one young. The slope of the line is 0.54 with a standard error of 0.08, and h2 is 0.5.
- `response.csv`: for h2 from 0 to 1, the mean S and R of 2,000 runs, h2 times S, and the standard error of the difference between R and h2 S.
- `summary.json`: for h2 = 0.5 the mean S is 1.397, the mean R is 0.697 and h2 S is 0.699, with a standard error of 0.0015. In the one generation of `animals.csv`, S is 1.36 and R is 0.61. One generation differs from the mean by chance.

## Tests

- The mean response is h2 times S, for h2 = 0, 0.25, 0.5, 0.8 and 1 and for a kept share of 0.2 and 0.5. Each case has 2,000 runs of 500 animals. The result may be off by 4 standard errors, at most 0.008, where the response is up to 1.4.
- S for a kept share of 0.2 is 1.400, the exact value for a normal trait, within 0.005, with 50 runs of 20,000 animals.
- With no selection the slope of the young on the mean of the parents is h2, with 40,000 families for each h2 and a limit of 4 standard errors, at most 0.028.

## Things to change

- Set `-h2 0`. The parents differ from the others, but the mean of the young does not move.
- Set `-keep 0.5`. S falls to 0.80, and the response falls in the same proportion.

## What the model leaves out

The trait depends on so many genes that each has a small effect, and no gene has a dominant variant. The surroundings do not change from one generation to the next. The program makes one generation only: after more generations selection itself uses up a part of the variety of the trait. Parents and young never share surroundings, which can make a trait look inherited in real families.
