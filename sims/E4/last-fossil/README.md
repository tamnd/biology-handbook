# last-fossil

The simulation of E4, Chapter 14. If many species end on one day, do their last fossils lie on that day?

## The model

Each species lives for the time L and then ends. It leaves n fossils that somebody finds. Each find is equally likely at each moment of the life of the species, and the finds do not depend on each other. The gap is the time between the last find and the true end. Its mean is

    L/(n + 1)

and its standard deviation is L/(n + 1) times sqrt(n/(n + 2)). At the time d before the end, a species still has a later find with the chance 1 - (1 - d/L)^n.

In the default run 50 species live for 10 million years, leave 9 finds each and end on the same day. All the numbers are made up. Philip Signor and Jere Lipps described the effect, and it has their names.

## Run

```sh
cd sims
go run ./E4/last-fossil -out E4/last-fossil/out
```

Flags: `-species` (50), `-finds` (9), `-range` (10), in million years, `-repeats` (20000), the species for each row of the table of mean gaps, `-seed` (1) and `-out`. The program prints its tables, and with `-out` it also writes the files.

## Output

- `finds.csv`: all finds of the 50 species, as times before the end. Species 1 has the longest gap.
- `fade.csv`: at 51 times, the species that are alive, those with a later find, and the exact mean.
- `gaps.csv`: the mean and the spread of the gap for 1 to 99 finds, beside the exact values.
- `summary.json`: the main numbers.

| Million years before the end | Species alive | Species with a later find | Exact mean |
| --- | --- | --- | --- |
| 5 | 50 | 50 | 49.9 |
| 3 | 50 | 47 | 48.0 |
| 2 | 50 | 42 | 43.3 |
| 1 | 50 | 30 | 30.6 |
| 0.5 | 50 | 18 | 18.5 |
| 0.1 | 50 | 2 | 4.3 |

The mean gap is 1.01 million years, and the exact value is 1. The shortest gap is 0.05 and the longest 4.03 million years.

| Finds | Mean gap of 20,000 species | L/(n + 1) |
| --- | --- | --- |
| 1 | 5.012 | 5.000 |
| 4 | 2.003 | 2.000 |
| 9 | 0.993 | 1.000 |
| 99 | 0.100 | 0.100 |

## Tests

The seeds are fixed. The limit is 4 standard errors, unless a line says something else.

- With no chance: the range is cut into cells, and the test makes every way to put 1 to 6 finds into them. The mean gap lies between two fractions, and 1/(n + 1) lies between them for each n.
- The mean gap of 20,000 species is L/(n + 1) for 1 to 99 finds, and the spread is within 5 percent of its exact value.
- The gaps of 10,000 species follow the exact distribution, by the test of Kolmogorov.
- In 2,000 worlds, 50 species end on one day. The mean number with a later find falls step by step and has its exact value at six times. In no world do all last finds lie in the last hundredth of the range.
- More finds always give a shorter mean gap.

## Things to change

- Run `-finds 99`. One million years before the end all 50 species still have a later find, and the mean gap is 0.10 million years. The fade is now close to a cliff.
- Run `-finds 2`. One million years before the end only 11 of 50 species still have a later find.
- Run `-seed 2`. The longest gap is 4.33 million years. The single gaps change, and the fade stays.

## What the model leaves out

Finds are not spread evenly: they lie in the beds that keep fossils, and a gap in the rock cuts off all species at once. Species differ in how many fossils they leave. The model does not show that a real loss took one day. It shows that a list of last finds that fades out does not speak against one.
