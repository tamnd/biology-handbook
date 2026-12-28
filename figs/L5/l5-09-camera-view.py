"""L5, Chapter 9, fig:l5-09-camera-view (05-a-camera-that-waits.md). Five visitors of one invented night and one camera."""

import numpy as np

from _l5_09 import GREY, body_above, camera, closed, even, mark, oval, put, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.15
CAM = (0.98, 1.55)
HALF, REACH = 24, 3.15
DARK, FAINT = tint("ink", 0.10), tint("ink", 0.66)


def track(c, pts, seen):
    c.path(even(pts, 60), color=DARK if seen else FAINT, width=2.4 if seen else 1.8, dash="solid" if seen else "dashed", arrow="->")


@figure("l5-09-camera-view", size=(W, H), aspect="equal",
        alt="A garden from above. A camera on a tree looks to the right, and a pale fan shows where its sensor works. Five numbered tracks: 1 a cat across the middle, "
            "2 a dog far away, 3 a cat close to the camera, 4 a rat far away, 5 a civet behind the tree.")
def camera_view(c):
    c.view(0, W, 0, H)
    c.rounded_rect(0.02, 0.02, W - 0.02, H - 0.02, 0.08, fill=tint("plastid", 0.88), color=None)
    a = np.radians(np.linspace(-HALF, HALF, 40))
    fan = np.concatenate([[CAM], np.stack([CAM[0] + REACH * np.cos(a), CAM[1] + REACH * np.sin(a)], axis=1)])
    c.polygon(fan, fill=tint("rna", 0.80), color=tint("rna", 0.45), width=0.7)
    # the tree from above: a crown as a pale ring of leaves, the trunk cut
    c.polygon(sh.blob(0.44, 0.42, 0.10, sh.rng("l5-09-tree"), modes=(5, 9)) + np.array([0.72, CAM[1]]), fill=tint("plastid", 0.62), color=tint("plastid", 0.25), width=0.8)
    c.polygon(fan[[0, 1, 40]], fill=None, color=None)
    c.polygon(oval(0.74, CAM[1], 0.155), fill=tint("membrane", 0.40), color="ink", width=0.9)
    c.polygon([(0.88, CAM[1] - 0.09), (1.0, CAM[1] - 0.09), (1.0, CAM[1] + 0.09), (0.88, CAM[1] + 0.09)], fill="ink", color=None)
    track(c, [(2.32, 0.20), (2.40, 0.9), (2.46, 2.0), (2.38, 2.92)], True)
    track(c, [(3.74, 2.92), (3.66, 2.2), (3.70, 1.2), (3.60, 0.20)], True)
    track(c, [(1.46, 2.92), (1.40, 2.2), (1.42, 1.0), (1.50, 0.20)], False)
    track(c, [(2.96, 1.05), (3.06, 1.42), (3.02, 1.82), (3.10, 2.12)], False)
    track(c, [(0.28, 2.92), (0.20, 2.0), (0.22, 1.0), (0.32, 0.20)], False)
    body_above(c, put(2.45, 1.70, 0.52, 88), fill=DARK, width=0.7)
    body_above(c, put(3.68, 1.52, 0.80, -90), fill=DARK, width=0.7, ears="hang", tail=0.32)
    body_above(c, put(1.40, 1.62, 0.52, -90), fill=FAINT, color=GREY, width=0.7)
    c.polygon(oval(3.03, 1.62, 0.040, 0.082, 4), fill=FAINT, color=GREY, width=0.6)
    c.path([(3.04, 1.54), (3.03, 1.45), (3.045, 1.38)], color=GREY, width=0.8)
    body_above(c, put(0.205, 1.40, 0.58, -92), fill=FAINT, color=GREY, width=0.7, slim=0.8, tail=0.75)
    for k, x, y, words in ((1, 2.60, 2.74, "cat"), (2, 4.06, 2.88, "dog"), (3, 1.60, 2.74, "cat"), (4, 3.06, 2.26, "rat"), (5, 0.42, 2.74, "civet")):
        mark(c, x, y, k)
        say(c, x + 0.12, y, words, pos="right")
    for y, dark, words in ((1.86, True, "a picture"), (1.30, False, "none")):
        c.path([(4.34, y), (4.72, y)], color=DARK if dark else FAINT, width=2.4 if dark else 1.8, dash="solid" if dark else "dashed", arrow="->")
        say(c, 4.52, y - 0.17, words)
