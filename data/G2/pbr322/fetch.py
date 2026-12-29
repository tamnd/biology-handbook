"""Write the extract of the plasmid pBR322 and of the phage lambda (G2, Chapter 13), and check it.

The sequences are the records J01749 (pBR322, a ring) and J02459 (phage lambda) of the European Nucleotide Archive [@enapbr322; @enalambda],
downloaded on 2026-12-29 from https://www.ebi.ac.uk/ena/browser/api/fasta/J01749 and .../J02459.

extract/pbr322.fa          the sequence of pBR322, 4,361 letters; letter 1 follows the middle of the EcoRI site
extract/genes.csv          the places of the three genes and of the origin of copying, as the record gives them; strand -1 means read backwards
extract/sites.csv          each cut of ten enzymes in pBR322: enzyme, site, number of the letter before the cut in the upper strand
extract/pieces.csv         the lengths of the pieces: mix of enzymes, piece number, length in base pairs
extract/lambda-pieces.csv  the pieces of phage lambda DNA (48,502 base pairs, taken as a line) cut by HindIII

The cuts and the lengths were computed by this script from the sequences.

Run: python fetch.py J01749.fa J02459.fa   writes extract/ and SHA256SUMS
     python fetch.py --check               checks the files of extract/ against SHA256SUMS and computes the pieces again; writes nothing
"""

import csv
import hashlib
import re
import sys
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "extract"
SUMS = HERE / "SHA256SUMS"
# site and the number of letters of the site before the cut in the upper strand
SITES = {"EcoRI": ("GAATTC", 1), "HindIII": ("AAGCTT", 1), "EcoRV": ("GATATC", 3), "BamHI": ("GGATCC", 1), "SalI": ("GTCGAC", 1), "PvuII": ("CAGCTG", 3), "NdeI": ("CATATG", 2),
         "PstI": ("CTGCAG", 5), "ScaI": ("AGTACT", 3), "HaeIII": ("GGCC", 2)}
GENES = [("tet", 86, 1276, 1, "carries tetracycline out of the cell"), ("rop", 1915, 2106, 1, "helps to hold the number of copies"), ("ori", 2535, 2535, 1, "copying starts here"),
         ("bla", 3293, 4153, -1, "beta-lactamase, which cuts ampicillin")]
MIXES = [("EcoRI",), ("PstI",), ("BamHI",), ("PvuII",), ("PstI", "BamHI"), ("PstI", "PvuII"), ("BamHI", "PvuII"), ("PstI", "BamHI", "PvuII"), ("HaeIII",)]


def read(path):
    return "".join(x.strip() for x in Path(path).read_text(encoding="ascii").splitlines() if not x.startswith(">")).upper()


def cuts(seq, enzyme, ring):
    site, k = SITES[enzyme]
    long = seq + seq[:len(site) - 1] if ring else seq
    return sorted((m.start() + k) % len(seq) for m in re.finditer(f"(?={site})", long))


def pieces(seq, mix, ring):
    c = sorted({x for e in mix for x in cuts(seq, e, ring)})
    if ring:
        out = [(b - a) % len(seq) or len(seq) for a, b in zip(c, c[1:] + c[:1])]
    else:
        out = [b - a for a, b in zip([0] + c, c + [len(seq)])]
    assert sum(out) == len(seq)
    return sorted(out, reverse=True)


def tables(ring):
    sites = [["enzyme", "site", "cut_after"]] + [[e, SITES[e][0], x] for e in SITES for x in cuts(ring, e, True)]
    rows = [["mix", "piece", "length"]] + [["+".join(m), k + 1, n] for m in MIXES for k, n in enumerate(pieces(ring, m, True))]
    return {"sites.csv": sites, "pieces.csv": rows, "genes.csv": [["name", "first", "last", "strand", "work"], *map(list, GENES)]}


def write(name, rows):
    with (OUT / name).open("w", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows(rows)


def main():
    if "--check" in sys.argv[1:]:
        good = all(hashlib.sha256((HERE / name).read_bytes()).hexdigest() == digest for digest, name in (x.split() for x in SUMS.read_text(encoding="utf-8").splitlines()))
        ring = read(OUT / "pbr322.fa")
        for name, rows in tables(ring).items():
            with (OUT / name).open(newline="", encoding="utf-8") as f:
                good = good and list(csv.reader(f)) == [[str(v) for v in r] for r in rows]
        print("The extract has its checksums, and the pieces agree with the sequence." if good else "The extract differs from the script.")
        return 0 if good else 1
    ring, phage = read(sys.argv[1]), read(sys.argv[2])
    assert (len(ring), len(phage)) == (4361, 48502)
    for a, b in combinations(("PstI", "BamHI", "PvuII"), 2):
        assert len(cuts(ring, a, True)) == len(cuts(ring, b, True)) == 1
    OUT.mkdir(exist_ok=True)
    (OUT / "pbr322.fa").write_text(">pBR322 ENA J01749.1, a ring of 4361 base pairs\n" + "".join(ring[i:i + 60] + "\n" for i in range(0, len(ring), 60)), encoding="ascii")
    for name, rows in tables(ring).items():
        write(name, rows)
    write("lambda-pieces.csv", [["piece", "length"], *([k + 1, n] for k, n in enumerate(pieces(phage, ("HindIII",), False)))])
    SUMS.write_text("".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  extract/{p.name}\n" for p in sorted(OUT.iterdir())), encoding="utf-8")
    print("written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
