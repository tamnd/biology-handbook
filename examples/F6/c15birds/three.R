source("birds.R")
# region three
three <- lm(mass ~ flipper * species, data = birds)
round(cbind(estimate = coef(three), confint(three)), 1)
# endregion

# Each species fitted by itself gives the same three slopes.
own <- sapply(split(birds, birds$species),
              function(b) coef(lm(mass ~ flipper, data = b))[2])
b <- coef(three)
stopifnot(all.equal(unname(own),
                    unname(c(b[2], b[2] + b[5], b[2] + b[6]))))
