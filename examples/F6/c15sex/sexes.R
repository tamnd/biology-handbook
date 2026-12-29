library(readr)
library(dplyr, warn.conflicts = FALSE)

raw <- read_csv("penguins-raw.csv", show_col_types = FALSE)

# region species-sex
raw |>
  filter(!is.na(`Body Mass (g)`), !is.na(Sex)) |>
  mutate(species = sub(" .*", "", Species)) |>
  group_by(species, Sex) |>
  summarise(birds = n(), mass = mean(`Body Mass (g)`),
            .groups = "drop")
# endregion
