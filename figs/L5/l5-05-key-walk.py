"""L5, Chapter 5, fig:l5-05-key-walk (02-a-key-in-the-field.md). The key for six visitors, drawn as a tree that grows to the right."""

from _l5_05 import CODE, bumblebee, dronefly, honeybee, hoverfly, put, say, w, wasp  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.56
X = (0.18, 1.06, 1.94, 2.82, 3.48)
ROW = [H - 0.30 - 0.59 * i for i in range(6)]
Y5 = (ROW[4] + ROW[5]) / 2
Y4 = (ROW[3] + Y5) / 2
Y3 = (ROW[2] + Y4) / 2
Y2 = (ROW[0] + ROW[1]) / 2
Y1 = (Y2 + Y3) / 2
NODES = [(1, X[0], Y1, "feelers"), (2, X[1], Y2, "shape"), (3, X[1], Y3, "body"), (4, X[2], Y4, "coat"), (5, X[3], Y5, "back")]
R = 0.125
# from the step at x, y to the height y1, as far as x1; the words on the branch; is it on the walk?
BRANCHES = [(X[0], Y1, Y2, X[1], "short stubs", False), (X[1], Y2, ROW[0], X[4], "slim, with bands", False), (X[1], Y2, ROW[1], X[4], "stout, brown", False),
            (X[1], Y3, ROW[2], X[4], "almost bare", False), (X[2], Y4, ROW[3], X[4], "thin", False), (X[3], Y5, ROW[5], X[4], "bands", False),
            (X[0], Y1, Y3, X[1], "long", True), (X[1], Y3, Y4, X[2], "hairy", True), (X[2], Y4, Y5, X[3], "thick", True), (X[3], Y5, ROW[4], X[4], "ginger", True)]
ENDS = [(hoverfly, "marmalade", "hoverfly"), (dronefly, "drone", "fly"), (wasp, "common", "wasp"), (honeybee, "honey bee", ""),
        (lambda c, q, k: bumblebee(c, q, "pascuorum", k), "common carder", "bee"), (lambda c, q, k: bumblebee(c, q, "terrestris", k), "buff-tailed", "bumblebee")]


@figure("l5-05-key-walk", size=(W, H), aspect="equal",
        alt="A key drawn as a tree that grows to the right. Step 1, feelers: short stubs leads up to step 2, long leads down to step 3. Step 2, shape: slim with bands gives "
            "the marmalade hoverfly, stout and brown gives the drone fly. Step 3, body: almost bare gives the common wasp, hairy leads to step 4. Step 4, coat: thin gives "
            "the honey bee, thick leads to step 5. Step 5, back: ginger gives the common carder bee, bands give the buff-tailed bumblebee. The path to the carder bee is "
            "drawn thick, through steps 1, 3, 4 and 5.")
def key_walk(c):
    c.view(0, W, 0, H)
    for x, y, y1, x1, words, walk in BRANCHES:
        c.path([(x, y), (x, y1), (x1, y1)], color="accent" if walk else "ink", width=3.0 if walk else 1.0)
        say(c, x + 0.05, y1 + (-0.115 if words in ("stout, brown", "bands") else 0.115), words, pos="right")
    for n, x, y, words in NODES:
        c.circle((x, y), R, fill="white", color="ink", width=1.1)
        say(c, x, y, str(n))
        say(c, x + R + 0.02, y, words, pos="right")
    for y, (insect, one, two) in zip(ROW, ENDS, strict=True):
        insect(c, put(X[4] + 0.44, y, 0.46), 0.6)
        say(c, 4.45, y + (0.085 if two else 0), one, pos="right")
        if two:
            say(c, 4.45, y - 0.085, two, pos="right")
