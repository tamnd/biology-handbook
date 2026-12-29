# sample

The simulation of F11, Chapter 8. A study compares treated mice with other mice. Can a better plan give the same answer with fewer animals?

## The model

The mice are invented, and no animal was used. Each value has variance 1 in its group. There are two plans:

- **Independent mice.** The mice of the two groups have nothing to do with each other. With n mice in each group, the variance of the difference of the two means is 2/n.
- **Partners.** Each pair has two mice from the same litter, one in each group. The values of two litter mates have the correlation r. The variance of the difference is 2(1 - r)/n.

So partners need only 1 - r times as many mice for the same precision. With r = 0.6, a plan with 40 mice in each group becomes a plan with 16.

The program draws each value as a part that the litter shares and a part of its own, both from a normal curve. It plays 100,000 studies for each row and compares the variance with the formula. Then it works out the chance that Student's t test finds a true effect of one standard deviation, when it is wrong 5 times in 100 without an effect.

## Run

```sh
cd sims
go run ./F11/sample -out F11/sample/out
```

Flags, the numbers that you may change: `-mice` (40), the independent mice in each group; `-r` (0.6), the correlation between litter mates; `-effect` (1), the true effect in standard deviations; `-studies` (100000); `-seed` (20270101), the start of the random numbers; and `-out`. With no `-out`, the program prints the result.

## Output

- `result.txt`: the result in words and two tables.
- `variance.csv`: the variance by the formula and in the draws, and the mice that partners need.
- `chance.csv`: the chance to find the effect for 4, 8, 16 and 32 mice in each group.
- `summary.json`: the main numbers.

| Plan with 40 mice in each group | r | Variance by the formula | In the draws | Partners needed in each group |
| --- | --- | --- | --- | --- |
| Independent | 0 | 0.05000 | 0.05008 | 40 |
| Partners | 0 | 0.05000 | 0.05022 | 40 |
| Partners | 0.2 | 0.04000 | 0.04019 | 32 |
| Partners | 0.4 | 0.03000 | 0.02992 | 24 |
| Partners | 0.6 | 0.02000 | 0.01991 | 16 |
| Partners | 0.8 | 0.01000 | 0.00991 | 8 |

A study with too few mice will probably miss the effect, and then all its mice were used for nothing:

| Mice in each group | Independent mice find the effect | Partners with r = 0.6 find it |
| --- | --- | --- |
| 4 | 22 in 100 | 34 in 100 |
| 8 | 46 in 100 | 77 in 100 |
| 16 | 78 in 100 | 99 in 100 |
| 32 | 98 in 100 | over 99 in 100 |

**The price of few pairs.** By the formula 5 pairs are as precise as 12.5 independent mice in each group. But the test must also learn the spread, and it has 5 differences for this, with 4 degrees of freedom. With 12 independent mice in each group it has 22. So 5 pairs find the effect in 48 of 100 studies, and the 12 independent mice in 65. It takes 7 pairs to do as well. For the plan with 40 mice the price is smaller: 18 pairs, where the formula says 16.

## Tests

- 40 independent mice become 40, 32, 24, 16 and 8 for r = 0, 0.2, 0.4, 0.6 and 0.8, in fractions with no rounding.
- The values of 200,000 pairs have variance 1 and correlation r, within 4 standard errors.
- The variance over 50,000 studies agrees with both formulas in 18 cases. It may be off by 4 standard errors, 2.5 percent. The largest distance was 0.99 percent. With new seeds, a correct program would fail one of the cases about once in 900 times.
- The limits of the t test agree with printed tables for six numbers of degrees of freedom, and with exact formulas for 1 and 2.
- The chance to find the effect agrees with 40,000 studies that are played and tested, in 16 cases. With no effect it is 5 in 100. As in the textbooks, 17 independent mice in each group are the first to reach 80 in 100.
- Pairs with r = 0 are a little worse than independent mice of the same number, for all sizes that the test tries.

## Things to change

- Run it with `-r 0`. The litter mates are no more alike than strangers. Partners save nothing, and with 4 mice in each group they find the effect in 17 of 100 studies and not in 22.
- Run it with `-r 0.8`. By the formula 8 pairs are now enough, and the test needs 10.
- Run it with `-effect 0.5`. The effect is half as large, and 16 independent mice in each group find it in 28 of 100 studies.

## What the model leaves out

Nobody knows r before the study. A team takes it from earlier studies, and it can be wrong. Not each litter has two mice that fit together. The program has two groups, one value for each mouse and normal curves, and no mouse falls ill or drops out. It counts mice and does not know what a mouse feels. It cannot decide whether the study is worth the life of any animal.
