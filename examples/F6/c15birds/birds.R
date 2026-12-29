# region clean
library(readr)
library(dplyr, warn.conflicts = FALSE)

raw <- read_csv("penguins-raw.csv", show_col_types = FALSE)

birds <- raw |>
  rename(flipper = `Flipper Length (mm)`,
         mass = `Body Mass (g)`) |>
  mutate(species = sub(" .*", "", Species)) |>
  select(species, flipper, mass) |>
  filter(!is.na(flipper), !is.na(mass))

head(birds, 3)
# endregion
stopifnot(nrow(raw) == 344, nrow(birds) == 342)
