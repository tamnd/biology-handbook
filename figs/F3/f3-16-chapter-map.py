"""F3, Chapter 16, fig:f3-16-chapter-map. The seven stops of the chapter, from the four questions to biology."""

from _f3_16 import PASCAL, column, light, scale, vial
from _f3_kit import CODE, chapter_map, hexagon, inch  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-16-chapter-map",
    size=(5.02, 1.8),
    alt="A path with seven stops, left to right. Four questions, a vial with a question mark. Mass, a tall"
    " line and a far line on a mass axis. Infrared, a trace with a sharp dip. Nuclear magnetic resonance,"
    " a quartet and a triplet of lines. Chromatography, a column with coloured bands. A worked case, four"
    " small charts around one structure. In biology, a protein chain and a scatter of metabolite dots."
    " Each stop is labelled.")
def draw_chapter_map(c):
    inch(c)

    def ask(p, color):
        vial(p, (0, -0.02), 0.48, mark=False)
        p.text((0, -0.06), "?", pos="center", color="accent")

    def mass(p, color):
        p.segment((-0.19, -0.13), (0.19, -0.13), width=0.9)
        for x, h, col in ((-0.12, 0.08, "ink"), (-0.03, 0.3, "ink"), (0.05, 0.05, "ink"), (0.13, 0.13, "accent")):
            p.segment((x, -0.13), (x, -0.13 + h), color=col, width=1.8)

    def red(p, color):
        at = scale(-0.22, 0.22, 4000, 500)
        light(p, at, -0.14, 0.27, ((2900, 0.4, 130), (1715, 0.95, 90), (1100, 0.45, 100)))

    def lines_of_h(p, color):
        p.segment((-0.21, -0.13), (0.21, -0.13), width=0.9)
        for x0, k in ((-0.11, PASCAL[4]), (0.11, PASCAL[3])):
            for i, a in enumerate(k):
                x = x0 + 0.042 * (i - (len(k) - 1) / 2)
                p.segment((x, -0.13), (x, -0.13 + 0.26 * a / max(k)), width=1.2, color="accent")

    def bands(p, color):
        column(p, (0, -0.16), 0.15, 0.38, thick=0.055)

    def case(p, color):
        for x in (-0.14, 0.14):
            for y in (-0.12, 0.12):
                p.rounded_rect(x - 0.06, y - 0.05, x + 0.06, y + 0.05, 0.015, color="ink", width=0.8)
                p.segment((0.55 * x, 0.5 * y), (0.35 * x, 0.3 * y), color="muted", width=0.8)
        hexagon(p, (0, 0), 0.05, color="accent", width=1.2)

    def life(p, color):
        q = [(-0.17 + 0.07 * i, 0.1 + (0.03 if i % 2 else -0.03)) for i in range(6)]
        p.polyline(q, width=0.9)
        for a in q:
            p.circle(a, 0.035, fill=tint("protein", 0.5), color="ink", width=0.6)
        for i, a in enumerate(
            ((-0.13, -0.08), (-0.03, -0.05), (0.08, -0.07), (0.15, -0.12), (0.03, -0.15), (-0.08, -0.17))
        ):
            p.point(a, color=("accent", "dna", "plastid")[i % 3], r=1.6)

    chapter_map(
        c,
        [
            ("Four|questions", ask),
            ("Mass", mass),
            ("Infrared", red),
            ("Nuclear|magnetic|resonance", lines_of_h),
            ("Chroma-|tography", bands),
            ("A worked|case", case),
            ("In|biology", life),
        ],
        width=5.02,
        r=0.3,
    )
