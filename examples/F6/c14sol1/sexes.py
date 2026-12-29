import pandas as pd

MASS = "Body Mass (g)"
table = pd.read_csv("penguins-raw.csv")
birds = table.dropna(subset=["Flipper Length (mm)", MASS])
kind = birds["Species"].str.split().str[0]
# region change
groups = birds.groupby([kind, "Sex"])[MASS]
print(groups.agg(["count", "mean"]).round(1))
# endregion
assert groups.count().sum() == 333
