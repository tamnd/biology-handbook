# region masses
# Body masses in g of the first three penguins of the table.
masses <- c(3750, 3800, 3250)
mean(masses)
masses[1]
masses - mean(masses)
# endregion
stopifnot(mean(masses) == 3600, length(masses) == 3)
