"""F2, Chapter 7, fig:dilution. Dilution keeps the particles and adds volume, so the concentration falls.

The same twelve particles sit first in a small volume and then in a larger one. The count does not change, so the
amount in moles does not change; only the volume grows. This is why the amount before equals the amount after, which
is the rule c1 V1 = c2 V2.
"""

from _f2_07 import CODE, beaker, w
from bhb.figlib import figure


@figure("f2-07-dilution", size=(w(0.95), 2.2),
        alt="On the left, a small beaker holds twelve particles close together, labelled high concentration in a"
            " small volume. A wide arrow points right, labelled add water. On the right, a larger beaker holds the"
            " same twelve particles spread out, labelled low concentration in a larger volume. The count of"
            " particles is the same in both; only the volume has grown, so the concentration has fallen.")
def dilution(c):
    # the same twelve particles before and after
    for x, wide, top, low in ((0, 0.85, "high concentration", "small volume"),
                              (2.6, 2.1, "low concentration", "larger volume")):
        beaker(c, x, wide, 1.1, 12)
        c.text((x + wide / 2, 1.22), top, pos="above")
        c.text((x + wide / 2, -0.03), low, pos="below")
    c.arrow((1.2, 0.5), (2.25, 0.5), width=1.8)
    c.text((1.72, 0.55), "add water", pos="above")
    c.text((2.35, -0.3), "same particles, more volume: $c_1 V_1 = c_2 V_2$", pos="below")
