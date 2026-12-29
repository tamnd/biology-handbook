"""E4, Chapter 1, fig:e4-01-time-scale (06-ash-between-fossils.md). The dates are those of the International
Chronostratigraphic Chart (2026), in millions of years, rounded as in the rest of the volume."""

from _e4_01 import CODE, ERA, lead, rect, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.55
EONS = [("Hadean", 4567, "4,567"), ("Archean", 4031, "4,031"), ("Proterozoic", 2500, "2,500"), ("Phanerozoic", 538.8, "538.8")]
PERIODS = [("Cambrian", 538.8, "538.8", "paleozoic"), ("Ordovician", 486.9, "486.9", "paleozoic"), ("Silurian", 443.1, "443.1", "paleozoic"),
           ("Devonian", 419.6, "419.6", "paleozoic"), ("Carboniferous", 358.9, "358.9", "paleozoic"), ("Permian", 298.9, "298.9", "paleozoic"),
           ("Triassic", 251.9, "251.9", "mesozoic"), ("Jurassic", 201.4, "201.4", "mesozoic"), ("Cretaceous", 143.1, "143.1", "mesozoic"),
           ("Paleogene", 66.0, "66.0", "cenozoic"), ("Neogene", 23.0, "23.0", "cenozoic"), ("Quaternary", 2.58, "2.58", "cenozoic")]
LOW, TOP = 0.13, 3.42


@figure("e4-01-time-scale", size=(W, H), aspect="equal",
        alt="Two upright bars of time with the past at the bottom: the whole time in four eons, and the Phanerozoic in three eras and twelve periods, each with the date of its beginning.")
def scale(c):
    c.view(0, W, 0, H)
    full = lambda t: TOP - (TOP - LOW) * t / 4567          # noqa: E731
    late = lambda t: TOP - (TOP - LOW) * t / 538.8         # noqa: E731
    # the whole time
    x0, x1 = 0.98, 1.36
    ends = [e[1] for e in EONS[1:]] + [0]
    for (name, start, date), end in zip(EONS, ends, strict=True):
        if name != "Phanerozoic":
            c.polygon(rect(x0, full(start), x1, full(end)), fill=ERA["old"], color="ink", width=0.6)
        say(c, x0 - 0.1, (full(start) + full(end)) / 2 + (0.02 if name == "Hadean" else 0), name, pos="left")
        c.tick((x0, full(start)), (-1, 0), 4.0)
        say(c, x0 - 0.1, full(start) + (0.02 if name == "Hadean" else 0), date, pos="left", color="mutedtext")
    for e, a, b in (("paleozoic", 538.8, 251.9), ("mesozoic", 251.9, 66.0), ("cenozoic", 66.0, 0)):
        c.polygon(rect(x0, full(a), x1, full(b)), fill=ERA[e], color=None, width=0)
    c.polygon(rect(x0, full(538.8), x1, full(0)), fill=None, color="ink", width=0.6)
    # the last part, spread out
    a0, a1 = 1.95, 2.35
    lead(c, (x1, full(538.8)), (a0, late(538.8)), color="muted", dash="dashed")
    lead(c, (x1, full(0)), (a0, late(0)), color="muted", dash="dashed")
    n = len(PERIODS)
    step = (TOP - LOW - 0.12) / (n - 1)
    ends = [p[1] for p in PERIODS[1:]] + [0]
    span = {}
    for k, ((name, start, date, era), end) in enumerate(zip(PERIODS, ends, strict=True)):
        c.polygon(rect(a0, late(start), a1, late(end)), fill=ERA[era], color="ink", width=0.5)
        y = LOW + 0.06 + k * step
        lead(c, (a1, (late(start) + late(end)) / 2), (a1 + 0.22, y), (a1 + 0.28, y), width=0.5)
        say(c, a1 + 0.3, y, name, pos="right")
        say(c, 4.22, y, date, pos="left", color="mutedtext")
        span.setdefault(era, []).append(y)
    for era, name in (("paleozoic", "Paleozoic"), ("mesozoic", "Mesozoic"), ("cenozoic", "Cenozoic")):
        lo, hi = min(span[era]) - 0.09, max(span[era]) + 0.09
        c.polygon(rect(4.32, lo, 4.4, hi), fill=ERA[era], color="ink", width=0.5)
        say(c, 4.46, (lo + hi) / 2, name, pos="right")
