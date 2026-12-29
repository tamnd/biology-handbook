# sampling-curve

The simulation of E4, Chapter 16. A museum has more kinds of fossils from one period than from another. Did more kinds live then, or did people collect more?

## The model

A world has S kinds, and one draw gives the kind i with the chance p_i. The draws do not depend on each other, and the world does not change. After n draws the mean number of kinds found is

    sum of 1 - (1 - p_i)^n

It never falls when n grows, and it is never above S.

In the default run world A has 150 kinds and world B has 60. In both, the second kind is half as common as the first, the third one third as common, and so on. The collections have 100 fossils from A and 1,000 from B. An equal sample is the first 100 fossils of each collection. All the numbers are made up.

## Run

```sh
cd sims
go run ./E4/sampling-curve -out E4/sampling-curve/out
```

Flags: `-kinds-a` (150) and `-kinds-b` (60); `-fossils-a` (100) and `-fossils-b` (1000); `-uneven-a` (1) and `-uneven-b` (1), where 0 makes all kinds equally common; `-repeats` (2000), how many times both collections are made; `-seed` (1) and `-out`. The program prints its table, and with `-out` it also writes the files.

## Output

- `curve.csv`: the kinds found after 1 to 1,000 fossils in one sample of each world, the mean of 2,000 samples and the exact mean.
- `kinds.csv`: the chance of each kind and its fossils in the first pair of collections.
- `summary.json`: the main numbers.

| Fossils | Kinds found in A | Exact mean | Kinds found in B | Exact mean |
| --- | --- | --- | --- | --- |
| 10 | 10 | 8.3 | 9 | 7.7 |
| 100 | 47 | 46.3 | 43 | 34.4 |
| 1,000 | 137 | 133.0 | 60 | 59.7 |

The raw counts are 47 kinds from A and 60 from B, so B seems richer. Equal samples of 100 fossils give 47 and 43, the right order. In 2,000 repeats the raw counts give the right order 0 times and equal samples 1,977 times.

## Tests

The seeds are fixed. The limit is 4 standard errors, unless a line says something else.

- With no chance: the test makes every sequence of up to 7 draws from five small worlds. The mean and the spread of the count agree with the formulas.
- The mean count of 1,000 samples agrees with the exact mean for four worlds and four sizes.
- For more than 200 worlds with chances anywhere from 0 to 1, the mean never falls, never passes S, and each new draw adds no more than the one before. The count in one sample never falls and never passes S.
- With the same 150 kinds, a sample of twice the size still finds more, for each size from 1 to 1,024 fossils.
- The raw means put B first. The means of equal samples put A first at each size from 2 to 5,000. In 500 pairs the raw counts are right in at most 1 percent and equal samples in at least 97 percent.
- Equal samples can fail: an uneven world of 150 kinds shows fewer kinds in 100 fossils than an even world of 60.

## Things to change

- Run `-fossils-a 1000`. With 1,000 fossils from each world the counts are 137 and 60, close to the true 150 and 60.
- Run `-fossils-a 10 -fossils-b 100`. Equal samples of 10 fossils are too small: they give the right order in only 1,070 of 2,000 repeats.
- Run `-uneven-a 2 -uneven-b 0`. In world A a few kinds now take most of the fossils. Equal samples of 100 give 13 kinds from A and 50 from B, the wrong order in each repeat.

## What the model leaves out

Real fossils come in groups: one bed gives many fossils of the same few kinds. A soft body leaves no fossil, so it has no chance at all and is missing from S. The kinds of a real period also change during the period. The program knows the true S. For the real past nobody does, so workers compare several ways of counting.
