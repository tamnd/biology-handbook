"""E1, Chapter 16, fig:e1-16-refuge (03-a-refuge-in-the-field.md). Why a refuge delays resistance: the moths that leave a
field, a pair and its young. The numbers are made up."""

from _e1_16 import CODE, cross, grub, moth, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 2
W, H = 2.6, 3.15


def field(c, x0, x1, name, fill):
    c.polygon([(x0, 2.42), (x1, 2.42), (x1, 2.8), (x0, 2.8)], fill=fill, color="ink", width=0.8)
    n = int((x1 - x0) / 0.13)
    for k in range(n):
        x = x0 + (x1 - x0) * (k + 0.5) / n
        c.segment((x, 2.46), (x, 2.6), color="ink", width=0.7)
        c.circle((x, 2.66), 0.045, fill="white", color="ink", width=0.5, n=14)
    c.text(((x0 + x1) / 2, 2.95), "\\strut " + name)


def pair(c, other):
    moth(c, 0.85, 1.5, 0.36, fill="accent")
    moth(c, 1.65, 1.5, 0.36, fill="accent" if other == "RR" else "white")
    c.text((0.6, 1.5), "\\strut RR", pos="left", tick=True)
    c.text((1.9, 1.5), "\\strut " + other, pos="right", tick=True)
    c.segment((1.1, 1.5), (1.4, 1.5), color="ink", width=0.9)
    c.path([(1.25, 1.5), (1.25, 1.12)], color="ink", width=0.9, arrow="->")


def young(c, half, kind):
    for k in range(4):
        x = 0.42 + 0.55 * k
        grub(c, x, 0.92, 0.42, fill="white" if half else "accent", half=half)
        if half:
            cross(c, x, 0.92, 0.12)
    c.text((1.25, 0.65), f"\\strut all young {kind}")


@figure("e1-16-refuge", size=(w(1), 3.55), panels=PANELS, cols=2,
        alt="Two fields. Only Bt cotton: two resistant moths RR leave the field and mate with each other, their four young"
            " are RR and live on Bt cotton. With a refuge: two RR moths and ten SS moths fly out, an RR moth mates with an"
            " SS moth, and their four young are RS and die on Bt cotton.")
def refuge(a, b):
    a.view(0, W, 0, H)
    field(a, 0.1, 2.5, "Bt cotton", tint("ink", 0.86))
    moth(a, 0.85, 2.12, 0.22, fill="accent", width=0.5)
    moth(a, 1.65, 2.16, 0.22, fill="accent", width=0.5)
    pair(a, "RR")
    young(a, False, "RR")
    a.text((1.25, 0.4), "\\strut they live on Bt cotton", color="accent")
    a.caption = "no refuge"
    b.view(0, W, 0, H)
    field(b, 0.1, 1.6, "Bt cotton", tint("ink", 0.86))
    field(b, 1.66, 2.5, "refuge", "white")
    for x, y in ((0.4, 2.14), (1.0, 2.18)):
        moth(b, x, y, 0.22, fill="accent", width=0.5)
    for k in range(10):
        moth(b, 1.32 + 0.27 * (k % 5) - 0.0, 2.24 - 0.22 * (k // 5), 0.2, fill="white", width=0.5)
    pair(b, "SS")
    young(b, True, "RS")
    b.text((1.25, 0.4), "\\strut they die on Bt cotton")
    b.caption = "with a refuge"
