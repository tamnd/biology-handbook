# What pandas and numpy do with the two holes.
import numpy as np
import pandas as pd

raw = pd.read_csv("penguins-raw.csv")
mass = raw["Body Mass (g)"]
print(round(mass.mean(), 1), mass.count(), len(mass))
print(np.array(mass).mean())
assert len(mass) == 344
