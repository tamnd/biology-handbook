# region pots
# Heights in mm of six seedlings, and the soil in their trays.
heights <- c(41, 38, 52, 47, 60, 55)
soil <- c(10, 20)
heights - soil
# endregion
stopifnot(all(heights - soil == c(31, 18, 42, 27, 50, 35)))
