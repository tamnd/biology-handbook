"""F12, Chapter 6, fig:f12-06-leaf-strip (01-a-leaf-goes-missing.md). The four steps of mech:f12-06-leaf, with the same leaf in each panel."""

from _f12_06 import BROWN, DARK, GOLD, THREAD, TOPSOIL, WATER, crumbs, grass, leaf, rect, threads, tint, w, woodlouse
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 4           # one panel for each step of mech:f12-06-leaf

W, H = 2.55, 1.45
GROUND = tint(TOPSOIL, 0.30)


@figure("f12-06-leaf-strip", size=(w(1), 3.4), panels=PANELS, cols=2,
        alt="Four panels with the same leaf on the ground. Panel a: a whole yellow leaf. Panel b: the leaf is brown, with pale spots and white threads. Panel c: large holes, bare ribs, a woodlouse and small pellets. Panel d: a few ribs and dark crumbs on the soil.")
def draw(a, b, d, e):
    for k, c in enumerate((a, b, d, e)):
        c.view(0, W, 0, H)
        rect(c, 0, 0, W, H, GROUND)
        crumbs(c, 0.06, W - 0.06, 0.06, H - 0.06, 45, k, fill=tint(TOPSOIL, 0.05))
    at, ang, s = (0.52, 0.55), 10, 1.55
    leaf(a, at, ang, s, fill=GOLD)
    for x, y in ((0.85, 1.22), (1.55, 1.30), (2.25, 1.20), (2.36, 0.45), (0.25, 1.15)):
        a.path([(x, y), (x - 0.05, y - 0.17)], color=WATER, width=1.6)
    a.caption = "it falls"
    leaf(b, at, ang, s, fill=BROWN, state="soft")
    for x, y, g, k in ((0.45, 0.18, 55, 1), (1.05, 0.12, 80, 2), (1.72, 0.20, 115, 3), (2.28, 0.42, 150, 4), (0.95, 1.36, 285, 5), (1.80, 1.38, 255, 6)):
        threads(b, (x, y), g, 0.24, k, depth=3, color=THREAD, width=1.1, floor=0.05, ceil=H - 0.05, x0=0.05, x1=W - 0.05)
    b.caption = "threads"
    leaf(d, at, ang, s, fill=BROWN, state="holed", ground=GROUND)
    woodlouse(d, (1.62, 1.16), 0.42, 205)
    rs = sh.rng("pellets", 1)
    for x, y in ((0.95, 0.24), (1.08, 0.18), (1.20, 0.27), (1.02, 0.33), (1.90, 0.32), (2.02, 0.26), (2.08, 0.38)):
        d.polygon(sh.blob(0.045, 0.030, rough=0.04, rs=rs, n=14) + [x, y], fill=DARK, color="ink", width=0.5)
    d.caption = "bites"
    leaf(e, at, ang, s, state="ribs")
    crumbs(e, 0.35, 2.25, 0.25, 1.20, 85, 9, r=(0.015, 0.04), fill="#4A3220")
    e.caption = "crumbs"
