---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Most problems need paper and no computer. Write your answer down before you run anything.

::: exercise exr:f6-15-read-aloud {level=1 kind=context}
Write each line as one sentence in plain words.

1. `lengths <- c(41, 38, 52)`
2. `lengths[2]`
3. `raw |> filter(species == "Gentoo") |> head(5)`
4. `lm(wing ~ age, data = sparrows)`
:::

::: exercise exr:f6-15-places {level=1 kind=computation}
In R, `days <- c(3, 6, 9, 12)`. Predict what each line prints.

1. `days[3]`
2. `days * 24`
3. `mean(days)`
4. `days[0]`

Which of the four has another answer in Go with the same number between the brackets, and what is it?
:::

::: exercise exr:f6-15-sentence-to-formula {level=1 kind=context}
Turn each sentence into a model formula. Choose clear names for the columns.

1. The number of eggs in a nest is modelled by the mass of the mother.
2. The height of a seedling is modelled by its light and its water.
3. The heart rate of an animal is modelled by the temperature, with a slope for each kind of animal.
:::

::: exercise exr:f6-15-ten-millimetres {level=1 kind=estimation}
Use the line -5780.83 + 49.69 × flipper. What mass does it give for a flipper of 190 mm, and what for 220 mm? About what mass does it give for a chick with a flipper of 100 mm? Do you believe the third number?
:::

::: exercise exr:f6-15-strangers-pipe {level=2 kind=data}
This piece stands in the script of another person. `raw` is the table of the penguins.

```r file=examples/F6/c15sex/stranger.R.txt region=stranger
raw |>
  filter(Island == "Dream", !is.na(Sex)) |>
  mutate(kg = `Body Mass (g)` / 1000) |>
  group_by(Species, Sex) |>
  summarise(kg = mean(kg), .groups = "drop") |>
  arrange(desc(kg)) |>
  select(Sex, kg)
```

```text file=examples/F6/c15sex/session.txt region=stranger
$ Rscript stranger.R
# A tibble: 4 × 2
  Sex       kg
  <chr>  <dbl>
1 MALE    4.05
2 MALE    3.94
3 FEMALE  3.53
4 FEMALE  3.34
```

1. Write each line of the pipe as one sentence.
2. Dream Island has Adélie and chinstrap penguins in this table. Why can nobody say from the output which row is which species? Change one line.
3. How do you know that the rows are in falling order without reading the numbers?
:::

::: exercise exr:f6-15-species-first {level=2 kind=computation}
The right side of a formula can be a species and nothing else:

```r file=examples/F6/c15species/species.R.txt region=species
round(coef(lm(mass ~ species, data = birds)), 1)
```

```text file=examples/F6/c15species/session.txt region=run
$ Rscript species.R
     (Intercept) speciesChinstrap    speciesGentoo
          3700.7             32.4           1375.4
```

Work out the mean mass of each species from the three numbers. Which table of this chapter confirms them? What would the output be with `mass ~ species - 1`?
:::

::: exercise exr:f6-15-soil-in-the-trays {level=2 kind=data}
Six seedlings were measured from the bottom of their trays. The first three stand in tray 1 with 10 mm of soil, the last three in tray 2 with 20 mm. A student subtracts the soil (made-up numbers, in mm):

```r file=examples/F6/c15recycle/pots.R.txt region=pots
# Heights in mm of six seedlings, and the soil in their trays.
heights <- c(41, 38, 52, 47, 60, 55)
soil <- c(10, 20)
heights - soil
```

```text file=examples/F6/c15recycle/session.txt region=run
$ Rscript pots.R
[1] 31 18 42 27 50 35
```

1. Which two of the six results are wrong?
2. What did R do with the short vector? Why was there no message?
3. Write the vector `soil` that gives the right answer.
:::

::: exercise exr:f6-15-the-square {level=2 kind=computation}
The area of a leaf grows with the square of its width. A student fits this twice (made-up numbers):

```r file=examples/F6/c15square/square.R.txt region=square
width <- c(1, 2, 3, 4, 5)       # leaf width in cm
area <- c(2.1, 7.9, 18.2, 31.8, 50.1)  # leaf area in cm^2
coef(lm(area ~ width + width^2))
coef(lm(area ~ width + I(width^2)))
```

```text file=examples/F6/c15square/session.txt region=run
$ Rscript square.R
(Intercept)       width
     -13.95       11.99
(Intercept)       width  I(width^2)
  0.2000000  -0.1385714   2.0214286
```

1. Both formulas ask for a square. How many coefficients does each fit have?
2. What does `I(...)` do?
3. Use the second fit to work out the area of a leaf 4 cm wide. The table says 31.8 cm².
:::

::: exercise exr:f6-15-orange-trees {level=2 kind=data}
R brings a table of five orange trees with it. The age is in days, and the circumference of the trunk is in mm [@rorange2026].

```r file=examples/F6/c15orange/orange.R.txt region=orange
head(Orange, 3)
line <- lm(circumference ~ age, data = Orange)
round(coef(line), 3)
```

```text file=examples/F6/c15orange/session.txt region=run
$ Rscript orange.R
  Tree age circumference
1    1 118            30
2    1 484            58
3    1 664            87
(Intercept)         age
     17.400       0.107
```

1. Say in words what 0.107 means. How much does a trunk gain in a year of 365 days, by this line?
2. The table has 35 rows. How many trees are there, and what does this mean for a confidence interval that `lm` would give?
3. Write a formula that gives each tree a slope of its own. How many coefficients will it have?
:::

::: exercise exr:f6-15-where-is-the-colour {level=2 kind=context}
Say for each piece of code how many lines the picture has. `birds` holds three species.

1. `ggplot(birds, aes(flipper, mass, colour = species)) + geom_smooth(method = "lm")`
2. `ggplot(birds, aes(flipper, mass)) + geom_smooth(method = "lm") + geom_point(aes(colour = species))`
3. `ggplot(birds, aes(flipper, mass)) + geom_smooth(aes(colour = species), method = "lm")`
4. `ggplot(birds, aes(flipper, mass, colour = species)) + geom_point()`
:::

::: exercise exr:f6-15-from-go-to-r {level=2 kind=computation}
This piece of Go uses the penguins of Chapter 7. Birds without a known sex were left out before.

`for _, bird := range birds { name := bird.species + " " + bird.sex; sum[name] += bird.mass; n[name]++ }`

Write a pipe in R that starts from `raw` and gives the number of birds and the mean mass for each species and sex.
:::

::: exercise exr:f6-15-judge-the-claim {level=2 kind=context}
A summary says that in the chinstrap the mass rises faster with the flipper than in the Adélie, by 1.7 g for 1 mm. The 95 percent confidence interval of this difference is from -13.7 to 17.2. Judge the sentence, and write a better one.
:::

::: exercise exr:f6-15-two-ways-to-lose {level=2 kind=data}
Three scripts start from the raw table with 344 rows. Script A calls `filter(!is.na(mass))` and then takes `mean(mass)`. Script B takes `mean(mass, na.rm = TRUE)` with no filter. Script C turns each NA into 0 first. Which of them agree? Two of the 344 masses are missing, and the mean of the others is 4,201.8 g. Work out the result of script C.
:::

::: exercise exr:f6-15-weighted-slope {level=3 kind=derivation}
The slope of a line of least squares is $S_{xy} / S_{xx}$. Here $S_{xx}$ is the sum of the squares $(x - \bar x)^2$, and $S_{xy}$ is the sum of the products $(x - \bar x)(y - \bar y)$. Split each distance from the common mean into two steps: from the bird to the mean of its species, and from there to the common mean.

1. Show that $S_{xx}$ is a sum of a part within the species and a part between them, and that the same holds for $S_{xy}$.
2. Show that the slope through all birds is a weighted mean of the slope within and the slope between, with the two parts of $S_{xx}$ as weights.
3. For the penguins the parts of $S_{xx}$ are 14,953 within and 52,473 between, in mm². The two slopes are 40.705 and 52.245 g for 1 mm. Check that you get 49.69.
:::

::: exercise exr:f6-15-a-paper-of-your-own {level=3 kind=context}
Find an open paper of ecology or animal behaviour that gives its R script and its data. Copy out one model formula. Write its sentence, name the base group if there is one, and say what one row of the table is. Then find the place where rows are left out. If the script says how many, compare with the paper. Send nothing to anyone.
:::
