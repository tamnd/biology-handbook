"""F12, Chapter 7, fig:f12-07-who-is-who (01-visitors-of-one-day.md). Nine visitors of a window, each with its one mark in colour."""

from _f12_07 import ant, bee, gecko, head, hoverfly, housefly, mosquito, moth, put, say, spider, w, wasp
from bhb.figlib import figure

W, H = w(1), 3.55
NINE = [("honey bee", "pollen on the leg", bee, 1.02, 0, -0.02), ("wasp", "thin waist", wasp, 0.98, 0, 0.0), ("hoverfly", "one pair of wings", hoverfly, 0.86, 0, 0.0),
        ("house fly", "four stripes", housefly, 0.88, 0, 0.0), ("mosquito", "long thin mouth", mosquito, 1.10, 0, 0.0), ("ant", "bent feelers", ant, 1.05, 0, -0.02),
        ("moth", "wings with scales", moth, 1.04, 0, 0.0), ("house gecko", "broad toes", gecko, 0.78, -90, 0.0), ("spider", "eight legs", spider, 0.78, 0, -0.03)]


@figure("f12-07-who-is-who", size=(W, H), aspect="equal",
        alt="Nine small drawings, each with one part in colour. Honey bee: pollen on the hind leg. Wasp: narrow waist. Hoverfly: one pair of wings. "
            "House fly: four stripes. Mosquito: long thin mouth. Ant: bent feelers. Moth: wings with scales. House gecko: broad toes. Spider: eight legs.")
def who(c):
    c.view(0, W, 0, H)
    cw, ch = W / 3, H / 3
    for i, (name, mark, draw, s, turn, dy) in enumerate(NINE):
        x, y = cw * (i % 3), H - ch * (i // 3 + 1)
        c.rounded_rect(x + 0.03, y + 0.03, x + cw - 0.03, y + ch - 0.03, 0.06, color="muted", width=0.6, fill="white")
        shift = 0.14 if draw is gecko else 0.0
        draw(c, put(x + cw / 2 - shift, y + 0.79 + dy, s * 0.74, turn), 0.9)
        head(c, x + cw / 2, y + 0.29, name)
        say(c, x + cw / 2, y + 0.12, mark, color="accent")
