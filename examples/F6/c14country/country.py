# region country
import pandas as pd

table = pd.read_csv("colonies.csv")
print(table.groupby("country")["nests"].sum())

table = pd.read_csv("colonies.csv", keep_default_na=False)
print(table.groupby("country")["nests"].sum())
# endregion

assert table["nests"].sum() == 280
