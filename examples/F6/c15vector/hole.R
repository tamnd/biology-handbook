# region hole
masses <- c(3750, 3800, 3250, NA)
mean(masses)
mean(masses, na.rm = TRUE)
masses[0]
# endregion
stopifnot(is.na(mean(masses)), length(masses[0]) == 0)
