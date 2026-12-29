"""A2, Chapter 11, fig:a2-11-lymph-map (Section 2). The road of the lymph in the body of a man, from the front. The outlines of the body are from data/A2/body-outlines; that set has no lymph vessels, so the ducts and the nodes are placed by hand."""

from _a2_11 import NUCLEUS, lead, say, w
from _a2_body import TONE, Body, outlines
from bhb.figlib import figure, tint
from bhb.figlib.tikz import FILL, MAIN

W, H = w(1), 3.60
LOW = 600                # the picture ends in the thighs, 600 mm above the ground
S = 3.50 / (1719 - LOW)
SHADE = tint("water", 0.62)
DUCT = "plastid"

NODES = [(-43, 1512), (-47, 1488), (-41, 1465), (43, 1512), (47, 1488), (41, 1465),                          # neck
         (-158, 1356), (-168, 1334), (-152, 1322), (158, 1356), (168, 1334), (152, 1322),                    # armpits
         (-26, 1086), (-30, 1060), (-24, 1034), (26, 1086), (30, 1060), (24, 1034),                          # belly
         (-84, 902), (-96, 880), (-80, 866), (84, 902), (96, 880), (80, 866)]                                # groin


def way(c, b, *pts):
    """A thin lymph vessel along points of the body."""
    c.spline([b.p(*q) for q in pts], color=DUCT, width=1.3, cap="round")


@figure("a2-11-lymph-map", size=(W, H), aspect="equal",
        alt="An outline of a body from the front, down to the thighs. A thick line climbs from the belly in front of the backbone to a vein at the left side of the base of the neck. Thin lines come to it from the legs and from the "
            "left arm. A short line ends at the right side of the neck. Groups of dots mark lymph nodes at the neck, in the armpits, in the belly and in the groin. The spleen lies at the left behind the stomach, "
            "and the thymus behind the breastbone. The part of the body that drains to the right duct is shaded: the right arm and the right half of head and chest.")
def lymph_map(c):
    c.view(0, W, 0, H)
    b = Body(c, view="front", at=(W / 2, 0.05), s=S, about=(0, LOW))
    skin = b.at + b.s * (outlines("surface/skin")[0][0] - b.about)
    frame = [(0.0, 0.05), (W, 0.05), (W, H), (0.0, H)]
    c.spline(list(skin), closed=True, fill=TONE["skin"], color=None, clip=frame, layer=FILL)
    part = [b.p(u, v) for u, v in ((0, 1740), (-400, 1740), (-400, 610), (-200, 610), (-190, 900), (-168, 1150), (-150, 1195), (-80, 1205), (0, 1215))]
    c.path(part, closed=True, fill=SHADE, color=None, layer=FILL)["clip"] = c.P(skin)
    b.draw("skeleton/spine", fill=TONE["bone"], color="membrane", width=0.4)
    b.draw("veins/superior-vena-cava", "veins/head-veins", fill=TONE["return"], color="dna", width=0.5)
    # the thin vessels, then the two ducts
    for m in (1, -1):
        way(c, b, (m * 100, 606), (m * 104, 740), (m * 88, 884), (m * 50, 980), (m * 26, 1060), (6, 1112))
        way(c, b, (m * 44, 1502), (m * 42, 1465), (m * 34, 1438))
    way(c, b, (262, 900), (232, 1080), (206, 1250), (160, 1338), (104, 1396), (34, 1436))
    way(c, b, (-262, 900), (-232, 1080), (-206, 1250), (-160, 1338), (-104, 1396), (-62, 1415))
    c.spline([b.p(*q) for q in ((4, 1100), (6, 1180), (2, 1290), (6, 1380), (16, 1418), (28, 1436))], color=DUCT, width=3.6, cap="round")
    c.spline([b.p(*q) for q in ((-66, 1412), (-46, 1424), (-26, 1434))], color=DUCT, width=3.6, cap="round")
    b.draw("belly/spleen", fill=tint("energy", 0.45), width=0.8, layer=MAIN)
    b.draw("belly/stomach", fill=TONE["gut"], width=0.8, opacity=0.75, layer=MAIN)
    b.draw("chest/thymus", fill=TONE["gland"], width=0.8, layer=MAIN)
    for u, v in NODES:
        c.circle(b.p(u, v), 0.032, fill=NUCLEUS, color="dna", width=0.6, n=16)
    c.spline(list(skin), closed=True, color="ink", width=1.0, clip=frame)
    left, right = 1.18, W - 1.18
    for y, words, q in ((3.30, "nodes", (-45, 1514)), (2.72, "right duct", (-62, 1415))):
        say(c, left, y, words, pos="left")
        lead(c, (left + 0.06, y), b.p(*q))
    for y, words, q in ((3.30, "vein", (24, 1450)), (2.66, "thymus", (14, 1372)), (2.22, "thoracic duct", (6, 1290)), (1.78, "spleen", (104, 1160)), (1.34, "stomach", (70, 1140)), (0.90, "nodes", (97, 882))):
        say(c, right, y, words, pos="right")
        lead(c, (right - 0.06, y), b.p(*q))
