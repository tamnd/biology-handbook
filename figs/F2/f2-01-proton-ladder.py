"""F2, Chapter 1, fig:proton-ladder. The first ten elements, ordered by the number of protons (the atomic number).

Each step adds one proton. The four elements of life, H, C, N and O, are marked in the accent colour.
"""

from _f2_01 import CODE, nucleus, w  # noqa: F401
from bhb.figlib import figure, tint

SYMBOLS = ["H", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne"]
LIFE = {"H", "C", "N", "O"}
DX, DY = 2.2, 0.5


@figure("f2-01-proton-ladder", size=(w(0.85), 2.4),
        alt="Ten small nuclei in a row that climbs a little to the right, one per element. Each nucleus shows the"
            " right number of red protons. Below each is the element symbol and its atomic number Z, from hydrogen"
            " with one proton and Z equals 1 to neon with ten and Z equals 10, through carbon at 6, nitrogen at 7"
            " and oxygen at 8. The four elements of life, hydrogen, carbon, nitrogen and oxygen, stand on a tinted"
            " patch.")
def proton_ladder(c):
    for i, sym in enumerate(SYMBOLS):
        z = i + 1
        x, y = i * DX, i * DY
        if sym in LIFE:
            c.circle((x, y + 0.1), 0.98, fill=tint("accent", 0.14), color=None)
        nucleus(c, x, y + 0.1, z, 0, r=0.17)
        c.text((x, y - 1.0), sym, pos="center", size="footnotesize")
        c.label((x, y - 1.5), f"Z = {z}", pos="center", size="footnotesize")
