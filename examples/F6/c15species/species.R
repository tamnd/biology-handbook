source("birds.R")
# region species
round(coef(lm(mass ~ species, data = birds)), 1)
# endregion
