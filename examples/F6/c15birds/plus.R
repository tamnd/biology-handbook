source("birds.R")
library(ggplot2)
# region plus
ggplot(birds, aes(x = flipper, y = mass)) |>
  geom_point()
# endregion
