# region column
import numpy as np

readings = [3900.0, 3950.0, 3400.0]  # g, bird and bag
with_bag = np.array(readings)
mass = with_bag - 150
print(mass)
print(mass > 3500)
print(mass[mass > 3500])
print(mass.mean())
# endregion

assert mass.mean() == 3600
assert (mass > 3500).mean() == 2 / 3
