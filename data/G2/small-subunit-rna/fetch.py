"""Write the extracts of the data set "Small-subunit ribosomal RNA of thirteen" of G2, Chapter 15, and check them.

In 1977 Woese and Fox compared the 16S or 18S ribosomal RNA of thirteen organisms by the words that ribonuclease T1 cuts out of it
(doi 10.1073/pnas.74.11.5088, Table 1). This set holds their printed table, a sequence of today for each of the thirteen, and the
same table computed again from the sequences. The sequences come from the European Nucleotide Archive, read on 2026-12-29 with
https://www.ebi.ac.uk/ena/browser/api/ . The archive puts no restriction on the use of its data (LICENSE.md).

Rules of the computation. The enzyme cuts after each G, so a word is a run without G and then one G. Only words of 6 letters or
more count. N(A) is the number of letters in all such words of A, each copy counted. N(AB) is the number of letters in the words
that A and B share; a word that is there twice in both counts twice. S = 2 N(AB) / (N(A) + N(B)). Words with an unread letter N are
left out. The enzyme of 1977 also saw bases that the cell had changed after copying; a sequence of the gene does not show them.

extract/records.csv        one row for each of the thirteen, in the order of the table of 1977.
  number, group            the number in the table of 1977, and the group: eukaryote, bacterium or archaeon
  name_1977                the name as printed in 1977
  name                     the name in the archive
  accession, places        the record, and the places when the RNA gene is a part of a longer record
  length                   letters of the sequence
  words, letters           the words of 6 letters or more, and the letters in them, N(A)
extract/sequences.fa       the thirteen sequences as RNA, with U for T. Some records lack a few letters at the ends.
extract/sab-1977.csv       the table as printed in 1977, typed from the page and checked against its mirror half.
extract/sab-today.csv      the same table, computed from sequences.fa, to 4 places.
extract/shared-words.csv   each word of 6 letters or more, the number of the thirteen that have it, and their numbers.
extract/tree-1977.nwk      the tree by average linkage from sab-1977.csv. The length of a path between two tips is 1 - S.
extract/tree-today.nwk     the same from sab-today.csv.

Run: python fetch.py            downloads the records, writes extract/ and SHA256SUMS
     python fetch.py --check    checks the extracts against SHA256SUMS and computes them again from sequences.fa, and writes nothing
The script needs only the Python standard library.
"""

import csv
import gzip
import hashlib
import io
import os
import re
import sys
import time
import urllib.request
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
SERVER = "https://www.ebi.ac.uk/ena/browser/api/fasta/"
E, B, A = "eukaryote", "bacterium", "archaeon"
# number, group, name in 1977, name in the archive, accession, first place, last place, strand
LIST = [
    (1, E, "Saccharomyces cerevisiae, 18S", "Saccharomyces cerevisiae", "V01335", 0, 0, 1),
    (2, E, "Lemna minor, 18S", "Lemna minor", "KJ400889", 485, 2252, 1),
    (3, E, "L cell, 18S", "Mus musculus", "X00686", 0, 0, 1),
    (4, B, "Escherichia coli", "Escherichia coli", "J01859", 0, 0, 1),
    (5, B, "Chlorobium vibrioforme", "Chlorobium vibrioforme", "M62791", 0, 0, 1),
    (6, B, "Bacillus firmus", "Cytobacillus firmus", "CP084990", 175270, 176819, 1),
    (7, B, "Corynebacterium diphtheriae", "Corynebacterium diphtheriae", "CP196056", 2378402, 2379921, -1),
    (8, B, "Aphanocapsa 6714", "Synechocystis sp. PCC 6714", "CP007542", 1155232, 1156722, 1),
    (9, B, "Chloroplast (Lemna)", "Lemna minor, chloroplast", "DQ400350", 106162, 107648, 1),
    (10, A, "Methanobacterium thermoautotrophicum", "Methanothermobacter thermautotrophicus", "Z37156", 0, 0, 1),
    (11, A, "M. ruminantium strain M-1", "Methanobrevibacter ruminantium M1", "CP001719", 760889, 762324, 1),
    (12, A, "Methanobacterium sp., Cariaco isolate JR-1", "Methanoculleus marisnigri JR1", "CP000562", 1822651, 1824115, -1),
    (13, A, "Methanosarcina barkeri", "Methanosarcina barkeri", "JAMXHR010000009.1:3081..4557:rRNA", 0, 0, 1),
]
TABLE_1977 = """
- .29 .33 .05 .06 .08 .09 .11 .08 .11 .11 .08 .08
.29 - .36 .10 .05 .06 .10 .09 .11 .10 .10 .13 .07
.33 .36 - .06 .06 .07 .07 .09 .06 .10 .10 .09 .07
.05 .10 .06 - .24 .25 .28 .26 .21 .11 .12 .07 .12
.06 .05 .06 .24 - .22 .22 .20 .19 .06 .07 .06 .09
.08 .06 .07 .25 .22 - .34 .26 .20 .11 .13 .06 .12
.09 .10 .07 .28 .22 .34 - .23 .21 .12 .12 .09 .10
.11 .09 .09 .26 .20 .26 .23 - .31 .11 .11 .10 .10
.08 .11 .06 .21 .19 .20 .21 .31 - .14 .12 .10 .12
.11 .10 .10 .11 .06 .11 .12 .11 .14 - .51 .25 .30
.11 .10 .10 .12 .07 .13 .12 .11 .12 .51 - .25 .24
.08 .13 .09 .07 .06 .06 .09 .10 .10 .25 .25 - .32
.08 .07 .07 .12 .09 .12 .10 .10 .12 .30 .24 .32 -
"""
TIPS = ["yeast", "duckweed", "mouse", "E_coli", "Chlorobium", "Bacillus", "Corynebacterium", "cyanobacterium", "chloroplast",
        "M_thermautotrophicus", "M_ruminantium", "M_marisnigri", "M_barkeri"]
FILES = ["records.csv", "sequences.fa", "sab-1977.csv", "sab-today.csv", "shared-words.csv", "tree-1977.nwk", "tree-today.nwk"]


def get(accession, a, b, strand):
    url = SERVER + accession + (f"?range={a}-{b}" if a else "")
    for _ in range(4):
        with urllib.request.urlopen(url, timeout=120) as r:
            raw = r.read()
        raw = gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw
        s = "".join(raw.decode("ascii").splitlines()[1:]).upper()
        if s:
            break
        time.sleep(2)
    if a:
        assert len(s) == b - a + 1, (accession, len(s))
    if strand < 0:
        s = s[::-1].translate(str.maketrans("ACGT", "TGCA"))
    return s.replace("T", "U")


def words(s):
    return Counter(w for w in re.findall(r"[^G]*G", s) if len(w) >= 6 and "N" not in w)


def letters(c):
    return sum(len(w) * n for w, n in c.items())


def table(head, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(head)
    w.writerows(rows)
    return buf.getvalue().encode("utf-8")


def tree(s):
    """Average linkage. s[i][j] is the share of the pair; the distance is 1 - s."""
    d = {(i, j): 1 - s[i][j] for i in range(13) for j in range(13) if i != j}
    cl = {i: (TIPS[i], 0.0, 1) for i in range(13)}
    new = 13
    while len(cl) > 1:
        a, b = min((p for p in d if p[0] < p[1]), key=lambda p: (round(d[p], 9), p))
        h = d[a, b] / 2
        (na, ha, ka), (nb, hb, kb) = cl.pop(a), cl.pop(b)
        for c in cl:
            d[new, c] = d[c, new] = (d[a, c] * ka + d[b, c] * kb) / (ka + kb)
        d = {p: v for p, v in d.items() if a not in p and b not in p}
        cl[new] = (f"({na}:{h - ha:.4f},{nb}:{h - hb:.4f})", h, ka + kb)
        new += 1
    return (next(iter(cl.values()))[0] + ";\n").encode("ascii")


def build(seqs):
    old = [[None if x == "-" else float(x) for x in r.split()] for r in TABLE_1977.strip().splitlines()]
    assert all(old[i][j] == old[j][i] for i in range(13) for j in range(13))
    cat = [words(s) for s in seqs]
    n = [letters(c) for c in cat]
    now = [[2 * sum(len(w) * min(a[w], b[w]) for w in a) / (n[i] + n[j]) for j, b in enumerate(cat)] for i, a in enumerate(cat)]
    head = ["number"] + list(range(1, 14))
    rec = [(k, g, a, b, acc, f"{'complement ' if t < 0 else ''}{p}..{q}" if p else "all", len(s), sum(c.values()), m)
           for (k, g, a, b, acc, p, q, t), s, c, m in zip(LIST, seqs, cat, n, strict=True)]
    where = {w: [i + 1 for i, c in enumerate(cat) if w in c] for c in cat for w in c}
    return {
        "records.csv": table(["number", "group", "name_1977", "name", "accession", "places", "length", "words", "letters"], rec),
        "sequences.fa": "".join(f">{r[0]} {r[3]} {r[4]} {r[5]}\n" + "\n".join(s[i:i + 60] for i in range(0, len(s), 60)) + "\n"
                                for r, s in zip(rec, seqs, strict=True)).encode("ascii"),
        "sab-1977.csv": table(head, [[i + 1] + ["" if x is None else f"{x:.2f}" for x in r] for i, r in enumerate(old)]),
        "sab-today.csv": table(head, [[i + 1] + ["" if i == j else f"{x:.4f}" for j, x in enumerate(r)] for i, r in enumerate(now)]),
        "shared-words.csv": table(["word", "number_of_organisms", "organisms"],
                                  [(w, len(v), " ".join(map(str, v))) for w, v in sorted(where.items(), key=lambda x: (-len(x[1]), -len(x[0]), x[0]))]),
        "tree-1977.nwk": tree(old),
        "tree-today.nwk": tree(now),
    }


def check():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="ascii") as f:
        for line in f:
            want, name = line.split()
            with open(os.path.join(HERE, name), "rb") as g:
                if hashlib.sha256(g.read()).hexdigest() != want:
                    sys.exit(f"{name}: changed")
    with open(os.path.join(OUT, "sequences.fa"), encoding="ascii") as f:
        seqs = ["".join(p.splitlines()[1:]) for p in f.read().split(">")[1:]]
    for name, data in build(seqs).items():
        with open(os.path.join(OUT, name), "rb") as g:
            if g.read() != data:
                sys.exit(f"{name}: does not follow from sequences.fa")
    print("all extracts agree with SHA256SUMS and with the sequences")


def main():
    if sys.argv[1:] == ["--check"]:
        return check()
    if len(sys.argv) != 1:
        sys.exit(__doc__)
    seqs = []
    for _, _, _, _, acc, a, b, t in LIST:
        seqs.append(get(acc, a, b, t))
        time.sleep(0.4)
    os.makedirs(OUT, exist_ok=True)
    done = build(seqs)
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="ascii") as f:
        for name in FILES:
            with open(os.path.join(OUT, name), "wb") as g:
                g.write(done[name])
            f.write(f"{hashlib.sha256(done[name]).hexdigest()}  extract/{name}\n")


if __name__ == "__main__":
    main()
