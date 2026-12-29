"""M2, Chapter 14, fig:m2-14-uric-road. Two oxygen atoms go on; the same enzyme takes allopurinol and is held."""

from _m2_14 import PURINE, Mol, inch, lines, tag
from bhb.figlib import figure

B = 0.225


def purine(c, at, o2=False, o8=False, swap=False, hi=""):
    w = {n: "" for n in PURINE} | {"N1": ":HN", "N3": ":N", "N7": ":N", "N9": ":NH"}
    side = {}
    if o2:
        w["N3"], side["N3"] = ":NH", "below"
    if o8:
        w["N7"], side["N7"] = ":NH", "above"
    names = {n: n for n in PURINE}
    if swap:
        names |= {"N7": "C7", "C8": "N8"}
        w |= {"N7": "", "C8": ":N"}
    spec = "; ".join(f"{names[n]}{w[n]} {p[0]},{p[1]}" for n, p in PURINE.items()) + "; O6 C6 90 ="
    spec += "; O2 C2 210 =" if o2 else ""
    spec += f"; O8 {names['C8']} 0 =" if o8 else ""
    a, b = names["N7"], names["C8"]
    rings = f"N1-C2 C2{'-' if o2 else '='}N3 N3-C4 C4=C5 C5-C6 C6-N1 C5-{a} {a}{'-' if o8 else '='}{b} {b}-N9 N9-C4"
    return Mol(c, at, spec, rings, b=B, hi=hi, side=side)


@figure(
    "m2-14-uric-road",
    size=(5.35, 3.5),
    alt=(
        "Above, three double rings from left to right: hypoxanthine with one oxygen, xanthine with a second oxygen at C2, uric"
        " acid with a third at C8. The two new oxygen atoms are in colour. The enzyme xanthine oxidase stands on both arrows."
        " Below, allopurinol has the shape of hypoxanthine, but the nitrogen N7 and the carbon C8 have changed places. The same"
        " enzyme puts one oxygen on it, and the product, oxypurinol, stays in the enzyme and blocks it."
    ))
def road(c):
    inch(c)
    top, low = 2.45, 0.68
    purine(c, (0.62, top))
    purine(c, (2.5, top), o2=True, hi="O2 C2=O2")
    purine(c, (4.4, top), o2=True, o8=True, hi="O8 C8=O8")
    for x, words in ((0.62, "hypoxanthine"), (2.5, "xanthine"), (4.4, "uric acid")):
        c.text((x - 0.02, top - 0.62), words)
    for x in (1.42, 3.27):
        c.arrow((x - 0.24, top + 0.02), (x + 0.24, top + 0.02), width=1.3)
    tag(c, (2.5, top + 0.72), "xanthine oxidase", 0.55)
    for x in (1.42, 3.27):
        c.path([(2.5 + (-0.55 if x < 2 else 0.55), top + 0.72), (x, top + 0.72), (x, top + 0.1)], color="protein", width=0.9, dash="densely dashed")
    c.rounded_rect(1.9, low - 0.52, 3.45, low + 0.55, 0.16, fill=None, color="protein", width=1.3)
    purine(c, (0.62, low), swap=True, hi="C7 N8")
    purine(c, (2.72, low), swap=True, o2=True, hi="O2 C2=O2")
    c.text((0.6, low - 0.62), "allopurinol")
    c.text((2.68, low - 0.66), "oxypurinol")
    c.arrow((1.24, low + 0.02), (1.84, low + 0.02), width=1.3)
    c.text((3.52, low + 0.38), "the enzyme", pos="right", color="protein")
    lines(c, (3.52, low - 0.12), "It holds this product|and cannot take|hypoxanthine.", pos="right", align="left")
