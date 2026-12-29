# growth

The simulation of B1, Chapter 6. A few bacteria get fresh food. How does their number rise, what does the straight part of the curve tell, and why does the end come so suddenly?

## The model

A flask holds *Escherichia coli* K-12, a harmless laboratory strain, and glucose. Glucose is the only food that can run out.

- **Lag.** For the first 60 minutes the number of cells stays the same.
- **Growth.** Then the cells double again and again. With plenty of glucose one doubling takes 60 minutes.
- **Food.** Each new cell uses up its share of the glucose. The speed of growth is c/(K + c) times full speed, where c is the glucose that is left and K is the glucose for half speed. This is the relation of Monod (1949, `monod1949` in `refs/`).

The program goes forward in steps of one second and notes the cells every 10 minutes. The exponential part lasts as long as the speed is at least 98 percent of the speed at the start. Through the natural logarithms of these readings the program draws the straight line that fits best. If the doubling time is constant, the slope is ln 2 divided by the doubling time.

The 60 minutes and the 5 micromoles in a litre for K are close to what Bren and co-workers measured for a K-12 strain (2013, doi 10.1186/1752-0509-7-27). Monod had found 22 for his strain. The lag, the cells at the start and the cells that a micromole feeds are round numbers that nobody measured for this program.

## Run

```sh
cd sims
go run ./B1/growth -out B1/growth/out
```

| Flag | Default | Meaning |
| --- | --- | --- |
| `-double` | 60 | the doubling time in minutes with plenty of glucose |
| `-lag` | 60 | the minutes before the cells begin to grow |
| `-start` | 1000000 | the cells in a millilitre at the start |
| `-sugar` | 1000 | the glucose at the start, in micromoles in a litre |
| `-half` | 5 | the glucose for half speed, in micromoles in a litre |
| `-feeds` | 250000 | the new cells in a millilitre for each micromole of glucose in a litre |
| `-hours` | 12 | how long to look |
| `-out` | none | the folder for the output; with none, the program prints the result |

Nothing in it is random, so it has no seed.

## Output

- `result.txt`: the cells, their logarithm and the glucose at each hour, and the slope of the line.
- `table.csv`: the same every 10 minutes.
- `summary.json`: the slope and the times in one place.

| Hour | Cells in 1 mL | Glucose left | Part |
| --- | --- | --- | --- |
| 1 | 1,000,000 | 100.0 of 100 | the growth begins |
| 4 | 7,916,887 | 97.2 of 100 | exponential |
| 7 | 62,606,698 | 75.4 of 100 | exponential |
| 8 | 124,537,861 | 50.6 of 100 | exponential |
| 9 | 244,585,365 | 2.6 of 100 | slowing down |
| 10 | 251,000,000 | 0.0 of 100 | stationary |

The line goes through 47 readings, from minute 60 to minute 520. Its slope is 0.01149 for each minute, and ln 2/60 is 0.01155. So the line gives a doubling time of 60.3 minutes. The small difference is part of the model: the glucose is never without limit, so the speed is always a little below full speed.

The first half of the glucose lasts 422 minutes. Nearly all of the second half, up to the last hundredth, is gone 60 minutes later, after one more doubling time.

## Tests

- The slope is ln 2 divided by the doubling time, within 1 part in 100 million, when K is close to zero. This is tried with six doubling times from 20 to 240 minutes and two numbers of cells at the start.
- In the default run the slope lies between 98 and 100 percent of the speed at the start.
- With as much glucose as gives half speed, the line has half the slope.
- The cells, and the cells that the glucose can still feed, have the same sum at each minute, within 1 part in 10^11.
- The model has an exact solution for the time at which the culture reaches a given size. The steps of one second are off by at most 0.009 minutes, and steps of half a second by half as much.
- Twice the glucose gives twice the new cells and about one doubling time more.

## Things to change

- Run it with `-sugar 2000`. The crop is twice as large, and the end comes only 58 minutes later. The slope stays almost the same.
- Run it with `-double 30`. The slope is twice as large, 0.02297, and the crop is the same.
- Run it with `-sugar 5`. The food is thin from the start, the cells never reach full speed, and there is no straight part that is long enough for a line.

## What the model leaves out

Real cells take up speed little by little and do not all wait for the same time. Waste, acid and lack of oxygen can stop a culture before the food runs out. Cells also use food to stay alive, they get smaller when they stop, and in the end they die. Here a cell that has stopped stays as it is for ever.
