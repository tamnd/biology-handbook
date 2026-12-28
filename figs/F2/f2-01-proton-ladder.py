"""F2, Chapter 1, fig:proton-ladder. The first ten elements, ordered by the number of protons (the atomic number).

Each step adds one proton. The four elements of life, H, C, N and O, are marked in the accent colour.
"""

from _f2_01 import CODE, nucleus, w  # noqa: F401
from bhb.figlib import figure, tint

SYMBOLS = ["H", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne"]
LIFE = {"H", "C", "N", "O"}
DX, DY = 2.25, 0.5


@figure("f2-01-proton-ladder", size=(w(0.85), 1.9),
        alt="A ladder of the first ten elements, one rung per element, climbing left to right. Each rung shows a"
            " nucleus with the right number of red protons drawn as plus signs, and the element symbol and its atomic"
            " number below. Hydrogen with one proton and Z equals 1, helium with two and Z equals 2, up through"
            " carbon at Z equals 6, nitrogen at Z equals 7 and oxygen at Z equals 8, to neon at Z equals 10. The four"
            " elements of life, carbon, nitrogen, oxygen and hydrogen, are marked in the accent colour.")
def proton_ladder(c):
    for i, sym in enumerate(SYMBOLS):
        z = i + 1
        x, y = i * DX, i * DY
        if sym in LIFE:
            c.circle((x, y + 0.1), 0.98, fill=tint("accent", 0.8), color=None)
        nucleus(c, x, y + 0.1, z, 0, r=0.2)
        c.text((x, y - 1.3), sym, pos="center", size="footnotesize")
        c.label((x, y - 1.9), f"Z = {z}", pos="center", size="footnotesize")
