"""F1, Chapter 7, fig:cube-split. One cube cut into eight and then sixty-four, with the newly opened inner faces
shaded. Nothing is added or lost, so the volume holds at sixty-four cubic units while the total surface doubles from
panel to panel and the surface-to-volume ratio climbs from one and a half to six.
"""

from _f1_07 import CODE, block, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-07-cube-split", size=(w(1), 2.2), panels=3, aspect="equal",
        alt="Three panels at one scale. First, one cube with edge four units, its surface ninety-six square units and"
            " its volume sixty-four cubic units. Second, the same block cut into eight cubes of edge two units, drawn"
            " a little apart, with the newly opened inner faces shaded; the total surface is one hundred and ninety-"
            "two square units and the volume is still sixty-four. Third, the block cut into sixty-four cubes of edge"
            " one unit, total surface three hundred and eighty-four square units, volume still sixty-four. Below each"
            " panel the surface-to-volume ratio is printed: one and a half, then three, then six per unit of length."
            " The total surface doubles from panel to panel while the volume holds.")
def cube_split(a, b, c):
    assert 6 * 4 ** 2 == 96 and 8 * 6 * 2 ** 2 == 192 and 64 * 6 * 1 ** 2 == 384
    assert 4 ** 3 == 8 * 2 ** 3 == 64 * 1 ** 3 == 64

    block(a, (0, 0), 4, 1, 0)
    a.caption = r"$S = 96,\ \ S/V = 1.5$"

    block(b, (0, 0), 4, 2, 0.6)
    b.label((2.5, -1.1), r"V = 64 \ \mathrm{in\ each\ panel}", pos="center", size="footnotesize")
    b.caption = r"$S = 192,\ \ S/V = 3$"

    block(c, (0, 0), 4, 4, 0.4)
    c.caption = r"$S = 384,\ \ S/V = 6$"
