"""Write the extracts of the data set "The human beta-globin gene" of G2, Chapter 6, and check them.

The input is transcript ENST00000335295 (version 4) of gene ENSG00000244734 (HBB) in Ensembl release 116, on the reverse strand of
chromosome 11 of the human reference genome GRCh38, read with the REST service https://rest.ensembl.org on 2026-12-29. Ensembl
puts no restriction on the use of its data (LICENSE.md).

Places in the gene. Place 1 is the first base of the message, the base that carries the cap. The gene has the places 1 to 1608.
The base before place 1 has the place -1: there is no place 0. All sequences are the coding strand, from 5' to 3', with T for U.

extract/gene.fa      500 bases before the gene, the gene, and 300 bases after its end: places -500 to 1908.
extract/parts.csv    one row for each exon and each intron, in order.
  part          exon 1, intron 1, exon 2, intron 2, exon 3
  start, end    the first and the last place in the gene
  length        the number of bases
  chr11_start, chr11_end   the same two bases on chromosome 11 of GRCh38. The numbers fall, because the gene is on the reverse strand
  first, last   the first and the last six bases of the part
  coding        for an exon, the number of its bases that belong to a codon, the stop codon included
  phase         for an exon, how many bases of a codon the exons before it have already used (0, 1 or 2) at its first coding base
extract/codons.csv   one row for each of the 147 codons and for the stop codon.
  number        1 is the ATG of the start. Older papers count from the valine after it, so their number is one lower
  codon, amino_acid   the three bases and the one-letter code; * is the stop
  place_1, place_2, place_3   the places of the three bases in the gene
  exons         the exon that holds the codon, or two exons, as "1+2"
extract/signals.csv  places of short signals in the sequence, found by a search for their letters.
extract/protein.fa   the protein that the 147 codons give. It is the sequence of UniProt entry P68871.

Run: python fetch.py            downloads the record, writes extract/ and SHA256SUMS
     python fetch.py --check    checks the extracts against SHA256SUMS and the sequence against itself, and writes nothing
The script needs only the Python standard library.
"""

import csv
import hashlib
import io
import json
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SERVER = "https://rest.ensembl.org"
ID = "ENST00000335295"
BEFORE, AFTER = 500, 300
FILES = ["gene.fa", "parts.csv", "codons.csv", "signals.csv", "protein.fa"]
BASES = "TCAG"
CODE = dict(
    zip(
        [a + b + c for a in BASES for b in BASES for c in BASES],
        "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG",
        strict=True,
    )
)


def get(path):
    request = urllib.request.Request(SERVER + path, headers={"Accept": "application/json"})
    with urllib.request.urlopen(request, timeout=60) as r:
        return json.load(r)


def table(head, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(head)
    w.writerows(rows)
    return buf.getvalue().encode("utf-8")


def fasta(name, s):
    return (f">{name}\n" + "\n".join(s[i : i + 60] for i in range(0, len(s), 60)) + "\n").encode("ascii")


def place(i):
    """The place in the gene of the base with index i of the downloaded piece."""
    p = i - BEFORE
    return p + 1 if p >= 0 else p


def build():
    record = get(f"/lookup/id/{ID}?expand=1")
    assert record["strand"] == -1 and record["seq_region_name"] == "11" and record["version"] == 4
    piece = get(f"/sequence/id/{ID}?type=genomic;expand_5prime={BEFORE};expand_3prime={AFTER}")["seq"]
    top = record["end"]
    gene = piece[BEFORE:-AFTER]
    assert len(gene) == top - record["start"] + 1
    exons = sorted((top - e["end"] + 1, top - e["start"] + 1) for e in record["Exon"])
    first_coding = top - record["Translation"]["end"] + 1
    last_coding = top - record["Translation"]["start"] + 1

    def cut(a, b):
        return gene[a - 1 : b]

    parts, used = [], 0
    for n, (a, b) in enumerate(exons, 1):
        coding = max(0, min(b, last_coding) - max(a, first_coding) + 1)
        parts.append([f"exon {n}", a, b, coding, used % 3])
        used += coding
        if n < len(exons):
            a, b = b + 1, exons[n][0] - 1
            assert cut(a, a + 1) == "GT" and cut(b - 1, b) == "AG"
            parts.append([f"intron {n}", a, b, "", ""])
    rows = [
        (name, a, b, b - a + 1, top - a + 1, top - b + 1, cut(a, b)[:6], cut(a, b)[-6:], coding, phase)
        for name, a, b, coding, phase in parts
    ]
    head = ["part", "start", "end", "length", "chr11_start", "chr11_end", "first", "last", "coding", "phase"]
    where = [
        (p, n) for n, (a, b) in enumerate(exons, 1) for p in range(a, b + 1) if first_coding <= p <= last_coding
    ]
    codons, protein = [], ""
    for i in range(0, len(where), 3):
        three = where[i : i + 3]
        word = "".join(gene[p - 1] for p, _ in three)
        held = "+".join(str(n) for n in sorted({n for _, n in three}))
        codons.append((i // 3 + 1, word, CODE[word], *(p for p, _ in three), held))
        protein += CODE[word]
    assert codons[0][1] == "ATG" and protein.index("*") == len(protein) - 1 == 147
    assert "".join(cut(a, b) for a, b in exons) == get(f"/sequence/id/{ID}?type=cdna")["seq"]
    assert protein[:-1] == get(f"/sequence/id/{ID}?type=protein")["seq"]
    signals = []
    for name, word, low, high in (
        ("CACC box, far", "CACCC", -110, -100),
        ("CACC box, near", "CACCC", -95, -85),
        ("CCAAT box", "CCAAT", -80, -70),
        ("TATA box", "CATAAAA", -40, -25),
        ("branch point region of intron 1", "CACTGAC", 143, 272),
        ("signal for cutting and tailing", "AATAAA", 1346, 1608),
    ):
        i = piece.index(word, BEFORE + low if low < 0 else BEFORE + low - 1)
        assert low <= place(i) <= high and word == piece[i : i + len(word)]
        signals.append((name, word, place(i), place(i + len(word) - 1)))
    return {
        "gene.fa": fasta(f"HBB {ID}.4 GRCh38 chr11 reverse strand, places -{BEFORE} to {len(gene) + AFTER}", piece),
        "parts.csv": table(head, rows),
        "codons.csv": table(["number", "codon", "amino_acid", "place_1", "place_2", "place_3", "exons"], codons),
        "signals.csv": table(["signal", "letters", "start", "end"], signals),
        "protein.fa": fasta("HBB protein of 147 residues, with the first methionine", protein[:-1]),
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
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    done = build()
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="ascii") as f:
        for name in FILES:
            with open(os.path.join(HERE, "extract", name), "wb") as g:
                g.write(done[name])
            f.write(f"{hashlib.sha256(done[name]).hexdigest()}  extract/{name}\n")


if __name__ == "__main__":
    main()
