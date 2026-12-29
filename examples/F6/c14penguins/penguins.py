# region penguins
import numpy as np
import pandas as pd

FLIPPER = "Flipper Length (mm)"
MASS = "Body Mass (g)"

table = pd.read_csv("penguins-raw.csv")
birds = table.dropna(subset=[FLIPPER, MASS])
print(len(table), "rows,", len(birds), "birds")

kind = birds["Species"].str.split().str[0]
print(birds.groupby(kind)[MASS].agg(["count", "mean"]).round(1))

slope, start = np.polyfit(birds[FLIPPER], birds[MASS], 1)
print(f"{slope:.2f} g for each mm, start {start:.1f} g")
# endregion

# The numbers of Chapter 7 and of the README of the data.
means = birds.groupby(kind)[MASS].mean()
assert len(table) == 344 and len(birds) == 342
assert round(means["Adelie"], 1) == 3700.7
assert round(means["Chinstrap"], 1) == 3733.1
assert round(means["Gentoo"], 1) == 5076.0
assert round(birds[MASS].mean(), 1) == 4201.8
