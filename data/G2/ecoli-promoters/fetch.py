"""Write the extracts of the data set "Fifty-three promoters of Escherichia coli" of G2, Chapter 5, and check them.

Two inputs are read from the network:
  the table of promoters   UCI Machine Learning Repository, data set 67 (doi 10.24432/C5S01D). Its 53 lines with a plus sign
                           are pieces of 57 bases around the start of a message, from the compilation of Harley and Reynolds
                           (1987).
  the genome               Escherichia coli K-12 MG1655, entry U00096.3, from the European Nucleotide Archive.

Places. The first base of the message is place 1, the base before it is place -1, and there is no place 0. A piece goes from
place -50 to place 7. All sequences are the coding strand, from 5' to 3'. The start in the table is that of the old papers,
and some starts may be wrong by a few bases.

Choice of the two boxes, one rule for all pieces. Try each place from -17 to -8 for the first base of the -10 box, and 15 to
19 bases between the boxes. Count the bases that agree with TTGACA and with TATAAT. Take the pair with the most bases in
agreement; if two are equal, the one whose gap is nearest to 17, then the one whose -10 box ends nearest to six bases before
the start.

extract/promoters.csv   one row for each promoter
  name, sequence     as in the table, the letters in capitals
  start35, start10   place of the first base of each box
  spacer             the number of bases between the boxes
  match35, match10   bases in agreement with TTGACA and TATAAT; score is their sum, 12 at most
  strand, place      strand and place of the first base of the message in U00096.3, empty if the piece was not found
  differences        the number of bases that differ from the genome
extract/columns.csv     the number of A, C, G and T at each place of the 53 pieces, before any choice of boxes
extract/scores.csv      for each score the number of promoters, and of 10,000 pieces of 57 bases from random places of the
                        genome, with the same rule; genome_sites is the number of places of the genome, on both strands,
                        where a -10 box could start and where the best pair has this score
extract/random-pieces.csv   the first 100 of the random pieces, with the same columns as the promoters
extract/lpp.fa          the gene lpp from place -50 to place 330

Run: python fetch.py            downloads the two inputs, writes extract/ and SHA256SUMS
     python fetch.py --check    checks the extracts against SHA256SUMS, and writes nothing
The script needs only the Python standard library.
"""

import csv
import hashlib
import io
import os
import random
import re
import sys
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
TABLE = "https://archive.ics.uci.edu/static/public/67/molecular+biology+promoter+gene+sequences.zip"
GENOME = "https://www.ebi.ac.uk/ena/browser/api/fasta/U00096.3"
FILES = ["promoters.csv", "columns.csv", "scores.csv", "random-pieces.csv", "lpp.fa"]
BOX35, BOX10 = "TTGACA", "TATAAT"
SPACERS = (15, 16, 17, 18, 19)
START = 50  # index of place 1 in a piece
LPP = 1757383  # place of the first base of the message of lpp in U00096.3, on the strand of the entry


def get(url):
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request, timeout=300) as r:
        return r.read()


def turned(s):
    return s[::-1].translate(str.maketrans("ACGT", "TGCA"))


def agree(a, b):
    return sum(x == y for x, y in zip(a, b, strict=True))


def place(i):
    return i - START if i < START else i - START + 1


def boxes(s):
    """(start35, start10, spacer, match35, match10, score) of the best pair, as places."""
    best = None
    for i in range(33, 43):
        for gap in SPACERS:
            j = i - gap - 6
            if j < 0:
                continue
            a, b = agree(s[j : j + 6], BOX35), agree(s[i : i + 6], BOX10)
            key = (a + b, -abs(gap - 17), -abs(START - i - 12))
            if best is None or key > best[0]:
                best = (key, (place(j), place(i), gap, a, b, a + b))
    return best[1]


def find(s, strands):
    """(strand, place of the first base of the message, differences) of the best hit with a common word of 14 bases."""
    best = ("", "", "")
    for sign, g in strands:
        for o in range(0, 44):
            hit = g.find(s[o : o + 14])
            while hit >= 0:
                i = hit - o
                d = len(s) - agree(s, g[i : i + 57])
                if d <= 14 and (best[2] == "" or d < best[2]):
                    at = i + START + 1
                    best = (sign, at if sign == "+" else len(g) + 1 - at, d)
                hit = g.find(s[o : o + 14], hit + 1)
    return best


def genome_sites(strands):
    count = [0] * 13
    for _, g in strands:
        n = len(g)
        hit35 = [0] * n
        hit10 = [0] * n
        for word, hits in ((BOX35, hit35), (BOX10, hit10)):
            for k, letter in enumerate(word):
                for m in re.finditer(letter, g):
                    if m.start() >= k:
                        hits[m.start() - k] += 1
        for i in range(25, n - 5):
            count[hit10[i] + max(hit35[i - 25], hit35[i - 24], hit35[i - 23], hit35[i - 22], hit35[i - 21])] += 1
    return count


def table(rows):
    buf = io.StringIO()
    csv.writer(buf, lineterminator="\n").writerows(rows)
    return buf.getvalue().encode("ascii")


def build():
    with zipfile.ZipFile(io.BytesIO(get(TABLE))) as z:
        text = z.read("promoters.data").decode("ascii")
    pieces = []
    for line in text.splitlines():
        kind, name, s = (x.strip() for x in line.split(","))
        if kind == "+":
            pieces.append((name, s.upper()))
    assert len(pieces) == 53 and all(len(s) == 57 for _, s in pieces)
    genome = "".join(get(GENOME).decode("ascii").splitlines()[1:]).upper()
    assert len(genome) == 4641652
    strands = (("+", genome), ("-", turned(genome)))
    top = ["name", "sequence", "start35", "start10", "spacer", "match35", "match10", "score", "strand", "place"]
    rows = [[*top, "differences"]]
    rows += [[name, s, *boxes(s), *find(s, strands)] for name, s in pieces]
    columns = [["place", *"ACGT"]]
    columns += [[place(p), *(sum(s[p] == b for _, s in pieces) for b in "ACGT")] for p in range(57)]
    rng, some = random.Random(5), []
    while len(some) < 10000:
        at = rng.randrange(len(genome) - 57)
        sign, g = strands[0] if rng.random() < 0.5 else strands[1]
        some.append((sign, at + START + 1 if sign == "+" else len(g) - at - START, g[at : at + 57]))
    found = [boxes(s) for _, _, s in some]
    chance = [[*top[:8], "strand", "place", "differences"]]
    chance += [[f"R{k + 1}", some[k][2], *found[k], some[k][0], some[k][1], 0] for k in range(100)]
    everywhere = genome_sites(strands)
    scores = [["score", "promoters", "random", "genome_sites"]]
    for n in range(13):
        scores.append([n, sum(r[7] == n for r in rows[1:]), sum(b[5] == n for b in found), everywhere[n]])
    lpp = genome[LPP - 1 - START : LPP + 329]
    fasta = ">lpp of Escherichia coli K-12 MG1655, U00096.3, places -50 to 330 (330 bases from the first base of the message)\n"
    fasta += "".join(lpp[i : i + 60] + "\n" for i in range(0, len(lpp), 60))
    return dict(zip(FILES, [table(rows), table(columns), table(scores), table(chance), fasta.encode("ascii")], strict=True))


def check():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="ascii") as f:
        for line in f:
            want, name = line.split()
            with open(os.path.join(HERE, name), "rb") as g:
                if hashlib.sha256(g.read()).hexdigest() != want:
                    sys.exit(f"{name}: changed")
    print("all extracts agree with SHA256SUMS")


def main():
    if sys.argv[1:] == ["--check"]:
        return check()
    if len(sys.argv) != 1:
        sys.exit(__doc__)
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    done = build()
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="ascii") as f:
        for name in FILES:
            with open(os.path.join(HERE, "extract", name), "wb") as g:
                g.write(done[name])
            f.write(f"{hashlib.sha256(done[name]).hexdigest()}  extract/{name}\n")


if __name__ == "__main__":
    main()
