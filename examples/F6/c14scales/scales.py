# region scales
import numpy as np

letters = np.array(list("ATGCGCTA"))
print((letters == "G").mean())  # share of G in a piece of DNA

photo = np.array([[12, 14, 13], [15, 90, 88], [11, 92, 95]])
print((photo > 50).mean())  # share of the photograph with cell

mass = np.array([3750, 3800, 3250])
print(mass.mean(), "g")  # mean of three birds
# endregion

assert (letters == "G").sum() == 2 and (photo > 50).sum() == 4
