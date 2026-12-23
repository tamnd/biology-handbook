"""F3, Chapter 11, fig:make-a-fat. A fatty acyl group moves from a thioester onto glycerol."""

from _f3_11 import CODE, carbonyl, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A reaction drawn left to right. On the left, a fatty acyl thioester: a long chain R joined to a carbonyl,"
       " joined through a sulphur to a blob marked CoA. Below it, a glycerol drawn as a three-carbon chain with"
       " three O H groups, one of them with its oxygen lone pair marked and a curved arrow reaching up to the"
       " carbonyl carbon of the thioester. After a reaction arrow, on the right: the acyl group now joined to the"
       " glycerol oxygen as an ester, R-CO-O-glycerol, with the thiol HS-CoA released to one side. A note reads a"
       " fatty acyl group moves from the sulphur of coenzyme A onto an oxygen of glycerol: a thioester becomes an"
       " ester.")


@figure("f3-11-make-a-fat", size=(w(1), 3.0), aspect="auto", alt=ALT)
def make_a_fat(c):
    y = 2.3
    # the fatty acyl thioester on the left
    x = 1.1
    c.label((x - 0.5, y), r"\mathrm{R}", pos="center", size="small", color="ink")
    c.segment((x - 0.34, y), (x - 0.1, y), color="ink", width=0.9)
    carbonyl(c, (x, y), color="ink")
    c.segment((x + 0.1, y), (x + 0.34, y), color="ink", width=0.9)
    c.label((x + 0.5, y), r"\mathrm{S}", pos="center", size="small", color="ink")
    c.circle((x + 0.95, y), 0.3, color="ink", width=0.9, fill="light")
    c.label((x + 0.95, y), r"\mathrm{CoA}", pos="center", size="scriptsize", color="ink")
    c.text((x + 0.2, y + 0.75), "fatty acyl thioester", pos="center", size="scriptsize", color="mutedtext")

    # glycerol below with its three OH groups
    gx, gy = 1.1, 0.95
    for k in range(3):
        c.label((gx + 0.5 * k, gy), r"\mathrm{OH}", pos="center", size="scriptsize", color="accent")
    c.text((gx + 0.5, gy - 0.4), "glycerol", pos="center", size="scriptsize", color="mutedtext")
    lone_pair(c, (gx, gy + 0.16), 90, dist=0.1, color="accent")
    push(c, (gx, gy + 0.3), (x - 0.1, 1.5), (x - 0.02, y - 0.1), color="accent")

    # reaction arrow
    c.arrow((2.6, y), (3.4, y), color="ink", width=0.9)

    # the ester product on the right
    x = 4.4
    c.label((x - 0.5, y), r"\mathrm{R}", pos="center", size="small", color="ink")
    c.segment((x - 0.34, y), (x - 0.1, y), color="ink", width=0.9)
    carbonyl(c, (x, y), color="ink")
    c.segment((x + 0.1, y), (x + 0.34, y), color="accent", width=0.9)
    c.label((x + 0.78, y), r"\mathrm{O{-}glycerol}", pos="center", size="scriptsize", color="accent")
    c.text((x + 0.3, y - 0.5), "an ester", pos="center", size="scriptsize", color="accent")
    c.label((x + 0.4, y + 0.7), r"\mathrm{+\ HS{-}CoA}", pos="center", size="scriptsize", color="mutedtext")

    c.text((3.4, 0.42), "a fatty acyl group moves from the sulphur of coenzyme A",
           pos="center", size="footnotesize", color="ink")
    c.text((3.4, 0.14), "onto an oxygen of glycerol: a thioester becomes an ester",
           pos="center", size="footnotesize", color="ink")
