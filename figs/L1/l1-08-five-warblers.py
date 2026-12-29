"""L1, Chapter 8, fig:l1-08-five-warblers. Where five warblers spent their time in the trees, read from
data/L1/macarthur-warblers (MacArthur 1958). The tree is our own drawing."""

from _l1_08 import CODE, GREEN, lines, rows, say, spruce, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5
ORDER = [("Setophaga tigrina", ["Cape May"]), ("Setophaga fusca", ["Blackburnian"]), ("Setophaga virens", ["black-throated", "green"]), ("Setophaga castanea", ["bay-breasted"]),
         ("Setophaga coronata", ["yellow-rumped"])]
TABLE = {r["species"]: [float(r[f"zone{k}"]) for k in range(1, 7)] for r in rows("macarthur-warblers", "zones")}


@figure("l1-08-five-warblers", size=(W, H), aspect="equal",
        alt="Five drawings of one spruce in six layers. The darker a layer, the more time the bird spent there. Cape May and Blackburnian warblers stay near the top, black-throated green and"
            " bay-breasted warblers in the middle, and the yellow-rumped warbler uses all layers.")
def five_warblers(c):
    c.view(0, W, 0, H)
    high, foot, trunk = 2.45, 0.28, 0.12
    step = 1.055
    for k, (latin, name) in enumerate(ORDER):
        x = 0.36 + step * k
        shares = TABLE[latin]
        assert abs(sum(shares) - 100) < 0.2
        spruce(c, x, foot, 0.32, high, [tint(GREEN, 0.97 - 0.97 * min(v, 65) / 65) for v in shares], width=0.7, trunk=trunk)
        for j, v in enumerate(shares):
            y = foot + trunk + high - (j + 0.5) * high / 6
            say(c, x + 0.21 + 0.32 * (j + 1) / 6, y, f"${v:g}$")
        c.segment((x - 0.30, foot), (x + 0.30, foot), color="muted", width=1.0)
        lines(c, x + 0.10, H - 0.12, name)
    say(c, W / 2, 0.10, "percent of the time in each layer, from the top of the tree to the ground", color="mutedtext")
