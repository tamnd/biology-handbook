---
title: One analysis, three languages
---

Two people sit at one table with the penguin data. One works in Go, the other in Python, and the paper in front of them was made with R. Each has a slope of the mass over the flipper. If the three numbers agree, what do they know? And if not, who is wrong?

Here is the analysis in R, written another way than before, with `lm` and plain R in place of `dplyr`:

```r file=examples/F6/c15three/slope.R.txt region=whole
library(readr)

raw <- read_csv("penguins-raw.csv", show_col_types = FALSE)
names(raw)[names(raw) == "Flipper Length (mm)"] <- "flipper"
names(raw)[names(raw) == "Body Mass (g)"] <- "mass"
birds <- subset(raw, !is.na(flipper) & !is.na(mass))
line <- lm(mass ~ flipper, data = birds)
slope <- coef(line)[2]
cat(sprintf("%d birds, %.2f g for 1 mm\n", nrow(birds), slope))
```

`names(raw)` is the vector of the column names. The line takes the place where the name is `Flipper Length (mm)` and puts a short name there. `subset` does the work of `filter`, and `&` means "and". In the last line `sprintf` fills numbers into a text, as `fmt.Printf` does in Go.

The same in Python:

```python file=examples/F6/c15three/slope.py.txt region=whole
import numpy as np
import pandas as pd

raw = pd.read_csv("penguins-raw.csv")
birds = raw.rename(columns={"Flipper Length (mm)": "flipper",
                            "Body Mass (g)": "mass"})
birds = birds.dropna(subset=["flipper", "mass"])
slope, start = np.polyfit(birds.flipper, birds.mass, 1)
print(f"{len(birds)} birds, {slope:.2f} g for 1 mm")
```

The Go program is about eight times as long. It reads the table with `encoding/csv`, leaves out the rows with NA, and uses the `fitLine` that you know. All three run on the same file:

```text file=examples/F6/c15three/session.txt region=three
$ go run . penguins-raw.csv
342 birds, 49.69 g for 1 mm
$ python3 slope.py
342 birds, 49.69 g for 1 mm
$ Rscript slope.R
342 birds, 49.69 g for 1 mm
```

@fig:f6-15-three-languages puts equal steps on equal lines. Read it across first and then down.

::: figure fig:f6-15-three-languages {fig=f6-15-three-languages width=1 alt="A table with four rows and three columns with the heads Go, Python and R. Row one, a sheet with rows: the table is read, with csv.NewReader, pd.read_csv or read_csv. Row two, a table with one crossed row: the holes are left out. Row three, a line through points: the line is fitted, with fitLine, np.polyfit or lm. Row four: the answer is 49.69 in each column."}
One analysis in three languages. The words change and the steps do not. Three dots stand for words that are left out here and printed in the listings.
:::

## What is the same, and what is not

The four steps are the same: read, leave out, fit, print. The differences lie in what each language does when you say nothing:

| Question | Go | Python with pandas | R |
| --- | --- | --- | --- |
| Number of the first place | 0 | 0 | 1 |
| Mean of a column with a hole | your rule | skips the hole | NA |
| Order of x and y in the fit | `fitLine(x, y)` | `np.polyfit(x, y, 1)` | `y ~ x` |
| Order of the two results | slope, start | slope, start | start, slope |

The last two rows cause quiet mistakes. In R the mass stands first, and in the two others the flipper does. And `coef(line)[2]` is the slope in R, because the start comes first and because R counts from 1.

## What an agreement shows

The two people have 49.69 three times. Three programs that share no line came to one number. So a slip in one of them, a wrong column or a swapped pair, is now unlikely. For your own work this is a strong test: write the step again in another language, and compare.

An agreement does not show more than that. All three read the same file, left out the same two birds, and asked the same question. If one slope is the wrong question for three species, then it is wrong in three languages.

::: check chk:f6-15-which-is-wrong
A friend repeats the analysis in Python and gets a slope of 0.0153. Your Go program says 49.69. What happened, most likely? Which line of the friend's program do you read first?
:::

## Follow a slope that turns round

::: lab lab:f6-15-beaks (The slope that turns round) {kind=data data=penguins hazard=0 minutes=60 people=none}
*Question.* Do penguins with a longer beak have a deeper beak or a flatter one? The depth is the height of the beak from its upper to its lower edge.

*Your prediction.* Write down the sign of the slope of `depth ~ length` for all birds together. Then write down the sign that you expect within one species.

::: safety
There is no hazard in this activity beyond a screen and a keyboard. Work in a new folder with a copy of the table, so that the raw file stays as it is.
:::

*You need.* A computer with R and the file `penguins-raw.csv` from the folder `data/F6/penguins/extract` of this handbook. R is free. Get it from `r-project.org`. Then start R and type `install.packages(c("readr", "dplyr", "ggplot2"))` once. This fetches the packages, and it can take some minutes. This chapter was made with R 4.6.2, dplyr 1.2.1, readr 2.2.0 and ggplot2 4.0.5.

*Steps.*

1. Type the script below into a file `beak.R` beside the table. The columns are called *culmen* in the raw file, the ridge along the top of the beak.
2. Before you run it, read it aloud. Say "gets", "then" and "is modelled by" at the right places.
3. Run `Rscript beak.R`. Compare the two slopes with your predictions.
4. Change the plus sign of the last formula to a star. Work out the slope of each species.
5. Draw it: take the script of @sec:a-plot-built-in-layers and tie `length` to x and `depth` to y. Make one picture with one line and one with three.

```r file=examples/F6/c15beak/beak.R.txt region=beak
library(readr)
library(dplyr, warn.conflicts = FALSE)

beaks <- read_csv("penguins-raw.csv", show_col_types = FALSE) |>
  rename(length = `Culmen Length (mm)`,
         depth = `Culmen Depth (mm)`) |>
  mutate(species = sub(" .*", "", Species)) |>
  filter(!is.na(length), !is.na(depth))

round(coef(lm(depth ~ length, data = beaks)), 3)
round(coef(lm(depth ~ length + species, data = beaks)), 3)
```

```text file=examples/F6/c15beak/session.txt region=run
$ Rscript beak.R
(Intercept)      length
     20.885      -0.085
     (Intercept)           length speciesChinstrap    speciesGentoo
          10.592            0.200           -1.933           -5.106
```

*Analysis.* The first slope is negative and the second is positive. Look at your two pictures and explain how both can be true. Which species pulls the one line down at its right end?

*What could be wrong.* With the star, two of the six rows are slopes that must be added to the base. If you read them as slopes, you get 0.043 for the chinstrap in place of 0.222.

*Next.* A newspaper prints the first picture under the title "Long beaks are flat beaks". Write two sentences to the editor.
:::
