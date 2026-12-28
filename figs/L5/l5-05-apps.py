"""L5, Chapter 5, fig:l5-05-apps (04-ask-an-app.md). (a) First names right of 857 photographs of plants, from refs/hart2023.yaml. (b) Percent of
photographs of caddisflies with the right species, genus and family, from refs/macadam2026.yaml."""

from _l5_05 import CODE, GREY, head, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.1
PLANTS = [("LeafSnap", 745), ("PlantNet", 742), ("Seek", 560), ("Google Lens", 490), ("PlantSnap", 398)]
FLIES = [("Obsidentify", (61, 78, 94)), ("Google Lens", (28, 56, 78)), ("iNaturalist", (22, 33, 67))]
assert abs(100 * sum(n for _, n in PLANTS) / (5 * 857) - 69) < 0.6  # the mean that the paper gives
SHARES = [("species", "ink"), ("genus", GREY), ("family", "white")]
TOP, LOW = H - 0.56, 0.60


@figure("l5-05-apps", size=(W, H), aspect="equal",
        alt="Two bar charts. (a) Plants: photographs with the right first name, of 857. LeafSnap 745, PlantNet 742, Seek 560, Google Lens 490, PlantSnap 398. "
            "(b) Caddisflies: percent right for species, genus and family. Obsidentify 61, 78, 94. Google Lens 28, 56, 78. iNaturalist 22, 33, 67.")
def apps(c):
    c.view(0, W, 0, H)
    say(c, 0.02, H - 0.12, r"(a) \textbf{plants}: first name right", pos="right")
    x0, long = 0.86, 1.38
    at = lambda v: x0 + long * v / 857
    c.segment((at(857), LOW), (at(857), TOP), color="ink", width=1.0, dash="dashed")
    say(c, at(857), TOP + 0.13, "all 857")
    step = (TOP - LOW) / 5
    for k, (name, n) in enumerate(PLANTS):
        y = TOP - step * (k + 0.5)
        c.polygon([(x0, y - 0.12), (at(n), y - 0.12), (at(n), y + 0.12), (x0, y + 0.12)], fill=tint("ink", 0.72), color="ink", width=0.8)
        say(c, x0 - 0.05, y, name, pos="left")
        say(c, x0 + 0.05, y, str(n), pos="right", color="ink")
    c.segment((x0, LOW), (x0, TOP), color="ink", width=1.1)
    say(c, x0 + long / 2, LOW - 0.17, "number of photographs")

    b0, span = 3.52, 1.42
    say(c, 2.70, H - 0.12, r"(b) \textbf{caddisflies}: percent right", pos="right")
    bt = lambda v: b0 + span * v / 100
    c.segment((bt(100), LOW), (bt(100), TOP), color="ink", width=1.0, dash="dashed")
    say(c, bt(100), TOP + 0.13, "100")
    step = (TOP - LOW) / 3
    for k, (name, shares) in enumerate(FLIES):
        y = TOP - step * (k + 0.5)
        say(c, b0 - 0.05, y, name, pos="left")
        for i, (v, (_, fill)) in enumerate(zip(shares, SHARES, strict=True)):
            yy = y + 0.17 * (1 - i)
            c.polygon([(b0, yy - 0.075), (bt(v), yy - 0.075), (bt(v), yy + 0.075), (b0, yy + 0.075)], fill=fill, color="ink", width=0.8)
            say(c, bt(100 if v > 85 else v) + 0.03, yy, str(v), pos="right")
    c.segment((b0, LOW), (b0, TOP), color="ink", width=1.1)
    for i, (name, fill) in enumerate(SHARES):
        x = 2.80 + 0.86 * i
        c.polygon([(x, 0.25), (x + 0.14, 0.25), (x + 0.14, 0.39), (x, 0.39)], fill=fill, color="ink", width=0.8)
        say(c, x + 0.18, 0.32, name, pos="right")
