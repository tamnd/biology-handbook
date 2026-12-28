"""C1, Chapter 2, fig:escape-ways. Five shapes that keep the diffusion distance short. Not to scale."""

from _c1_kit import inches
from bhb.figlib import FULL, figure
from bhb.figlib import bio

from _c1_02 import CODE, KEY, ICONS, crooked  # noqa: F401

# the short part of the way that is left to diffusion in each picture, from p to q in units of the icon
SHORT = {
    "flat": [((-0.3, 0.62), (-0.3, 0.02), 1), ((0.35, 0.62), (0.35, 0.02), 4)],
    "long": [((0.95, 0.22), (1.05, 0.62), 2), ((0.2, 0.22), (0.3, 0.62), 6)],
    "stirred": [((-0.22, 0.1), (-0.5, 0.35), 3), ((0.22, -0.1), (0.5, -0.35), 5)],
    "folded": [((-0.3, 0.45), (-0.3, -0.1), 1), ((0.3, 0.45), (0.3, -0.1), 4)],
    "mostly empty": [((-1.12, 0.35), (-0.82, 0.25), 2), ((1.12, -0.35), (0.82, -0.25), 6)],
}


@figure("c1-02-escape-ways", size=(FULL, 1.65),
        alt="A row of five drawings. Flat: a red blood cell from the side. Long: a nerve cell with motors on a"
            " track. Stirred: a tube with a stream that goes up one side and down the other. Folded: a cell with a"
            " brush of thin fingers on top. Mostly empty: a large cell with a thin living layer around a pale"
            " store. In each, short bent arrows mark the short way that diffusion still has to go.")
def escape_ways(c):
    inches(c, FULL, 1.65)
    y = 0.98
    for i, (name, draw) in enumerate(ICONS):
        x = 0.52 + i * 1.035 + (0.08 if name == "long" else 0)
        s = {"flat": 0.42, "long": 0.36}.get(name, 0.46)
        draw(c, (x, y), s)
        for p, q, seed in SHORT[name]:
            crooked(c, (x + p[0] * s, y + p[1] * s), (x + q[0] * s, y + q[1] * s), color=KEY, width=1.0, steps=5,
                    wobble=0.14, seed=seed)
        c.text((x, 0.36), name, pos="center")
    bio.not_to_scale(c, (2.59, 0.2))
