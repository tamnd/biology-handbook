# region square
width <- c(1, 2, 3, 4, 5)       # leaf width in cm
area <- c(2.1, 7.9, 18.2, 31.8, 50.1)  # leaf area in cm^2
coef(lm(area ~ width + width^2))
coef(lm(area ~ width + I(width^2)))
# endregion
stopifnot(length(coef(lm(area ~ width + width^2))) == 2)
