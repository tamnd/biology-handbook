"""F11, Chapter 6, fig:consent-bridge. The argument from consent as a bridge of three stones and a slab."""

from _f11_06 import CODE, mid, slab, stone, w  # noqa: F401
from bhb.figlib import figure

STONES = [(("an edit in an", "embryo changes", "a person who", "cannot say yes"), "fact"),
          (("the change can", "go on to that", "person's children"), "fact"),
          (("it is always wrong", "to change somebody", "who cannot say yes"), "missing")]


@figure("f11-06-consent-bridge", size=(w(1), 2.45), aspect="equal",
        alt="Three stones carry a slab. First stone, grey: an edit in an embryo changes a person who cannot say "
            "yes. Second stone, grey: the change can go on to that person's children. Third stone, dashed: it "
            "is always wrong to change somebody who cannot say yes. The slab: germline editing is wrong. An "
            "arrow from below points to the dashed stone with the words: test this one.")
def consent_bridge(c):
    slab(c, 0.02, 1.88, 5.27, 2.32)
    mid(c, 2.645, 2.1, "germline editing is wrong")
    for k, (lines, kind) in enumerate(STONES):
        x = 0.1 + 1.76 * k
        stone(c, x, 0.88, x + 1.57, 1.85, kind)
        mid(c, x + 0.785, 1.365, lines)
    m = 0.1 + 1.76 * 2 + 0.785
    c.arrow((m, 0.3), (m, 0.82), color="accent", width=2.0)
    mid(c, m, 0.14, "test this one")
