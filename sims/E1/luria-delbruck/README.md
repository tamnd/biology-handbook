# luria-delbruck

The simulation of E1, Chapter 4, after the experiment of Luria and Delbrück (1943, `luria1943` in `refs/`). Do mutations to phage resistance arise before the bacteria meet the phage, or because of it? The numbers here are simulated. They are not the counts of the paper.

## The two models

**Growth.** A culture starts from one sensitive cell and doubles 27 times, to about 134 million cells. At each division of a sensitive cell there is a small chance that one of the two new cells is resistant. All descendants of a resistant cell are resistant. So an early mutation gives a large family and a late mutation gives a small one.

**Contact.** No cell is resistant before the phage arrives. Then each cell of the full culture becomes resistant with the same small chance. The program sets this chance from the mean number of resistant cells in the grown cultures, as a person with real cultures must do. So the two models agree on the mean, and only the spread between cultures can decide between them.

The number m is the mean number of mutations in one culture. A culture with D divisions has no mutant with the chance (1 - m/D)^D, which is close to e^(-m).

## Run

```sh
cd sims
go run ./E1/luria-delbruck -out E1/luria-delbruck/out
```

Flags: `-m` (1), `-doublings` (27), `-cultures` (20000), `-seed` and `-out`. With no `-out`, the program prints a summary of one line.

## Output

- `cultures.csv`: the number of resistant cells in each of 100 cultures of each model. In the growth model the mean is 3.6, the largest number is 35, 30 cultures have none and the variance over the mean is 8.5. In the contact model the mean is 3.8, the largest number is 9, no culture has none and the variance over the mean is 0.84.
- `distribution.csv`: the share of 20,000 cultures with a number of resistant cells from `from` to `to`, for each model.
- `summary.json`: the share with none, the mean, the variance, the variance over the mean and the largest number, for 20,000 cultures and for the 100 cultures. With 20,000 cultures the share with none in the growth model is 0.3678, and e^(-1) is 0.3679. The variance over the mean is about 21,000 for growth and 0.98 for contact. The value for growth depends on one culture with 65,536 resistant cells, so another seed gives a value that is far from this one, but also far above 1.

## Tests

- Growth: the share with no mutant is e^(-m) for m = 0.3, 1 and 2.5, with 20,000 cultures each. The result may be off by 4 standard errors, at most 0.014.
- Contact: the same share when each of N cells becomes resistant with the chance m/N.
- Contact: the variance over the mean is 1, for means of 1, 13.5 and 100, with 20,000 cultures each. The standard error is sqrt(2/20000) = 0.01, so the limit is 0.04.
- Growth: in 200 experiments of 100 cultures the middle value of the variance over the mean is above 20 (it is 48), at most 10 values are below 5, and the least value (4.5) is above 1.57, the limit of chance for the contact model. A few large families make this variance, so it has no useful standard error.
- Growth in a small culture of 64 cells: the mean and the variance fit their exact values, with 200,000 cultures and a limit of 4 standard errors.

## Things to change

- Set `-m 0.3`. About 74 percent of the grown cultures have no resistant cell, and a few have many.
- Set `-doublings 10 -m 1`. The cultures are small, so the largest families are small and the variance falls.

## What the model leaves out

All cells divide at the same time. A resistant cell grows as fast as a sensitive one, never changes back, and is always seen on the plate. A mutation gives one resistant cell of the two new cells. When many cells are resistant, slightly fewer sensitive cells divide, so the mean number of mutations is a little below m.
