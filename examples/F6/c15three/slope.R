# region whole
library(readr)

raw <- read_csv("penguins-raw.csv", show_col_types = FALSE)
names(raw)[names(raw) == "Flipper Length (mm)"] <- "flipper"
names(raw)[names(raw) == "Body Mass (g)"] <- "mass"
birds <- subset(raw, !is.na(flipper) & !is.na(mass))
line <- lm(mass ~ flipper, data = birds)
slope <- coef(line)[2]
cat(sprintf("%d birds, %.2f g for 1 mm\n", nrow(birds), slope))
# endregion
stopifnot(nrow(birds) == 342, abs(slope - 49.6856) < 0.0001)
