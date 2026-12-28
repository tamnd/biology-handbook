"""E1, Chapter 14, fig:e1-14-mollusc-eyes (07). The eyes of five living molluscs, cut through the middle."""

from _e1_14 import CODE, cup, ring, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 1.95
Y = 0.92
DARK = tint("ink", 0.25)
LENS = tint("ink", 0.88)


def skin(c, x, half, y, left=0.47, right=0.47):
    """The skin on both sides of the opening of an eye."""
    for a, b in ((x - left, x - half), (x + half, x + right)):
        c.path([(a, y), (b, y)], color="ink", width=1.6)


@figure("e1-14-mollusc-eyes", size=(W, H), aspect="equal",
        alt="Five eyes cut through the middle, side by side, all drawn at the same size. In each, a coloured layer of"
            " light-sensitive cells lies on a dark layer. Limpet: a nearly flat patch. Abalone: a pit with a narrower"
            " mouth. Nautilus: a large round chamber with a small hole and no lens. Sea snail: a closed chamber with a"
            " round lens inside. Octopus: a round eye with a lens, an iris in front of it, and the layer of cells at the"
            " back. Words below say what each one can do: light or dark, rough direction, a dim picture, a rough"
            " picture, and a sharp picture.")
def eyes(c):
    c.view(0, W, 0, H)
    xs = [0.53 + 1.057 * k for k in range(5)]
    for x, name, does in zip(xs, ("limpet", "abalone", "\\textit{Nautilus}", "sea snail", "octopus"),
                             ("light or dark", "rough direction", "a dim picture", "a rough picture", "a sharp picture")):
        c.text((x, 1.78), "\\strut " + name)
        c.text((x, 0.2), "\\strut " + does, size="footnotesize", color="mutedtext")
    c.segment((xs[0], 1.6), (xs[0], 1.38), color="muted", width=1.0, arrow="->")
    top = Y + 0.3
    # limpet: a shallow dish
    x = xs[0]
    r = 0.95
    low = [(px, py) for px, py in ring(x, top + 0.83, r, 241, 299)]
    mid = [(px, py + 0.07) for px, py in low]
    up = [(px, py + 0.17) for px, py in low]
    c.polygon(low + mid[::-1], fill=DARK, color="ink", width=0.6)
    c.polygon(mid + up[::-1], fill="accent", color="ink", width=0.6)
    c.path([(x - 0.5, up[0][1]), up[0]], color="ink", width=1.6)
    c.path([up[-1], (x + 0.5, up[-1][1])], color="ink", width=1.6)
    # abalone: a pit with a narrower mouth
    cup(c, xs[1], Y, 0.4, 35, thick=0.2)
    skin(c, xs[1], 0.24, Y + 0.33)
    # nautilus: a round chamber with a small hole
    cup(c, xs[2], Y, 0.43, 9, thick=0.17)
    skin(c, xs[2], 0.07, Y + 0.425)
    # sea snail: closed, with a round lens
    cup(c, xs[3], Y, 0.4, 42, thick=0.2)
    c.path(ring(xs[3], Y, 0.4, 132, 48), color="ink", width=1.6)
    c.path([(xs[3] - 0.48, Y + 0.3), (xs[3] - 0.27, Y + 0.3)], color="ink", width=1.6)
    c.path([(xs[3] + 0.27, Y + 0.3), (xs[3] + 0.48, Y + 0.3)], color="ink", width=1.6)
    c.circle((xs[3], Y + 0.1), 0.19, fill=LENS, color="ink", width=0.9)
    # octopus: lens far in front, iris, cells at the back
    x = xs[4]
    cup(c, x, Y - 0.02, 0.45, 62, thick=0.15)
    c.path(ring(x, Y - 0.02, 0.45, 152, 28), color="ink", width=1.0)
    for s in (-1, 1):
        c.polygon([(x + s * 0.39, Y + 0.2), (x + s * 0.13, Y + 0.32), (x + s * 0.13, Y + 0.37), (x + s * 0.36, Y + 0.27)],
                  fill="ink", color="ink", width=0.5)
    c.circle((x, Y + 0.155), 0.15, fill=LENS, color="ink", width=0.9)
