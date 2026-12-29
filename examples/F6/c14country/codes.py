import pandas as pd

table = pd.read_csv("codes.csv")
print(table)
assert list(table["code"].isna()) == [False, True, True, False, True, True]
