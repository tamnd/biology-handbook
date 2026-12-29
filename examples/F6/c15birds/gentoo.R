source("birds.R")
# region gentoo
gentoo <- filter(birds, species == "Gentoo")
round(coef(lm(mass ~ flipper, data = gentoo)), 1)
# endregion
stopifnot(nrow(gentoo) == 123)
