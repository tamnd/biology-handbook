# crowd

The simulation of L1, Chapter 7. Snails come into a new pond and have young, and deaths grow with crowding. At which number does the population grow fastest, and does each pond stay at its limit?

## The model

    snail -> two snails    at the rate b for each snail
    snail -> nothing       at the rate d + r N/K for each snail, with r = b - d

On average a pond with N snails gains b N - (d + r N/K) N = r N (1 - N/K) snails each year. This is the logistic equation. It has a closed solution, and the growth is largest at N = K/2, where it is r K/4.

The program does not use the equation to move the snails. In each pond it plays each birth and each death as one event, at a time that chance decides, with the exact method of Gillespie (1977, doi:10.1021/j100540a008) in `lib/ssa`. It also works as a field worker does: it sorts all the pond years by the number of snails, and measures births, deaths and growth at each number. The exact chance of each number of snails comes from the master equation, solved with `lib/ode`.

The numbers are made up and belong to no species: b = 1.5 and d = 0.5 for each year, K = 100, and 5 snails at the start. One seed gives one result.

## Run

```sh
cd sims
go run ./L1/crowd -out L1/crowd/out
```

Flags: `-birth` (1.5), `-death` (0.5), `-k` (100), `-start` (5), `-ponds` (1000), `-years` (20), `-seed` (1) and `-out`. With no `-out`, the program prints two lines.

## Output

- `curve.csv`: the closed solution and its rate in time, beside the mean and the standard deviation of the ponds.
- `ponds.csv`: 20 ponds in time.
- `growth.csv`: births, deaths and growth at each number of snails, as a field worker would measure them.
- `ends.csv`: how many ponds have n snails at the end, and how many the master equation expects.
- `summary.json`: the main numbers.

The closed solution passes 50 snails after ln 19 = 2.94 years. The growth measured in the ponds is fastest at 49.6 snails, with 24.98 snails a year. The equation gives 25 at 50.

After 20 years the 1,000 ponds have a mean of 97.1 snails (exact: 97.9) with a standard deviation of 14.3. In 6 ponds there is no snail left (exact: 5.8). The mean is below K for two reasons: some ponds are empty, and a pond above K loses more snails than a pond as far below K gains.

## Tests

The seeds are fixed. The limit is 4 standard errors, unless a line says something else.

- The closed solution agrees with the rule of Runge and Kutta, and tends to K from below and from above.
- In fractions with no rounding, the growth is r K/4 at K/2 and smaller at each other number.
- The growth measured in 2,000 ponds agrees with r N (1 - N/K) in each class, and the class of K/2 has the fastest.
- In 10,000 ponds with K = 10 the share of empty ponds, the mean and the variance agree with the master equation after 1, 5 and 20 years.
- With K = 10,000 the mean of 40 ponds stays within 1 percent of K of the closed solution.

## Things to change

- Run `-k 10`. After 20 years 272 of the 1,000 ponds are empty, and the mean is 5.9 snails. The closed solution says 10.
- Run `-k 10 -years 100`. Now 762 ponds are empty.
- Run `-start 200`. The ponds start at twice the limit and fall to a mean of 98.7.
- Run `-birth 5.5 -death 4.5`. The growth r and the limit K are the same, but more snails are born and more die. Now 411 ponds are empty after 20 years, not 6, although the closed solution has not changed.

## What the model leaves out

A year has no seasons here, and all snails are of one age. A young snail can have young at once. Crowding acts at once and through deaths only, while in many species it lowers births too, or acts after a delay. No snail walks from pond to pond, so an empty pond stays empty. Food, enemies and weather are all inside the one number K.
