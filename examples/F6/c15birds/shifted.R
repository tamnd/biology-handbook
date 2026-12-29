source("birds.R")
# region shifted
shifted <- lm(mass ~ flipper + species, data = birds)
round(coef(shifted), 1)
# endregion
stopifnot(round(coef(shifted)["flipper"], 1) == 40.7)
