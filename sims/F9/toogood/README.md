# toogood

The simulation of F9, Chapter 7. Can counts of peas be too good? The program compares gardeners who count a fixed number of seeds with gardeners who stop when the ratio looks right.

## The model

The true ratio is 3 to 1 for everybody, and chance decides about each seed. There are 10,000 gardeners of each kind, and each makes 7 crosses, as many as Mendel's crosses with one character.

- **Fixed.** The gardener counts 200 seeds for each cross and stops there.
- **Stopping.** The gardener sows 40 seeds, counts them, and calculates X2 (chi-square). When X2 is 0.2 or less, the ratio looks right, and the cross is finished. If not, 40 more seeds are sown and all seeds are counted together. After 5 sowings the cross ends in any case.

X2 is the distance between the counts and the ratio. For each class, take the counted number minus the expected number, square it, and divide it by the expected number. Then add the classes. For a fixed number of seeds the mean of X2 is k - 1, where k is the number of classes. Here k is 2, so the mean is 1.

## Run

```sh
cd sims
go run ./F9/toogood -out F9/toogood/out
```

Flags, the numbers that you may change: `-ratio` (3:1), the true ratio; `-sowing` (40), the seeds of one sowing; `-most` (5), the number of sowings; `-stop` (0.2), the X2 at which the ratio looks right; `-crosses` (7); `-sum` (2.14), the sum of X2 to compare with; `-gardens` (10000), the gardeners of each kind; `-seed` (20270101), the start of the random numbers; and `-out`. With no `-out`, the program prints the result.

The number 2.14 is the sum of X2 over the seven crosses with one character in Mendel's paper of 1866. A test calculates it from his counts.

## Output

- `result.txt`: the result in words.
- `sums.csv`: how many gardeners of each kind have a sum of X2 from 0 to 1, from 1 to 2, and so on.
- `sowings.csv`: after how many sowings the crosses ended.
- `summary.json`: the main numbers.

| | Fixed | Stopping |
| --- | --- | --- |
| Mean X2 of one cross | 1.00 | 0.56 |
| Mean sum of X2 over 7 crosses | 7.02 | 3.93 |
| Gardeners in 100 with a sum of 2.14 or less | 4.7 | 36.8 |
| Mean number of seeds for one cross | 200.0 | 105.6 |
| Seeds of the first class, in 100 | 75.01 | 74.96 |

The exact mean for the gardener who stops is 0.57. Nobody wrote a false number, and the true ratio is the same for all.

## What a fit that is too good can show, and what it cannot

It can show that the counts lie closer to the ratio than honest chance would put them. It cannot show why. Stopping at the wished moment is one possible cause, and the program shows that it is enough to make the sums smaller. Other causes are possible too, for example a doubtful seed that is put where it is missing. A small sum also comes by chance: 4.7 of 100 honest gardeners have one of 2.14 or less. So the program does not say what Mendel did, and it does not say that he cheated. Nobody can read this from X2.

It also says nothing against the ratio. The ratio is right in both columns.

## Tests

- X2 of Mendel's seven crosses, calculated from his counts, adds up to 2.14.
- For four ratios and for 1 to 6 seeds, the test goes through every possible sequence of seeds. The mean of X2 is k - 1 within 1e-12.
- In 20,000 crosses with a fixed number of seeds, the mean of X2 is 1, 2 and 3 for two, three and four classes, within 4 standard errors.
- For the gardener who stops, the test adds up all cases exactly, for three values of `-stop`. The runs agree within 4 standard errors, and each exact mean is below 1. With new seeds, a correct program fails one comparison about once in 16,000 times.
- The share of honest gardeners with a sum of 2.14 or less is 0.0487, counted exactly. The test found 0.0487 in 10,000 gardeners, and it may be off by 4 standard errors, 0.0086.
- The gardener who stops does not bend the ratio over all her seeds.

## Things to change

- Run it with `-most 1`. Now nobody can choose the moment. Both means are close to 1 again: 0.99 and 1.01.
- Run it with `-most 20`. More chances to stop make the counts better still: the mean for the gardener who stops falls to 0.30.
- Run it with `-ratio 9:3:3:1`. There are four classes, and the mean for the fixed number is 2.99, close to 4 - 1 = 3. Four classes seldom all look right at the same time, so the gardener who stops gains little: 2.85.

## What the model leaves out

Each seed is sorted without a mistake, and each cross is printed. Mendel's crosses had other numbers of plants, from 580 to 8,023. The mean of X2 does not depend on this number. The rule of the gardener who stops is made up. No document says that Mendel had such a rule.
