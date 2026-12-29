"""Write the extract of the data lab "Mendel's counts again" of F9, Chapter 7: the counts that Mendel printed in 1866.

The rows were typed from the paper of Mendel (refs/mendel1866.yaml), read on 2026-12-28 in the German text and in an
English translation, and compared with each other. A count in a paper is a fact, and there is nothing to download.

Each row is one class of one table:
  table      a short name of the table; the rows of one table belong together and make one chi-square
  group      the group in which Fisher put the table in 1936 (refs/fisher1936.yaml):
               F2 one character, second generation;  tests which dominant plants breed true;
               two two characters;  three three characters;  gametes the four kinds of egg and pollen;
               plants the first ten plants of the first two experiments;
               extra a table that Fisher used apart from his total
  what       what was counted, in words
  class      the class, in words or in the letters of Mendel
  observed   the count that Mendel printed
  chance     the chance of the class under the rule of Mendel, as a fraction
  source     the reference key

Run: python fetch.py           writes extract/mendel-counts.csv, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the rows, and writes nothing
     python fetch.py --sum     prints the chi-square of each table and of each group
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import os
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "mendel-counts.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")
HEAD = ["table", "group", "what", "class", "observed", "chance", "source"]
SOURCE = "mendel1866"


def table(name, group, what, classes):
    return [[name, group, what, k, n, str(Fraction(p)), SOURCE] for k, n, p in classes]


def rows():
    out = []
    f2 = [("seed-shape", "seeds", "round", 5474, "wrinkled", 1850), ("seed-colour", "seeds", "yellow", 6022, "green", 2001),
          ("coat-colour", "plants", "grey-brown coat", 705, "white coat", 224),
          ("pod-shape", "plants", "inflated pod", 882, "pinched pod", 299),
          ("pod-colour", "plants", "green pod", 428, "yellow pod", 152),
          ("flower-place", "plants", "flowers along the stem", 651, "flowers at the tip", 207),
          ("stem-length", "plants", "long stem", 787, "short stem", 277)]
    for name, what, a, na, b, nb in f2:
        out += table("f2-" + name, "F2", what, [(a, na, "3/4"), (b, nb, "1/4")])
    tests = [("seed-shape", 372, 193), ("seed-colour", 353, 166), ("coat-colour", 64, 36), ("pod-shape", 71, 29),
             ("pod-colour", 60, 40), ("flower-place", 67, 33), ("stem-length", 72, 28), ("pod-colour-again", 65, 35)]
    for name, mixed, pure in tests:
        out += table("test-" + name, "tests", "plants with the dominant form, by their offspring",
                     [("offspring of both forms", mixed, "2/3"), ("offspring all dominant", pure, "1/3")])
    out += table("two-seeds", "extra", "seeds of 15 plants", [("round yellow", 315, "9/16"), ("wrinkled yellow", 101, "3/16"),
                                                             ("round green", 108, "3/16"), ("wrinkled green", 32, "1/16")])
    out += table("two-plants", "two", "plants", [
        ("AB", 38, "1/16"), ("Ab", 35, "1/16"), ("aB", 28, "1/16"), ("ab", 30, "1/16"), ("ABb", 65, "2/16"),
        ("aBb", 68, "2/16"), ("AaB", 60, "2/16"), ("Aab", 67, "2/16"), ("AaBb", 138, "4/16")])
    three = [("1/64", "ABC 8 ABc 14 AbC 9 Abc 11 aBC 8 aBc 10 abC 10 abc 7"),
             ("2/64", "ABCc 22 AbCc 17 aBCc 25 abCc 20 ABbC 15 ABbc 18 aBbC 19 aBbc 24 AaBC 14 AaBc 18 AabC 20 Aabc 16"),
             ("4/64", "ABbCc 45 aBbCc 36 AaBCc 38 AabCc 40 AaBbC 49 AaBbc 48"), ("8/64", "AaBbCc 78")]
    classes = []
    for p, text in three:
        t = text.split()
        classes += [(t[k], int(t[k + 1]), p) for k in range(0, len(t), 2)]
    out += table("three-plants", "three", "plants", classes)
    gametes = [("1", "seeds, eggs of the hybrid with pollen of AB", (20, 23, 25, 22)),
               ("2", "seeds, eggs of the hybrid with pollen of ab", (31, 26, 27, 26)),
               ("3", "seeds, eggs of AB with pollen of the hybrid", (25, 19, 22, 21)),
               ("4", "seeds, eggs of ab with pollen of the hybrid", (24, 25, 22, 27)),
               ("5", "plants, flower colour and stem length", (47, 40, 38, 41))]
    for k, what, n in gametes:
        out += table("gametes-" + k, "gametes", what, [(f"class {j + 1}", n[j], "1/4") for j in range(4)])
    shape = [(45, 12), (27, 8), (24, 7), (19, 10), (32, 11), (26, 6), (88, 24), (22, 10), (28, 6), (25, 7)]
    colour = [(25, 11), (32, 7), (14, 5), (70, 27), (24, 13), (20, 6), (32, 13), (44, 9), (50, 14), (44, 18)]
    for name, a, b, plants in (("shape", "round", "wrinkled", shape), ("colour", "yellow", "green", colour)):
        for k, (x, y) in enumerate(plants, 1):
            out += table(f"plant-{name}-{k:02d}", "plants", f"seeds of plant {k}", [(a, x, "3/4"), (b, y, "1/4")])
    return out


def text():
    f = io.StringIO()
    wr = csv.writer(f, lineterminator="\n")
    wr.writerow(HEAD)
    wr.writerows(rows())
    return f.getvalue()


def chi(rs):
    n = sum(r[4] for r in rs)
    return float(sum((r[4] - n * Fraction(r[5])) ** 2 / (n * Fraction(r[5])) for r in rs))


def report():
    tables, groups = {}, {}
    for r in rows():
        tables.setdefault((r[1], r[0]), []).append(r)
    for (g, t), rs in tables.items():
        assert sum(Fraction(r[5]) for r in rs) == 1, t
        x = chi(rs)
        a, b = groups.get(g, (0, 0))
        groups[g] = (a + x, b + len(rs) - 1)
        print(f"{g:8} {t:24} n = {sum(r[4] for r in rs):5}  k = {len(rs):2}  chi-square = {x:.4f}")
    for g, (x, d) in groups.items():
        print(f"{g:8} chi-square = {x:.4f}  sum of k - 1 = {d}")
    inside = [v for g, v in groups.items() if g != "extra"]
    print(f"total    chi-square = {sum(v[0] for v in inside):.4f}  sum of k - 1 = {sum(v[1] for v in inside)}")


def main():
    if "--sum" in sys.argv:
        report()
        return 0
    want = text().encode("utf-8")
    line = f"{hashlib.sha256(want).hexdigest()}  extract/mendel-counts.csv\n"
    if "--check" in sys.argv:
        ok = open(OUT, "rb").read() == want and open(SUMS, encoding="utf-8").read() == line
        print("The extract is right." if ok else "The extract has changed.")
        return 0 if ok else 1
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(want)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"{len(rows())} rows written.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
