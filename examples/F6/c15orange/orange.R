# region orange
head(Orange, 3)
line <- lm(circumference ~ age, data = Orange)
round(coef(line), 3)
# endregion
stopifnot(nrow(Orange) == 35, all(table(Orange$Tree) == 7))
