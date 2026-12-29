# fair

The simulation of F11, Chapter 2. Ten people need a place, and there are three places. The program shares them in four ways and counts who gets one.

## The model

The people, the distances and the weights are invented.

- **A lot.** One slip for each name goes into a bowl, and three slips are taken.
- **The same lot, with the names in another order.** The list is read backwards.
- **A queue.** The first three who arrive get the places. Person 1 lives 10 minutes away, person 2 lives 20 minutes away, and so on up to person 10. Each person leaves home at a random time within one hour.
- **A committee** that prefers one group. Persons 1, 3, 5, 7 and 9 are group A, and the others are group B. The committee gives the places one after the other, and each time a person of group A is three times as likely to get the place as a person of group B.

Each way is played 100,000 times. For k places and n people a lot gives each person the chance k/n. For a small number of people the program also lists all groups of k people, with no chance at all: each person stands in C(n - 1, k - 1) of the C(n, k) groups, and this is the share k/n.

## Run

```sh
cd sims
go run ./F11/fair -out F11/fair/out
```

Flags, the numbers that you may change: `-people` (10); `-places` (3); `-weight` (3), the weight of a person of group A, when a person of group B has weight 1; `-late` (60), the minutes within which each person leaves home; `-rounds` (100000); `-seed` (20270101), the start of the random numbers; and `-out`. With no `-out`, the program prints the result.

## Output

- `result.txt`: the result in words, with the list of the groups.
- `shares.csv`: the share of the rounds in which each person gets a place, for the four ways.
- `groups.csv`: the number of groups in which each person stands.
- `summary.json`: the main numbers.

| Person | Group | Lot | Lot, other order | Queue | Committee |
| --- | --- | --- | --- | --- | --- |
| 1 | A | 0.3004 | 0.2990 | 0.9278 | 0.4360 |
| 2 | B | 0.3012 | 0.3019 | 0.7937 | 0.1665 |
| 3 | A | 0.2989 | 0.2991 | 0.6022 | 0.4340 |
| 4 | B | 0.2963 | 0.3005 | 0.3906 | 0.1645 |
| 5 | A | 0.3006 | 0.3025 | 0.1995 | 0.4368 |
| 6 | B | 0.3009 | 0.2981 | 0.0721 | 0.1644 |
| 7 | A | 0.3009 | 0.3000 | 0.0131 | 0.4333 |
| 8 | B | 0.3027 | 0.2999 | 0.0010 | 0.1634 |
| 9 | A | 0.2980 | 0.3015 | 0.0000 | 0.4350 |
| 10 | B | 0.3001 | 0.2976 | 0.0000 | 0.1662 |

Four standard errors are 0.0058. In the lot all ten people are nearer than this to 3/10, in both orders. In the queue and with the committee all ten are farther away. Persons 9 and 10 can never be among the first three: persons 1, 2 and 3 have all arrived after 90 minutes.

Among 5 people there are 10 groups of 2, and each person stands in 4 of them. Among 10 people there are 120 groups of 3, and each person stands in 36: 3/10.

## Tests

- For each number of people up to 7 and each number of places, the test lists all groups. Each person stands in the same number of them, C(n - 1, k - 1).
- The lot with no chance: 5 names in all their 120 orders, with all 60 ways to take 3 slips. In each order each person gets a place in 36 of the 60 ways, and each of the 10 groups comes 6 times.
- In 10 runs of 20,000 rounds each share of the lot lies within 4 standard errors of 3/10, in both orders. With new seeds, a correct program would fail one of the 200 comparisons about once in 80 times. In the queue and with the committee at least 5 of the 10 people are farther away in each run.
- The committee agrees with its exact chances, 0.4349 for a person of group A and 0.1651 for a person of group B. With equal weights each person has 0.3.
- When all people leave home at the same moment, the three who live nearest always get the places.

## Things to change

- Run it with `-weight 1`. The committee now prefers nobody, and its shares are those of a lot.
- Run it with `-late 600`. Each person leaves within ten hours. The queue becomes more even, but person 1 still gets a place in 39 of 100 rounds and person 10 in 22.
- Run it with `-people 6 -places 2`. The program lists all 15 groups, and each person stands in 5 of them.

## What the model leaves out

The people differ only in the way home and in the group. In real life one may need the place more than another, one may have waited for years, and one may not have heard of it. A lot knows nothing about this. The program counts how often each person gets a place. It cannot decide whether equal chances are the right way to share.
