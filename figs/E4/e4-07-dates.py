"""E4, Chapter 7, fig:e4-07-dates (03-slabs-from-maotianshan.md). What is found, and when, from the Ediacaran to the
Burgess Shale. The ages come from the sources named in the chapter: Linnemann 2019, Nelson 2022 and 2023, Evans 2020,
Chen 2018, Daley 2018, Kouchinsky 2012, Yang 2018 and 2023, Fu 2019, Paterson 2011, Zeng 2026."""

from _e4_07 import CODE, FILM, LIVE, head, paint, say, trilobite, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.45
X0, X1 = 0.16, 5.16             # 565 and 500 million years ago
AX = 0.62
EDI, CAM = tint("muted", 0.72), tint("membrane", 0.72)


def x(age):
    return X0 + (565 - age) / 65 * (X1 - X0)


def bar(c, a, b, y, words, side="above", go=False, fill=None):
    c.polygon([(x(a), y - 0.055), (x(b), y - 0.055), (x(b), y + 0.055), (x(a), y + 0.055)], fill=fill or tint("membrane", 0.30), color="ink", width=0.7)
    if go:
        c.arrow((x(b), y), (x(b) + 0.24, y), color="ink", width=1.4)
    if side == "above":
        say(c, (x(a) + x(b)) / 2, y + 0.16, words)
    elif side == "right":
        say(c, x(b) + (0.28 if go else 0.05), y, words, pos="right")
    else:
        say(c, x(a) - 0.05, y, words, pos="left")


@figure("e4-07-dates", size=(W, H), aspect="equal",
        alt="A line of time from 565 million years ago on the left to 500 on the right, with a grey Ediacaran and a sand-coloured Cambrian from 538.8. Bars above show traces: trails, limb prints, probes and scratches of legs. Bars and dots below show bodies: small shells, trilobites, and the five windows from Chengjiang at 518 to the Burgess Shale at 508.")
def dates(c):
    c.view(0, W, 0, H)
    c.polygon([(X0, AX), (x(538.8), AX), (x(538.8), H - 0.02), (X0, H - 0.02)], fill=tint("muted", 0.88), color=None)
    c.polygon([(x(538.8), AX), (X1, AX), (X1, H - 0.02), (x(538.8), H - 0.02)], fill=tint("membrane", 0.88), color=None)
    for a, b, f, words in ((565, 538.8, EDI, "Ediacaran"), (538.8, 500, CAM, "Cambrian")):
        c.polygon([(x(a), AX), (x(b), AX), (x(b), AX + 0.22), (x(a), AX + 0.22)], fill=f, color="ink", width=0.7)
        say(c, (x(a) + x(b)) / 2, AX + 0.11, words)
    for t in (560, 550, 540, 530, 520, 510, 500):
        c.segment((x(t), AX), (x(t), AX - 0.06), color="ink", width=0.8)
        say(c, x(t), AX - 0.17, str(t))
    say(c, (X0 + X1) / 2, 0.14, "million years ago")
    c.path([(x(538.8), AX + 0.22), (x(538.8), H - 0.02)], color="ink", width=0.9, dash="dashed")
    grey = tint("muted", 0.30)
    head(c, X0 + 0.05, H - 0.16, "traces", pos="right")
    bar(c, 560, 551, 2.88, "trails", fill=grey)
    bar(c, 551, 541, 2.56, "prints of limbs", side="left", fill=grey)
    bar(c, 538.8, 533, 2.88, "rows of probes", side="right", go=True)
    bar(c, 537, 533, 2.56, "scratches of legs", side="right", go=True)
    p, r = (x(533), 3.23), 0.075
    c.polygon([(p[0] - r, p[1]), (p[0], p[1] - r), (p[0] + r, p[1]), (p[0], p[1] + r)], fill="white", color="ink", width=1.1)
    say(c, p[0] + 0.12, p[1], "a later start?", pos="right")
    c.path([(X0, 2.32), (X1, 2.32)], color="muted", width=0.6)
    head(c, X0 + 0.05, 2.16, "bodies", pos="right")
    bar(c, 538, 521, 2.12, "small shells", side="right")
    bar(c, 521, 517, 1.84, "trilobites", side="right", go=True)
    for k, (t, words) in enumerate(((518, "Chengjiang, Qingjiang"), (515, "Emu Bay"), (512, "Huayuan"), (508, "Burgess Shale"))):
        y = 1.045 + 0.185 * k
        c.path([(x(t), y), (x(t), AX + 0.22)], color="muted", width=0.6)
        c.circle((x(t), y), 0.05, fill="ink", color="ink", width=0.6)
        say(c, x(t) - 0.09, y, words, pos="left")
