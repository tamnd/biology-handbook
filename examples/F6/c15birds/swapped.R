source("birds.R")
# region swapped
swapped <- lm(flipper ~ mass, data = birds)
coef(swapped)
# endregion
stopifnot(round(1 / coef(swapped)["mass"], 1) == 65.5)
