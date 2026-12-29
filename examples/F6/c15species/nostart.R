source("birds.R")
# region no-start
round(coef(lm(mass ~ species - 1, data = birds)), 1)
# endregion
