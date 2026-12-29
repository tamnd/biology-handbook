# region one-line
source("birds.R")
library(ggplot2)

picture <- ggplot(birds, aes(x = flipper, y = mass)) +
  geom_point(aes(colour = species, shape = species)) +
  geom_smooth(method = "lm", formula = y ~ x) +
  labs(x = "flipper length (mm)", y = "body mass (g)")

ggsave("penguins.png", picture, width = 6, height = 4)
# endregion

# region three-lines
picture <- ggplot(birds, aes(x = flipper, y = mass,
                             colour = species, shape = species)) +
  geom_point() +
  geom_smooth(method = "lm", formula = y ~ x) +
  labs(x = "flipper length (mm)", y = "body mass (g)")
# endregion
ggsave("three.png", picture, width = 6, height = 4)
stopifnot(file.exists("penguins.png"),
          length(unique(layer_data(picture, 2)$group)) == 3)
