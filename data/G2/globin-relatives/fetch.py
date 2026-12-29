"""Write the extracts of the data set "Beta-globin in eight animals" of G2, Chapter 15, and check them.

The sequences are reviewed entries of UniProt, release 2026_04, read on 2026-12-29 with https://rest.uniprot.org . UniProt gives its
data under CC BY 4.0 (LICENSE.md).

extract/aligned.fa    eight chains of 147 places, the first methionine counted. The chain of the frog has one residue less, so it has one
                      "-" after the first methionine. The gap could stand at one of several places near the start with the same count.
extract/counts.csv    one row for each animal
  entry, animal, species
  residues            the length of the chain in UniProt, the first methionine counted
  different           the number of the 147 places at which the letter differs from the human chain; the gap counts as one
extract/delta.csv     the places at which human delta-globin (P02042) differs from human beta-globin: number, beta, delta
extract/same-in-all.csv   the places at which all eight chains have the same residue: number and letter

Run: python fetch.py            downloads the entries, writes extract/ and SHA256SUMS
     python fetch.py --check    checks the extracts against SHA256SUMS, and writes nothing
The script needs only the Python standard library.
"""

import csv
import hashlib
import io
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
LIST = [
    ("P68871", "human", "Homo sapiens"),
    ("P68873", "chimpanzee", "Pan troglodytes"),
    ("P02024", "gorilla", "Gorilla gorilla"),
    ("P02057", "rabbit", "Oryctolagus cuniculus"),
    ("P02088", "mouse", "Mus musculus"),
    ("P02110", "short-beaked echidna", "Tachyglossus aculeatus"),
    ("P02112", "chicken", "Gallus gallus"),
    ("P02132", "African clawed frog", "Xenopus laevis"),
]
FILES = ["aligned.fa", "counts.csv", "delta.csv", "same-in-all.csv"]


def table(head, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(head)
    w.writerows(rows)
    return buf.getvalue().encode("utf-8")


def build():
    raw = {}
    for a in [*(a for a, _, _ in LIST), "P02042"]:
        with urllib.request.urlopen(f"https://rest.uniprot.org/uniprotkb/{a}.fasta", timeout=60) as r:
            raw[a] = "".join(r.read().decode("ascii").splitlines()[1:])
    human, frog = raw["P68871"], raw["P02132"]
    assert len(human) == 147 and len(frog) == 146
    same = [sum(x == y for x, y in zip(human, frog[:i] + "-" + frog[i:], strict=True)) for i in range(1, 147)]
    assert same[0] == max(same) == 67
    delta = raw.pop("P02042")
    al = {a: s if len(s) == 147 else s[:1] + "-" + s[1:] for a, s in raw.items()}
    assert all(len(s) == 147 for s in al.values())
    keep = [(p + 1, human[p]) for p in range(147) if len({s[p] for s in al.values()}) == 1]
    return {
        "aligned.fa": "".join(f">{a} {n}\n{al[a][:75]}\n{al[a][75:]}\n" for a, n, _ in LIST).encode("ascii"),
        "counts.csv": table(["entry", "animal", "species", "residues", "different"],
                            [(a, n, s, len(raw[a]), sum(x != y for x, y in zip(human, al[a], strict=True))) for a, n, s in LIST]),
        "delta.csv": table(["place", "beta", "delta"], [(p + 1, x, y) for p, (x, y) in enumerate(zip(human, delta, strict=True)) if x != y]),
        "same-in-all.csv": table(["place", "residue"], keep),
    }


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
    done = build()
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="ascii") as f:
        for name in FILES:
            with open(os.path.join(HERE, "extract", name), "wb") as g:
                g.write(done[name])
            f.write(f"{hashlib.sha256(done[name]).hexdigest()}  extract/{name}\n")


if __name__ == "__main__":
    main()
