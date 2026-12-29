# region whole
import numpy as np
import pandas as pd

raw = pd.read_csv("penguins-raw.csv")
birds = raw.rename(columns={"Flipper Length (mm)": "flipper",
                            "Body Mass (g)": "mass"})
birds = birds.dropna(subset=["flipper", "mass"])
slope, start = np.polyfit(birds.flipper, birds.mass, 1)
print(f"{len(birds)} birds, {slope:.2f} g for 1 mm")
# endregion
assert len(birds) == 342 and abs(slope - 49.6856) < 0.0001
