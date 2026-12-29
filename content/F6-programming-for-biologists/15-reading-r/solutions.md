---
title: Solutions
---

## Are you ready?

::: answer chk:f6-15-ready
1. 0, 1 and 2.
2. Nobody weighed the bird, so its mass is unknown and not zero. A zero pulls the mean down.
3. The slope says how much the mass rises when the length rises by one unit. Its unit is g for 1 mm.
4. The squares of the vertical distances from the points to the line.
:::

## Check yourself

::: answer chk:f6-15-heavier-bird
`[1] 3933.333`, then `[1] 3750`, then the three differences -183.3333, -133.3333 and 316.6667. The heavy third bird lifts the mean, so the first two lie below it now.
:::

::: answer chk:f6-15-no-filter
Adelie 152 and NA, Chinstrap 68 and `3733.`, Gentoo 124 and NA. Two species have one bird each without a mass, and one hole is enough for `mean`. The chinstraps have no hole.
:::

::: answer chk:f6-15-in-kg
Both are divided by 1,000: about -5.78 and 0.0497. The slope is in kg for 1 mm now. The line is the same.
:::

::: answer chk:f6-15-read-a-row
30 - 12 = 18 g for 1 mm. The line of the gentoo rises, less steeply than the line of the base.
:::

::: answer chk:f6-15-lines-only
Three lines with their grey bands. Nobody sees any more how many birds there are, how far they lie from the lines, and that a chinstrap of 2,700 g stands far below the others.
:::

::: answer chk:f6-15-which-is-wrong
The friend has the two variables the other way round: 0.0153 is the slope of `flipper ~ mass`, in mm for 1 g. Read the line with `np.polyfit` first. The flipper must stand first in it.
:::

## Recall

::: answer chk:f6-15-recall
1. The machine stores 0.1 as a binary number that is near 0.1 and not equal to it. Ask whether the difference is smaller than a small limit.
2. The slices share one row of boxes, so the change shows in both.
3. A case that you worked out by hand, or a value that another method gave.
4. Each row is one observation, each column is one variable, and each cell holds one value.
5. The distance from the first tick to the value, divided by the distance between the first and the last tick.
6. Of many intervals that are made in this way, about 95 in 100 contain the true value.
7. Many years with much ice cream have hot days, and people swim on hot days. The heat is the lurking variable.
:::

## Problems

::: answer exr:f6-15-read-aloud
1. `lengths` gets the three values 41, 38 and 52. 2. The second of them, 38. 3. Take `raw`, then keep the gentoo rows, then show the first five. 4. Fit a line in which the wing is modelled by the age, with the table `sparrows`.
:::

::: solution exr:f6-15-read-aloud
The words "gets", "then" and "is modelled by" stand for `<-`, `|>` and `~`. The two equals signs in line 3 ask a question, as in Go. In line 4 the names `wing` and `age` must be columns of `sparrows`.
:::

::: answer exr:f6-15-places
1. 9. 2. 72 144 216 288. 3. 7.5. 4. `numeric(0)`. In Go, `days[3]` is 12, and `days[0]` is 3.
:::

::: solution exr:f6-15-places
Place 3 counted from 1 is the third value, 9. The product works on each place: 3 × 24 = 72 and so on, the days in hours. The sum is 30, and 30 / 4 = 7.5. Place 0 does not exist in R. The lines 1 and 4 differ from Go, because Go counts from 0.
:::

::: answer exr:f6-15-sentence-to-formula
1. `eggs ~ mother_mass`. 2. `height ~ light + water`. 3. `heart_rate ~ temperature * kind`.
:::

::: solution exr:f6-15-sentence-to-formula
What is modelled stands on the left. "And" is a plus sign. "With a slope for each" is the star. `height ~ light * water` is a fair answer to 2 only if you mean that light helps more when there is more water.
:::

::: answer exr:f6-15-ten-millimetres
About 3,660 g and 5,151 g. For the chick -812 g, which cannot be.
:::

::: solution exr:f6-15-ten-millimetres
49.69 × 190 = 9441.1, and 9441.1 - 5780.83 = 3660.3 g. 49.69 × 220 = 10931.8, and the result is 5151.0 g. 49.69 × 100 = 4969, and the result is -811.8 g. The table holds adults with flippers from 172 to 231 mm. A chick lies far outside, and it is another kind of body too.
:::

::: answer exr:f6-15-strangers-pipe
2. The last line keeps only two columns. Write `select(Species, Sex, kg)`. 3. From the line `arrange(desc(kg))`.
:::

::: solution exr:f6-15-strangers-pipe
Take the table. Then keep the birds of Dream Island with a known sex, and make a column `kg` from the mass in g. Then put the rows into packets by species and sex, and turn each packet into one row with its mean. Then sort the rows with the largest first, and keep two columns. `desc` stands for "descending". The male means of 4.05 and 3.94 kg belong to the Adélie and to the chinstrap, and you can say so only after the change.
:::

::: answer exr:f6-15-species-first
3,700.7 g, 3,733.1 g and 5,076.1 g, the means of the table in @sec:a-data-frame-and-a-pipe.
:::

::: solution exr:f6-15-species-first
With no length on the right side the start is the mean of the base, the Adélie. The two others are differences: 3700.7 + 32.4 = 3733.1 and 3700.7 + 1375.4 = 5076.1. The true third mean is 5,076.0 g, and the last digit is an effect of rounding. Without the start there is no base, and each row holds the mean itself:

```text file=examples/F6/c15species/session.txt region=no-start
$ Rscript nostart.R
   speciesAdelie speciesChinstrap    speciesGentoo
          3700.7           3733.1           5076.0
```
:::

::: answer exr:f6-15-soil-in-the-trays
1. The second and the fifth. 2. It used the two values again and again: 10, 20, 10, 20, 10, 20. 3. `soil <- c(10, 10, 10, 20, 20, 20)`.
:::

::: solution exr:f6-15-soil-in-the-trays
Plant 2 stands in tray 1, so it is 38 - 10 = 28 mm high and not 18. Plant 5 stands in tray 2, so it is 60 - 20 = 40 mm high and not 50. The others are right by luck. R repeats a short vector until it is as long as the other one [@rintro2026]. For a single number, such as a mean, this is what you want. Here two goes into six without a rest, so R saw nothing strange.
:::

::: answer exr:f6-15-the-square
1. Two and three. 2. It keeps the calculation inside from being read as a formula. 3. 32.0 cm².
:::

::: solution exr:f6-15-the-square
In a formula `^` does not mean a power, so `width + width^2` becomes `width`, and the square is lost without a message. The second fit gives 0.2 - 0.1386 × 4 + 2.0214 × 16 = 0.2 - 0.554 + 32.343 = 31.99 cm². The measured value is 31.8 cm². The number of coefficients is the best test: one that you asked for is not there.
:::

::: answer exr:f6-15-orange-trees
1. The trunk line rises by 0.107 mm a day, about 39 mm a year. 2. Five trees. The interval would be too narrow. 3. `circumference ~ age * Tree`, with ten coefficients.
:::

::: solution exr:f6-15-orange-trees
0.107 × 365 = 39.1 mm. Each tree was measured seven times, and 5 × 7 = 35. Seven looks at one tree are not seven trees: a thick tree is thick each time. `lm` counts 35 separate witnesses and is too sure of itself. With a star each of the five trees has a start and a slope, so there are ten coefficients.
:::

::: answer exr:f6-15-where-is-the-colour
1. Three. 2. One. 3. Three. 4. None.
:::

::: solution exr:f6-15-where-is-the-colour
The line layer makes one line for each group that it sees. In 1 it takes the groups from the first line, in 3 from its own `aes`. In 2 only the points know of the species. In 4 there is no line layer, and the picture shows points in three colours.
:::

::: answer exr:f6-15-from-go-to-r
```r file=examples/F6/c15sex/sexes.R.txt region=species-sex
raw |>
  filter(!is.na(`Body Mass (g)`), !is.na(Sex)) |>
  mutate(species = sub(" .*", "", Species)) |>
  group_by(species, Sex) |>
  summarise(birds = n(), mass = mean(`Body Mass (g)`),
            .groups = "drop")
```
:::

::: solution exr:f6-15-from-go-to-r
`group_by` with two names makes one packet for each pair, as the joined text did in the map. The output has six rows, with 73, 73, 34, 34, 58 and 61 birds, 333 in all.
:::

::: answer exr:f6-15-judge-the-claim
The sentence claims more than the data show, because the interval contains 0.
:::

::: solution exr:f6-15-judge-the-claim
The difference may be 17 g for 1 mm in one direction or 14 in the other. Better: "Our 68 chinstraps and 151 Adélies do not show whether the slopes differ. The difference is 1.7 g for 1 mm, with a 95 percent confidence interval from -13.7 to 17.2." Do not write that the slopes are equal either.
:::

::: answer exr:f6-15-two-ways-to-lose
A and B agree with 4,201.8 g. C gives 4,177.4 g.
:::

::: solution exr:f6-15-two-ways-to-lose
A and B both take the mean of 342 birds. C shares the same sum among 344: 4201.8 × 342 / 344 = 4177.4 g. The two false zeros cost 24 g. A and B differ in what follows: after A the two birds are gone from each later step, and after B they are still in the table.
:::

::: answer exr:f6-15-weighted-slope
3. 49.69 g for 1 mm, with weights of about 22 and 78 percent.
:::

::: hint exr:f6-15-weighted-slope
Write $x - \bar x = (x - \bar x_s) + (\bar x_s - \bar x)$, where $\bar x_s$ is the mean of the species. When you square and add over the birds of one species, the mixed product has the factor $\sum (x - \bar x_s)$. How large is this sum? For the last step, 14,953 × 40.705 + 52,473 × 52.245 is about 3,350,100, and the weights add up to 67,426.
:::

::: answer exr:f6-15-a-paper-of-your-own
Your own. It should hold one sentence for the formula, the base group, the meaning of one row, and two counts of rows.
:::

::: hint exr:f6-15-a-paper-of-your-own
Many journals ask for a section on data and code near the end of a paper. Look there for the address of an archive. Search the script for `~` first, then for `filter`, `subset`, `na.omit` and `na.rm`. If a name in the formula says nothing to you, look in the README of the data.
:::
