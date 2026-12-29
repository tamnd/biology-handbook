# The answers to the small questions in the sections.
masses <- c(3750, 3800, 3250)
masses[masses > 3700]
mean(c(3750, 3800, 4250))
c(3750, 3800, 4250) - mean(c(3750, 3800, 4250))

library(readr)
library(dplyr, warn.conflicts = FALSE)
raw <- read_csv("penguins-raw.csv", show_col_types = FALSE)
holes <- raw |>
  rename(flipper = `Flipper Length (mm)`,
         mass = `Body Mass (g)`) |>
  mutate(species = sub(" .*", "", Species))
# The groups without the line filter.
holes |>
  group_by(species) |>
  summarise(birds = n(), mass = mean(mass))
# The line in kg, and the line in cm.
coef(lm(mass / 1000 ~ flipper, data = holes))
coef(lm(mass ~ I(flipper / 10), data = holes))
# lm leaves out the two rows with a hole by itself.
nobs(lm(mass ~ flipper, data = holes))
# numpy and R differ on a hole: the mean of the raw column.
mean(raw$`Body Mass (g)`)
