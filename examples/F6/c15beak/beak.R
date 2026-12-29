# region beak
library(readr)
library(dplyr, warn.conflicts = FALSE)

beaks <- read_csv("penguins-raw.csv", show_col_types = FALSE) |>
  rename(length = `Culmen Length (mm)`,
         depth = `Culmen Depth (mm)`) |>
  mutate(species = sub(" .*", "", Species)) |>
  filter(!is.na(length), !is.na(depth))

round(coef(lm(depth ~ length, data = beaks)), 3)
round(coef(lm(depth ~ length + species, data = beaks)), 3)
# endregion
stopifnot(nrow(beaks) == 342)
own <- sapply(split(beaks, beaks$species),
              function(b) coef(lm(depth ~ length, data = b))[2])
stopifnot(all(round(own, 2) == c(0.18, 0.22, 0.20)) ||
          all(own > 0.17 & own < 0.23))
