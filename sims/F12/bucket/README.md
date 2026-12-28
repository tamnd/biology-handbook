# bucket

The simulation of F12, Chapter 7. Mosquitoes grow up in standing water. If you empty the bucket behind the house each week, does it help?

## The model

There are two buckets of rain water. In each one 10 young mosquitoes hatch every day, at any hour. A young one lives in the water until it has wings. Then it flies away.

- Nobody touches the first bucket.
- The second bucket is emptied and scrubbed every 7 days. All young that are still in the water are gone.

A young one needs 7.18 days from hatching to wings. This number is measured. It is the mean for the mosquito *Aedes aegypti* in water of 30 °C with plenty of food, the fastest in Table 3 of Couret, Dotson and Benedict (2014; `couret2014` in `refs/`). They raised 4,800 young in a laboratory and counted them each day. The 10 young in a day are made up.

| Water | Days with plenty of food | Days, mean of all diets |
| --- | --- | --- |
| 21 °C | 13.37 | 16.23 |
| 24 °C | 9.98 | 13.16 |
| 27 °C | 8.45 | 11.51 |
| 30 °C | 7.18 | 9.92 |

## Run

```sh
cd sims
go run ./F12/bucket -out F12/bucket/out
```

Flags, the numbers that you may change: `-temperature` (30), the water in °C: 21, 24, 27 or 30; `-days` (0), days of your own from hatching to wings, where 0 takes the days from the table; `-spread` (0), how much the young differ from each other, in days; `-every` (7), the days between two times that the bucket is emptied; `-weeks` (8); `-hatch` (10), the young in a day; `-seed` (20270101), the start of the random numbers; and `-out`. With no `-out`, the program prints the result.

## Output

- `result.txt`: the result in words.
- `diary.csv`: the young in the water and those that have flown away, for each day and both buckets.
- `temperatures.csv`: the result for each row of the table above.
- `every.csv`: the result when the bucket is emptied every 1 to 14 days.
- `needed.csv`: how many of 100 get away from a bucket that is emptied each week when they need 4 to 12 days.
- `summary.json`: the main numbers.

In 8 weeks 560 young hatch in each bucket. From the first bucket 486 fly away, and most of the others are still in the water at the end. From the bucket that is emptied every 7 days none flies away. The same is true for all eight times of the table. When the bucket is emptied every 10 days, 139 fly away.

**The week is close.** 7.18 days is a mean, and some young are faster than the mean. If the days of the young differ by about one day (the standard deviation), between 4 and 5 of 100 get away from the bucket at 30 °C. The one day is a guess for this sum and not a measurement. So the weekly bucket stops nearly all of them and not each one. In the same sum, a bucket that is emptied every 5 days lets 1 of 1,000 get away.

## Tests

- When the young need 7 days or more and are all alike, none flies away from the bucket that is emptied every 7 days. This holds for each hour of hatching, so the test permits no exception.
- All days in the table are above 7, so none flies away at any of its temperatures.
- When they need fewer days, or are not all alike, the share that gets away agrees with an exact formula. With 112,000 young it may be off by 4 standard errors, at most 0.006. With new seeds, a correct program would fail one of the eight comparisons about once in 2,000 times.
- Each young one is in the water, has flown away or was thrown out, on each day.

## Things to change

- Run it with `-every 10`. Three days more, and 139 mosquitoes fly away.
- Run it with `-spread 1`. The young are no longer all alike, and 28 of 560 get away.
- Run it with `-temperature 21 -every 14`. Cool water makes the young slow, but two weeks are still too long: 25 get away.

## What the model leaves out

The days count from the hatching and not from the egg. The eggs of this mosquito stick to the wall of the bucket above the water, and they can stay alive there for months when it is dry (`cdcaedes`). So it is not enough to pour the water out: scrub the wall too, or turn the bucket over (`cdcmosquitohome`). In the model all young survive until they have wings, and in real water many die. The numbers are for one species in a laboratory, and other species need other times. The model has one bucket. A street has many, and also tyres, flower pots and blocked gutters.
