# mrna

The simulation of G2, Chapter 10. A gene opens, its message comes and goes one copy at a time, and the gene closes again. How many copies does a cell have, and how fast do they disappear?

## The model

While the gene is open, new copies come at random with the constant mean number s in a minute. Each copy has the same chance to be destroyed in the next moment, k in a minute, whether it is old or new. When the gene closes, no more copies come. The events follow the exact method of Gillespie, from the shared package `lib/ssa`. The program also notes when each copy was made and destroyed, so the lifetimes come out of the run.

For the mean number of copies the formula is

    m(t) = s/k (1 - exp(-k t))      while the gene is open.

It goes to the steady level s/k. After the closing the number falls by half in each half-life, ln 2/k. The mean life of a copy is 1/k, which is longer than the half-life by the factor 1.44.

The default numbers are made up and of a common size for a bacterium: a half-life of 2 minutes and 1.73 new copies in a minute, so that the steady level is 5 copies.

## Run

```sh
cd sims
go run ./G2/mrna -out G2/mrna/out
```

Flags: `-synthesis` (1.73 copies in a minute), `-halflife` (2 minutes), `-close` (30, the minute at which the gene closes), `-end` (50, the last minute of the table), `-cells` (5000), `-seed` (20270101) and `-out`.

## Output

- `result.txt`: what the program prints.
- `course.csv`: for each minute, the mean of the cells, the formula, the variance, the share of cells with no copy, and the copies in the first cell.
- `copies.csv`: how many cells have 0, 1, 2 and more copies when the gene closes, beside the Poisson law.
- `summary.json`: the main numbers.

With the default flags a cell has 4.987 copies on the mean when the gene closes, and the formula gives 4.992. Half of these copies are gone after 2.019 minutes, and ln 2/k is 2. A copy lives for 2.885 minutes on the mean, as 1/k says. The single cell goes up and down: the first one has 9 copies at minute 18 and 5 at minute 20. The variance is close to the mean, 5.056, and 0.7 percent of the cells have no copy at all. Ten minutes after the closing the mean is 0.158, and 85.5 percent of the cells have no copy.

## Tests

The tests of chance use 10,000 cells, a fixed seed and a limit of 4 standard errors. A correct program goes over the limit in one check with a chance of about 1 in 16,000.

- When the gene has been open for 15 half-lives, the mean is s/k, for three genes with half-lives of 2, 10 and 1 minutes. The variance equals the mean, and the share of cells with no copy is exp(-s/k), as the Poisson law says.
- After the closing half of the copies are gone after ln 2/k, for half-lives of 1, 2 and 10 minutes.
- One, two, three and four half-lives after the closing 1/2, 1/4, 1/8 and 1/16 of the copies are left.
- The mean life of a copy is 1/k, and half of the copies die before ln 2/k. In 30 minutes a cell makes 30 times s copies on the mean.
- The mean of the cells follows the formula at each of the 50 minutes.
- The formula itself is checked with numbers worked by hand.

## Things to change

- Run `-halflife 10 -synthesis 0.346 -close 100 -end 150`. The steady level is the same, 4.99 copies. But after 12 minutes a cell has 2.86 copies, where the first gene had 4.89. A message that lives longer takes longer to reach its level, and longer to leave.
- Run the same with `-close 30 -end 50`. The gene closes too early for the steady level, at 4.36 copies.
- Run `-synthesis 0.173`. The steady level is 0.5, and 60.1 percent of the cells have no copy when the gene closes.

## What the model leaves out

Many real genes work in bursts: they are silent for a time and then make several copies at once. Then the variance is larger than the mean. The cell does not grow or divide here, which also thins out the copies. All cells are equal and the gene opens at the same moment in all of them. A copy is there as a whole or not at all, while real polymerases and ribosomes need time to run along it. In bacteria the front of a message can be destroyed before its end is made.
