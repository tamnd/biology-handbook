# cycles

The simulation of F7, Chapter 9. Molecules of DNA are copied again and again, and each copy succeeds by chance. How many are there after 30 cycles, how much do equal tubes differ, and at which cycle does a tube cross a threshold?

## The model

In each cycle each molecule is copied with the chance p, independently of all others. So a tube that starts with N molecules holds on average

    N (1 + p)^n

molecules after n cycles. One tube is not the mean. A molecule that is missed in the first cycle leaves the tube with half as many molecules, and all later cycles copy this loss. The spread between tubes, as a share of the mean, is the square root of (1 - p)/(1 + p) × (1 - (1 + p)^-n)/N. It is large when N is one, and it hardly grows after the first few cycles.

The program draws a random number for each molecule as long as a tube holds fewer than 10,000. After that it draws the number of copies in one step from a normal distribution with the same mean and the same spread.

Then it follows a tenfold dilution series, from a million molecules down to one, until each tube crosses a threshold of 10^10 molecules. Between two whole cycles it reads the crossing on a straight line of the logarithm.

The seed of the random numbers is 20270101. With one seed, each run gives the same result.

## Run

```sh
cd sims
go run ./F7/cycles -out F7/cycles/out
```

Flags: `-p` (0.9), `-cycles` (30), `-tubes` (1000), `-threshold` (1e10), `-seed` (20270101) and `-out`. With no `-out` the program only prints.

## Output

- Two tables on the screen. The first has the mean, the spread, the fewest and the most copies after the last cycle, for one, ten and 1,000 molecules at the start. The second has the cycle at which each line of the dilution series crosses the threshold, with its spread and with the cycle for p = 1.
- `copies.csv`: the first table after each cycle, with the values of the formulas.
- `tubes.csv`: the course of 12 single tubes that start with one molecule.
- `dilution.csv`: the second table.
- `summary.json`: the main numbers.

From one molecule, 1,000 tubes hold on average 231 million copies after 30 cycles, and the formula gives 230 million. The spread is 21.9 percent of the mean, and the tubes lie between 57 and 323 million. From ten molecules the spread is 7.2 percent, and from 1,000 it is 0.7 percent. The lines of the dilution series cross 3.59 cycles apart. One molecule crosses at cycle 35.91 with a spread of 0.43 cycles, and a million at 14.35.

## Tests

Each test has a fixed seed, so it gives the same result each time.

- The mean after 3 and after 25 cycles is N(1 + p)^n for three values of p and three starts, with 4,000 tubes each, within 4 standard errors. With p = 1 the number is exact.
- The spread from one, ten and 1,000 molecules agrees with the formula within 8 percent. One molecule gives about 31.6 times the spread of a thousand.
- Worked by hand: two cycles from one molecule with p = 1/2 leave 1, 2, 3 or 4 molecules in 4, 6, 4 and 2 of 16 cases. The shares of 40,000 tubes agree within 0.01.
- At the change from single molecules to one step, the mean and the spread of 4,000 draws agree with n p and with the root of n p (1 - p).
- At p = 1 a tenfold dilution costs 1/log10(2) = 3.32 cycles, and each line crosses at log2(threshold/start), within 1e-3.

## Things to change

- Run `-p 1`. Each molecule is copied each time, all tubes are equal, and a tenfold dilution costs 3.32 cycles.
- Run `-p 0.5`. One molecule becomes 192 thousand copies and not 231 million, the spread from one molecule is 56.5 percent, and a tenfold dilution costs 5.68 cycles.
- Change `-seed`. The means hardly move, and the fewest and the most copies from one molecule change.

## What the model leaves out

A real enzyme tires, and the building blocks run out. So real curves bend and stop at a plateau, and the model grows for ever. In a tube the chance p is not the same in each cycle, and it depends on the length and on the letters of the piece. The enzyme copies some letters wrongly, and it sometimes copies a piece that nobody asked for. In a real dilution series the tube with one molecule on average holds none, one, two or more, by chance: here each tube holds exactly the number that the table says. A machine does not count molecules: it sees light, with noise of its own.
