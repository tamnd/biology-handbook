# region groups
source("birds.R")

birds |>
  group_by(species) |>
  summarise(birds = n(), mass = mean(mass))
# endregion
means <- tapply(birds$mass, birds$species, mean)
stopifnot(all(round(means, 1) == c(3700.7, 3733.1, 5076.0)))
