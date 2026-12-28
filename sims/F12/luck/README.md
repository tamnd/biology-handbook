# luck

The simulation of F12, Chapter 16. Ten thousand lucky charms do nothing at all. How many of them look useful in a test?

## The model

A person holds a charm and calls heads or tails for 30 tosses of a coin. The charm does nothing, so each call is right with a chance of one half. A charm "looks useful" when 20 calls or more are right.

Why 20? With no charm, 20 right calls or more come by luck 4.9 times in 100. With 19 right calls it would be 10 times in 100. The program takes the smallest number that luck reaches at most 5 times in 100. Many studies use this limit, and they often write it as p < 0.05.

All charms that look useful are tested once more with 30 new tosses. Those that look useful again have a third test.

## Run

```sh
cd sims
go run ./F12/luck -out F12/luck/out
```

Flags, the numbers that you may change: `-charms` (10000); `-tosses` (30); `-limit` (5), how many times in 100 luck may do as well; `-right` (50), how many calls of 100 are right with a charm; `-rounds` (3), the number of tests; `-seed` (20270101), the start of the random numbers; and `-out`. With no `-out`, the program prints the result.

## Output

- `result.txt`: the result in words.
- `calls.csv`: how many charms had each number of right calls in the first test, and how many you expect.
- `rounds.csv`: for each test, the charms that were tested and those that look useful.
- `summary.json`: the main numbers.

| Test | Charms tested | Look useful | Expected by luck, from 10,000 charms |
| --- | --- | --- | --- |
| 1 | 10,000 | 454 | 494 |
| 2 | 454 | 23 | 24 |
| 3 | 23 | 1 | 1 |

About one charm in twenty looks useful in the first test, and all of them are accidents. The second test finds most of the accidents. One charm passed all three tests, and it does nothing too.

## Tests

- 20 right calls or more come in 53,009,102 of the 1,073,741,824 ways that 30 tosses can fall. This is 4.94 in 100. The test counts in whole numbers.
- For 10 tosses, the test makes all 1,024 ways that the coin can fall and counts them.
- In 20 runs with 10,000 charms, the number that looks useful is 493.7 on average. One run may be off by 4 standard deviations (4 x 21.7 = 87), and the mean of the 20 runs by 19. The test found a mean of 495.1. With new seeds, a correct program would fail for one of the runs about once in 800 times.

## Things to change

- Run it with `-limit 1`. A charm now needs 22 right calls. Only 89 charms look useful, and none of them passes the second test.
- Run it with `-right 70`. These charms work: 70 calls of 100 are right. Now 7,342 look useful, and in the second test 73 of 100 look useful again and not 5 of 100. So a test that is done again tells real help from luck.
- Run it with `-charms 20`. This is one person who tries 20 charms. With another seed on each run, about 6 runs of 10 have a charm that looks useful.

## What the model leaves out

The charms are all useless. Among real ideas some are right, and the program does not tell how many. The test looks only for charms that help. Many studies look for help and harm at the same time, and they split the 5 in 100 between the two. Real studies can go wrong in other ways too: people see what they hope to see, and good results are printed more often than dull ones. The program shows luck and nothing more.
