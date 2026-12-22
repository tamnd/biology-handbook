"""C1, Chapter 16, fig:blood-tree. The blood family tree: one slow stem cell feeds the myeloid and lymphoid branches.
Schematic, not to scale. The stem-cell division rate is from catlin2011."""

import numpy as np

from bhb.figlib import figure, tint

import _c1_16 as k

CODE = "C1"

M = k.MATURE


def body(c, at, r, seed, n=36, wob=0.05):
    out = k.blob(at, r, r, seed, wobble=wob, n=n)
    c.path(out, color=M, width=0.9, closed=True, fill=tint(M, 0.88))
    return out


def nucleus(c, at, r, lobes=1):
    if lobes == 1:
        c.circle(at, r, color=k.GENE, width=0.0, fill=tint(k.GENE, 0.3))
        return
    for i in range(lobes):
        a = np.radians(90 + i * 360 / lobes)
        p = (at[0] + 0.45 * r * np.cos(a), at[1] + 0.45 * r * np.sin(a))
        c.circle(p, 0.5 * r, color=k.GENE, width=0.0, fill=tint(k.GENE, 0.3))


def granules(c, at, r, nseed, kcol=k.COMMIT, count=7):
    rng = np.random.default_rng(nseed)
    for _ in range(count):
        a, d = rng.uniform(0, 2 * np.pi), rng.uniform(0.2, 0.7) * r
        c.circle((at[0] + d * np.cos(a), at[1] + d * np.sin(a)), 0.09 * r, color=None, fill=tint(kcol, 0.2))


def g_red(c, at):
    c.circle(at, 0.3, color=M, width=0.9, fill=tint(M, 0.88))
    c.circle(at, 0.13, color=M, width=0.6)


def g_platelet(c, at):
    for dx, dy in ((-0.08, 0.05), (0.1, -0.06)):
        c.path(k.blob((at[0] + dx, at[1] + dy), 0.1, 0.08, 3, wobble=0.3, n=12), color=M, width=0.7,
               closed=True, fill=tint(M, 0.7))


def g_neutrophil(c, at):
    body(c, at, 0.3, 11)
    nucleus(c, at, 0.18, lobes=3)


def g_eosinophil(c, at):
    body(c, at, 0.3, 12)
    nucleus(c, at, 0.17, lobes=2)
    granules(c, at, 0.3, 21, kcol=k.COMMIT, count=6)


def g_basophil(c, at):
    body(c, at, 0.3, 13)
    nucleus(c, at, 0.15, lobes=1)
    granules(c, at, 0.3, 31, kcol=k.GENE, count=9)


def g_macrophage(c, at):
    out = k.blob(at, 0.36, 0.3, 14, wobble=0.22, n=28)
    c.path(out, color=M, width=0.9, closed=True, fill=tint(M, 0.88))
    nucleus(c, (at[0] + 0.05, at[1]), 0.15, lobes=1)


def g_plain(c, at):
    body(c, at, 0.28, 15)
    nucleus(c, at, 0.19, lobes=1)


def g_tcell(c, at):
    body(c, at, 0.28, 16)
    nucleus(c, at, 0.18, lobes=1)
    c.segment((at[0] + 0.28, at[1]), (at[0] + 0.42, at[1]), color=M, width=0.8)


def g_nk(c, at):
    body(c, at, 0.3, 17)
    nucleus(c, at, 0.15, lobes=1)
    granules(c, at, 0.3, 41, kcol=k.MATURE, count=5)


MYELOID = (("red blood cells", g_red), ("platelets", g_platelet), ("neutrophil", g_neutrophil),
           ("eosinophil", g_eosinophil), ("basophil", g_basophil), ("macrophage", g_macrophage))
LYMPHOID = (("B cell", g_plain), ("T cell", g_tcell), ("natural killer cell", g_nk))


@figure("c1-16-blood-tree", size=(5.0, 3.6), aspect="auto",
        alt="A tree. At the root, one blood stem cell with a loop arrow for self-renewal. It splits into a myeloid "
            "branch and a lymphoid branch. The myeloid branch leads to red blood cells, platelets, a neutrophil, an "
            "eosinophil, a basophil and a macrophage. The lymphoid branch leads to a B cell, a T cell and a natural "
            "killer cell. Cells grow more specialised from root to tip.")
def blood_tree(c):
    root = (0.0, 0.0)
    k.cell(c, root, 0.62, kind=k.STEM, seed=1)
    k.loop_arrow(c, (root[0], root[1] + 0.8), 0.45)
    c.text((root[0] - 0.75, root[1] - 0.05), "blood stem cell", pos="left")
    tips = list(MYELOID) + list(LYMPHOID)
    ys = np.linspace(3.0, -3.0, len(tips))
    my_node = (2.6, float(np.mean(ys[:6])))
    ly_node = (2.6, float(np.mean(ys[6:])))
    c.arrow((root[0] + 0.65, 0.25), (my_node[0] - 0.35, my_node[1]), color=k.COMMIT, width=1.0)
    c.arrow((root[0] + 0.65, -0.25), (ly_node[0] - 0.35, ly_node[1]), color=k.COMMIT, width=1.0)
    c.circle(my_node, 0.3, color=k.COMMIT, width=1.0, fill=tint(k.COMMIT, 0.8))
    c.circle(ly_node, 0.3, color=k.COMMIT, width=1.0, fill=tint(k.COMMIT, 0.8))
    c.text((my_node[0], my_node[1] + 0.42), "myeloid", pos="above", color=k.COMMIT)
    c.text((ly_node[0], ly_node[1] - 0.42), "lymphoid", pos="below", color=k.COMMIT)
    tipx = 6.2
    for i, (name, glyph) in enumerate(tips):
        node = my_node if i < 6 else ly_node
        y = ys[i]
        c.segment((node[0] + 0.3, node[1]), (tipx - 0.4, y), color="muted", width=0.7)
        glyph(c, (tipx, y))
        c.text((tipx + 0.5, y), name, pos="right")
    c.text((0.0, -3.5), "the stem cell divides about once a year; the cells near the tips divide in hours",
           pos="below", color="muted")
