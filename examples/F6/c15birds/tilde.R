# region tilde
source("birds.R")

line <- lm(mass ~ flipper, data = birds)
line
# endregion
stopifnot(round(coef(line)["flipper"], 2) == 49.69)
