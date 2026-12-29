# region look
import pandas as pd

table = pd.read_csv("penguins-raw.csv")
print(table[["Island", "Body Mass (g)", "Sex"]].head(4))
# endregion

assert table.shape == (344, 17)
assert table["Body Mass (g)"].isna().sum() == 2
assert round(table["Body Mass (g)"].mean(), 1) == 4201.8
assert round(table["Body Mass (g)"].fillna(0).mean(), 1) == 4177.3
