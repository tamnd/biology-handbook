"""C1, Chapter 2, fig:escape-ways. Five shapes that keep the diffusion distance short. Not to scale."""

from bhb.figlib import FULL, figure
from bhb.figlib import bio

from _c1_02 import CODE, KEY, ICONS, crooked  # noqa: F401

STEP = 3.6     # the gap between the icons across the row


@figure("c1-02-escape-ways", size=(FULL, 2.2),
        alt="A row of five drawings. Flat: a red blood cell from the side. Long: a nerve cell with motors on a "
            "track. Stirred: a tube with a stream that goes up one side and down the other. Folded: a cell with "
            "a brush of thin fingers on top. Mostly empty: a large cell with a thin living layer around a pale "
            "store. Under each, arrows show the short way that diffusion still has to go.")
def escape_ways(c):
    for i, (name, draw) in enumerate(ICONS):
        x = i * STEP
        draw(c, (x, 0.5), 1.0)
        crooked(c, (x - 0.3, -1.3), (x + 0.3, -1.3), color=KEY, width=0.9, wobble=0.22, seed=i)
        c.text((x, -2.1), name, pos="center")
    bio.not_to_scale(c, (2 * STEP, -2.9))
