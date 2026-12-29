# priority

The simulation of F9, Chapter 14. Several workers search for the same answer. Who is first, and what does it say about that person?

## The model

Five workers start on the same day. They are equally good. Each one needs a random time, with a mean of 10 years, and the chance to find the answer is the same in each year. The program plays the search 10,000 times and notes who is first. It also notes how much later the second one would have had the answer. All numbers are made up.

## Run

```sh
cd sims
go run ./F9/priority -out F9/priority/out
```

Flags, the numbers that you may change: `-workers` (5); `-years` (10), the mean time of one worker; `-law` (chance), the law of the times: `chance` for the same chance in each year, or `even` for a time anywhere from 0 to twice the mean; `-fast` (1), how many times faster worker 1 is than each of the others; `-runs` (10000); `-seed` (20270101), the start of the random numbers; and `-out`. With no `-out`, the program prints the result.

## Output

- `result.txt`: the result in words, with one bar for each worker.
- `first.csv`: how often each worker is first, and the expected share.
- `gaps.csv`: how many years lie between the first and the second, in steps of one year. The last row holds 20 years and more.
- `summary.json`: the main numbers.

| Worker | First, of 10,000 runs |
| --- | --- |
| 1 | 2,029 |
| 2 | 2,000 |
| 3 | 1,982 |
| 4 | 1,991 |
| 5 | 1,998 |

The first one has the answer after 2.0 years in the mean, and the second one 2.5 years later. In 33 runs of 100 the second one comes less than one year later.

## Tests

- Each of n equal workers is first in a share 1/n of 40,000 runs, for 2, 3, 4 and 20 workers and for both laws of the times. The limit is 4 standard errors. With new seeds, a correct program fails one of the 58 comparisons about once in 270 times.
- With a mean of 10 years and the same chance in each year, the first of n workers needs 10/n years, and the second one 10/(n - 1) years more. It comes within one year with the chance 1 - exp(-(n - 1)/10).
- A worker who is f times as fast is first in a share f/(f + n - 1).

## Things to change

- Run it with `-fast 2`. Worker 1 is now twice as fast as each of the others and is first in 33.7 runs of 100. In the other 66 runs of 100 somebody else is first.
- Run it with `-workers 20`. In 85 runs of 100 the second one comes less than one year after the first.
- Run it with `-law even`. The times change, and each worker is still first in about 20 runs of 100.

## What the model leaves out

The workers do not know of each other, and nobody gives up. Real workers read the same papers, share tools and helpers, and have unequal money and time. The program knows only one kind of being first: having the answer. In history a person can have the answer first and print it later, or print it in a place where few people read it.
