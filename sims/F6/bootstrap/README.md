# bootstrap

The simulation of F6, Chapter 11. Ten penguins stand for a whole colony. How far may their mean be from the mean of the colony?

## The model

You have one sample and cannot go back for more. The bootstrap draws new samples from the sample itself. Each resample has as many values as the sample, and each value is put back after the draw. So a penguin can come twice, and another one not at all. The spread of the 10,000 means shows how sure the first mean is.

For the mean the answer is known without dice. Over all resamples, the variance of the mean is the variance of the sample divided by n. The variance here has the divisor n and not n - 1.

The sample is ten body masses of gentoo penguins in grams. They come from the table in `data/F6/penguins`, and Chapter 11 uses the same ten.

## Run

```sh
cd sims
go run ./F6/bootstrap -out F6/bootstrap/out
```

Flags: `-values`, a sample of your own with commas; `-file`, a text file with one value on each line; `-what` (mean), and it can be `median` or `largest`; `-rounds` (10000), the number of resamples; `-seed` (20270101); and `-out`. With no `-out`, the program prints the result and writes no file.

## Output

- `result.txt`: the result with a picture made of signs.
- `resamples.csv`: the mean of each resample.
- `bars.csv`: how many of the means lie in each of twelve steps.
- `summary.json`: the main numbers.

| | From 10,000 resamples | Exact |
| --- | --- | --- |
| Mean of the means | 4,974.0 g | 4,975 g |
| Variance of the means | 25,407.1 g² | 255,125 / 10 = 25,512.5 g² |
| Standard deviation of the means | 159.4 g | 159.7 g |

Of the 10,000 means, 95 of 100 lie from 4,665 to 5,290 g.

## Tests

- For seven small samples of up to 6 values, the test writes down all n^n resamples. The variance of their means is exactly the variance of the sample divided by n, in whole numbers with no rounding.
- With dice, for samples of 2, 10 and 60 values and 40,000 resamples each, the variance of the means is within 4 standard errors of the exact one.
- The largest of ten values comes again in 1 - 0.9^10 = 65.1 percent of the resamples, and no resample has a larger one.
- The ten masses stand in the table of the penguins.

## Things to change

- Run it with `-rounds 100000`. The variance comes nearer to 25,512.5. It does not go to zero, because more resamples do not bring more penguins.
- Run it with `-what largest`. In 65.2 percent of the resamples the largest mass is 5,800 g again, and it is never more. The bootstrap cannot say that the colony has heavier birds.
- Run it with `-values` and ten numbers of your own.

## What the model leaves out

The bootstrap takes the sample as a picture of the colony. When the sample is not a fair one, for example when only the tame birds came to the scales, each resample has the same fault. With ten values the picture is rough. The spread also comes out a little small, because the variance of a sample with the divisor n is below that of the colony on average.
