# dough

The simulation of F12, Chapter 1. Yeast is made of tiny living cells, and each cell can become two. How many cells does one cell make in a day, and what stops them?

## The model

There are two bowls of dough. Each starts with one yeast cell.

- **Food that never runs out.** The number of cells doubles every 2 hours: 1, 2, 4, 8, 16. After 8 hours the cells have doubled 4 times, and there are 16.
- **A limited amount of sugar.** The sugar is enough for 30 new cells. Each new cell takes one share of it. When half of the sugar is left, the cells grow at half of the speed, and with no sugar they stop.

The program goes forward in steps of one minute. The number of cells in the second bowl can be 3.8, because the program works out an average and does not follow single cells. The 2 hours and the 30 are round numbers that make the sum easy. Nobody measured them for this program.

## Run

```sh
cd sims
go run ./F12/dough -out F12/dough/out
```

Flags, the numbers that you may change: `-double` (2), the hours for one doubling; `-hours` (24), how long to look; `-sugar` (30), the new cells that the sugar feeds for each cell at the start; and `-out`. With no `-out`, the program prints the table. Nothing in it is random, so it has no seed.

## Output

- `result.txt`: the table in words, one line for every 2 hours.
- `table.csv`: the same for each hour.
- `summary.json`: the numbers at the end.

| After | Food never runs out | Sugar for 30 new cells |
| --- | --- | --- |
| 2 hours | 2 | 2.0 |
| 8 hours | 16 | 11.5 |
| 12 hours | 64 | 22.0 |
| 24 hours | 4,096 | 30.8 |

At first the two bowls look the same. After 24 hours the first has 4,096 cells, and the second has 30.8 and can never have more than 31.

## Tests

- Doubling every 2 hours gives 16 times as many cells after 8 hours, up to the rounding of the computer (1 part in 10^11).
- Cells and sugar together stay the same at each hour, because each new cell takes one share.
- With small steps, the second bowl follows the S-shaped curve of limited growth, which has an exact formula. Steps of one minute are off by at most 0.11 percent, and steps of half a minute by half as much.
- With much sugar the second bowl grows like the first. With little sugar it stops at the number of cells that the sugar feeds.

## Things to change

- Run it with `-double 3`, for a cooler kitchen. After 8 hours the first bowl has 6.3 cells and not 16.
- Run it with `-sugar 5000`. After 22 hours the first bowl has 2,048 cells and the second only 1,456. More sugar moves the end to a later time. It does not take the end away.
- Run it with `-hours 48`. The first bowl then has more than 16 million cells. No real bowl does this, so the rule "the cells double" must stop somewhere.

## What the model leaves out

Yeast in real dough also uses sugar to stay alive and to make the gas that lifts the bread, and here all sugar goes into new cells. Flour makes new sugar while the dough stands. The speed changes with the warmth, the salt and the water. A real dough starts with millions of cells or more, some of them dead, and they need time before they start to grow. So the program shows the shape of the growth. It is not a recipe and does not tell you when the bread is ready.
