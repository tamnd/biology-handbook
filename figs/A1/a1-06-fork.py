"""A1, Chapter 6, fig:a1-06-fork (07-a-worm-with-two-addresses.md). The two places of Xenoturbella and its kin in the tree of the animals. The
length of the lines has no meaning."""

from _a1_06 import say, tree, w
from bhb.figlib import figure

W, H = w(1), 2.72
XENO = ["\\textit{Xenoturbella}", "and its kin"]
SEA = ["sea anemones"]
INSECTS = ["insects, snails,", "flatworms"]
STARS = ["starfish and", "acorn worms"]
BACK = ["animals with", "a backbone"]


@figure("a1-06-fork", size=(W, H), aspect="equal",
        alt="Two trees side by side with a question mark between them. Both have the same four living groups at the tips and sea anemones as an outside branch: Xenoturbella "
            "and kin, insects and snails and flatworms, starfish and acorn worms, animals with a backbone. Left, the first address: Xenoturbella and kin branch off before "
            "all the other animals with two sides. Right, the second address: Xenoturbella and kin are the sister branch of starfish and acorn worms, and the animals with "
            "a backbone join these two next.")
def fork(c):
    c.view(0, W, 0, H)
    say(c, 0.04, H - 0.12, "address one", pos="right")
    say(c, 2.92, H - 0.12, "address two", pos="right")
    tree(c, [SEA, XENO, INSECTS, BACK, STARS], 0.04, 1.14, 2.24, 0.48, special=1)
    tree(c, [SEA, INSECTS, BACK, STARS, XENO], 2.92, 4.02, 2.24, 0.48, special=4)
    c.circle((2.54, H - 0.14), 0.115, color="accent", width=1.1, fill="white", n=32)
    c.text((2.54, H - 0.14), "\\strut ?", color="accent")
