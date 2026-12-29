# region spread
import numpy as np
import pandas as pd

mass = np.array([3750.0, 3800.0, 3250.0])
print(round(mass.std(), 1), round(pd.Series(mass).std(), 1))

mass = np.array([3750.0, 3800.0, 3250.0, np.nan])
print(mass.mean(), pd.Series(mass).mean())
# endregion

three = mass[:3]
assert round(three.std(ddof=1), 1) == round(pd.Series(three).std(), 1)
