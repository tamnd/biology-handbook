"""F4, Chapter 14, fig:correlation-strength. Five small clouds with their correlation values, from a tidy falling
row at minus one, through a shapeless blob at zero, to a tidy climbing row at one, so a value can be matched to a
picture. Each cloud is built to have the correlation it is marked with, exactly.
"""

import numpy as np

from _f4_14 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Five small scatter plots in a row, each with ten points and marked with a correlation value. At minus one"
       " the points sit exactly on a falling straight line. At minus nought point five they fall loosely, with much"
       " scatter about the trend. At zero they make a shapeless blob with no tilt. At nought point five they climb"
       " loosely. At one they sit exactly on a rising straight line. The tilt goes from falling to flat to rising,"
       " and the scatter is least at the two ends and greatest in the middle.")

VALUES = [(-1.0, "-1"), (-0.5, "-0.5"), (0.0, "0"), (0.5, "0.5"), (1.0, "1")]
X = np.array([0.7, 1.3, 1.7, 2.3, 2.7, 3.2, 3.8, 4.3, 4.8, 5.3])
SCATTER = np.array([0.2, -0.9, 1.0, -0.1, -1.6, 0.6, 1.5, -0.5, -0.7, 0.4])


def standardise(v):
    """The values as standard deviations from their mean."""
    return (v - v.mean()) / v.std()


def cloud(r):
    """Heights whose correlation with X is r: a part along the line and a part with no tilt."""
    zx = standardise(X)
    e = standardise(SCATTER - SCATTER.mean() - (SCATTER * zx).mean() * zx)
    y = 2.7 + 1.2 * (r * zx + np.sqrt(1 - r * r) * e)
    assert abs(np.corrcoef(X, y)[0, 1] - r) < 1e-9
    return y


@figure("f4-14-correlation-strength", size=(w(1.0), 1.7), panels=5, cols=5, aspect="auto", alt=ALT)
def correlation_strength(*panels):
    for canvas, (r, lab) in zip(panels, VALUES):
        canvas.axes(0, 6, 0, 6, xlabel="", ylabel="", xticks=(), yticks=(), origin=(0, 0))
        canvas.label((3, 5.6), r"r = " + lab, pos="center", size="scriptsize", color="mutedtext")
        for p in zip(X, cloud(r)):
            canvas.point(p, color="ink", r=1.4)
