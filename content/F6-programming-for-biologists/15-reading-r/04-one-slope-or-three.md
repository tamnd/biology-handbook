---
title: One slope or three
---

Put two birds side by side, a chinstrap penguin and a gentoo penguin, each with a flipper of 205 mm. The line of the last section has one answer for both, because it does not see the species: about 4,405 g. Would you expect the same mass for both? The gentoo is the heavier bird. If you suspect this, you have two more questions, and R has a sign for each.

## A plus sign: three lines side by side

The first question: is one species heavier than another at the same flipper length? Add the species to the right side.

```r file=examples/F6/c15birds/shifted.R.txt region=shifted
shifted <- lm(mass ~ flipper + species, data = birds)
round(coef(shifted), 1)
```

```text file=examples/F6/c15birds/session.txt region=shifted
$ Rscript shifted.R
     (Intercept)          flipper speciesChinstrap    speciesGentoo
         -4031.5             40.7           -206.5            266.8
```

The plus sign does not add a number to a word. Read it as "and": the mass is modelled by the flipper and the species. The result is three lines with one common slope of 40.7 g for 1 mm, each moved up or down by its own amount.

But where are the three? The output names Chinstrap and Gentoo, and the Adélie is missing. R has made it the *base*, because its name comes first in the alphabet. The two other rows are differences from the base:

| Species | Start of its line | g at 205 mm |
| --- | --- | --- |
| Adelie | -4031.5 | 4,312 |
| Chinstrap | -4031.5 - 206.5 = -4238.0 | 4,105.5 |
| Gentoo | -4031.5 + 266.8 = -3764.7 | 4,578.8 |

So at the same flipper length a gentoo is heavier than a chinstrap by about 473 g, by this model.

## A star: three slopes

The second question goes further: does the mass rise with the flipper equally fast in each species? For this the lines must be free to have different slopes. This is the line from the opening page, drawn at the right of @fig:f6-15-one-or-three. It says: *the mass is modelled by the flipper length, with a start and a slope for each species*.

```r file=examples/F6/c15birds/three.R.txt region=three
three <- lm(mass ~ flipper * species, data = birds)
round(cbind(estimate = coef(three), confint(three)), 1)
```

```text file=examples/F6/c15birds/session.txt region=three
$ Rscript three.R
                         estimate   2.5 %  97.5 %
(Intercept)               -2535.8 -4265.8  -805.9
flipper                      32.8    23.7    41.9
speciesChinstrap           -501.4 -3498.1  2495.4
speciesGentoo             -4251.4 -7059.1 -1443.8
flipper:speciesChinstrap      1.7   -13.7    17.2
flipper:speciesGentoo        21.8     8.1    35.4
```

The star does not multiply. `flipper * species` is short for `flipper + species + flipper:species` [@rformula2026]. The part with the colon is new. It lets the slope depend on the species. The function `cbind` puts columns side by side, and `confint` gives the two ends of a 95 percent [[confidence-interval]] for each row.

::: figure fig:f6-15-one-or-three {fig=f6-15-one-or-three width=1 alt="Two plots of the same 342 penguins, flipper length from 170 to 230 mm to the right and body mass from 3,000 to 6,000 g upwards. Left, one dark line through all points, 49.7 g for 1 mm. Right, three lines, each only as long as its species: Adelie 32.8, Chinstrap 34.6 and Gentoo 54.6 g for 1 mm. The Gentoo line is the steepest."}
One star in the formula makes the difference between these two pictures. The numbers at the right are slopes in g for 1 mm.
:::

## Read the table row by row

Six rows, two for each species. The rule is the same as before: the plain rows are the base, and each row with a name in it is a difference from the base.

- `flipper`, 32.8: the slope *for the Adélie*. It is not a slope for all birds.
- `flipper:speciesChinstrap`, 1.7: how much steeper the chinstrap line is. Its slope is 32.8 + 1.7, about 34.5 g for 1 mm.
- `flipper:speciesGentoo`, 21.8: the same for the gentoo. Its slope is 32.8 + 21.8 = 54.6 g for 1 mm.

@fig:f6-15-reading-rows draws this for birds whose flippers differ by 10 mm.

::: figure fig:f6-15-reading-rows {fig=f6-15-reading-rows width=1 alt="Three bars show how much heavier a bird is, on the mean, when its flipper is 10 mm longer. Each bar begins with the same grey piece of 328 g, the row flipper of the table. The Adelie bar ends there. The Chinstrap bar has 17 g more, 346 g in all. The Gentoo bar has 218 g more, 546 g in all."}
A row with a colon is a piece that is added to the base. No row of the table holds the slope of the gentoo penguin: you add it up yourself. The sums use more digits.
:::

Can you trust this way of reading? Test it. Take the gentoos out of the table and fit a line through them and no other bird:

```r file=examples/F6/c15birds/gentoo.R.txt region=gentoo
gentoo <- filter(birds, species == "Gentoo")
round(coef(lm(mass ~ flipper, data = gentoo)), 1)
```

```text file=examples/F6/c15birds/session.txt region=gentoo
$ Rscript gentoo.R
(Intercept)     flipper
    -6787.3        54.6
```

The slope is 54.6 again. The start agrees too, up to the rounding: -2535.8 - 4251.4 = -6787.2.

Now the two right columns. For the gentoo the difference in slope lies between 8.1 and 35.4, so the data speak for a steeper line. For the chinstrap it lies between -13.7 and 17.2. Zero is inside, and so are 10 and -10. Do not say that the two slopes are equal. Say that these 68 chinstraps cannot tell.

The row `speciesGentoo`, -4251.4, is a trap. It does not say that a gentoo is four kilograms lighter. It is the difference at a flipper of 0 mm, where no bird lives.

## Why the one line is steeper than two of the three

Look at the left plot again. The one slope is 49.7, and with a common slope for lines side by side it was 40.7. The birds are the same. Where do the other 9 g come from?

The gentoos have longer flippers, and they are also heavier at the same flipper length. A line that does not see the species must climb from the two small kinds at the lower left to the large kind at the upper right. So its slope mixes two things: how mass changes with the flipper within a species, and how the species differ from each other. The species is a [[lurking-variable]] here, and a star or a plus brings it into the light.

Neither number is false. They answer different questions, and the formula says which. One more limit holds for both. The slope compares birds with other birds. No penguin in this table was measured twice, so no slope here says how much weight one bird gains while it grows.

::: check chk:f6-15-read-a-row
In another study with the same formula the row `flipper` says 30 and the row `flipper:speciesGentoo` says -12, both in g for 1 mm, an example with made-up numbers. What is the slope for the gentoo? Is the line of the gentoo falling?
:::
