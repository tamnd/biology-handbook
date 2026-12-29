library(readr)
library(dplyr, warn.conflicts = FALSE)

raw <- read_csv("penguins-raw.csv", show_col_types = FALSE)

# region stranger
raw |>
  filter(Island == "Dream", !is.na(Sex)) |>
  mutate(kg = `Body Mass (g)` / 1000) |>
  group_by(Species, Sex) |>
  summarise(kg = mean(kg), .groups = "drop") |>
  arrange(desc(kg)) |>
  select(Sex, kg)
# endregion
