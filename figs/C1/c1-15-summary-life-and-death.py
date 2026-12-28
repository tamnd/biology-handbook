"""C1, Chapter 15, fig:summary-life-and-death. A balance of birth against ordered death. When the two match, the
tissue is steady. When ordered death fails, the balance tips and cells build up: cancer. Death by injury is a
different thing, a cell that bursts, set apart because it is not ordered. Our own schematic, not to scale."""


from _c1_kit import inches, lines
from bhb.figlib import figure

from _c1_15 import alive, burst, parcels, scale, w


@figure("c1-15-summary-life-and-death", size=(w(0.95), 3.35),
        alt="A balance beam. On the left pan, cells dividing, labelled birth. On the right pan, cells packed into "
            "sealed parcels, labelled ordered death. The beam is level, labelled steady tissue. Below left, a tipped "
            "beam with the death pan light and the birth pan heavy and full, labelled cancer, cells that do not "
            "stop. Below right, set apart by a dashed line, a cell bursting, labelled death by injury, not ordered.")
def summary_life_and_death(c):
    inches(c, w(0.95), 3.35)
    # health: births match ordered deaths
    a, b = scale(c, (2.45, 2.95), 1.1, color="accent", drop=0.45)
    for k in (-1, 1):
        alive(c, (a[0] + 0.115 * k, a[1] + 0.13), 0.115, f"birth{k}")
    parcels(c, (b[0], b[1] + 0.16), 0.16, "pan")
    c.text((a[0] - 0.38, a[1] + 0.12), "birth", pos="left")
    lines(c, (b[0] + 0.38, b[1] + 0.12), r"ordered\\death", pos="right", align="left")
    c.text((2.45, 2.4), "steady tissue", pos="below", color="accent")
    # cancer: the pan of death is empty
    a, b = scale(c, (1.4, 1.42), 0.85, tilt=20, drop=0.4)
    for k, (dx, dy) in enumerate(((-0.2, 0.12), (0, 0.11), (0.2, 0.12), (-0.1, 0.29), (0.1, 0.29), (0, 0.47))):
        alive(c, (a[0] + dx, a[1] + dy), 0.1, f"more{k}")
    lines(c, (1.4, 0.38), r"cancer: cells\\that do not stop", pos="below")
    c.segment((2.95, 0.05), (2.95, 1.75), color="muted", width=0.6, dash="dashed")
    burst(c, (3.95, 1.12), 0.4, "summary")
    lines(c, (3.95, 0.38), r"death by injury,\\not ordered", pos="below")
