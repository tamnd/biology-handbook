"""Write the extract of lin-4, let-7 and the end of the lin-14 message (G2, Chapter 12), and check it.

The small RNAs come from miRBase, release 23.1 (https://www.mirbase.org/download/mature.fa and hairpin.fa), which is in the
public domain [@kozomara2019]. The ends of the lin-14 genes come from Ensembl (https://rest.ensembl.org) [@ensembl2024]. Both were
read on 2026-12-29.

extract/utr-elegans.fa    the part of the lin-14 message of C. elegans behind the stop codon, 1604 letters: transcript
                          T25C12.1a.1, genome WBcel235, chromosome X, places 11,484,268 to 11,485,871
extract/utr-briggsae.fa   the 1400 letters behind the stop codon of lin-14 of C. briggsae: gene WBGene00036988, transcript
                          CBG17326a.1, genome CB4, chromosome X, places 5,061,858 down to 5,060,459. The entry has no
                          marked end of the message, so the file may hold more than the message does.
extract/small-rnas.csv    name, species, accession and letters of the small RNAs and of two precursors
extract/sites.csv         every UCAGG in the two files: species, place of its U, the letters around it (12 before, 10 from
                          the U on), and whether the seed match UCAGGG is complete

All letters are written as RNA, from 5' to 3'.

Run: python fetch.py mature.fa hairpin.fa   reads Ensembl over the network and writes extract/ and SHA256SUMS
     python fetch.py --check                checks extract/ against SHA256SUMS and finds the places again; writes nothing
"""

import csv
import hashlib
import io
import re
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "extract"
SUMS = HERE / "SHA256SUMS"
REGIONS = {
    "elegans": ("Caenorhabditis elegans", "caenorhabditis_elegans/X:11484268..11485871:1", 1604),
    "briggsae": ("Caenorhabditis briggsae", "caenorhabditis_briggsae/X:5060459..5061858:-1", 1400),
}
MATURE = ["cel-lin-4-5p", "cel-let-7-5p", "cel-miR-48-5p", "cel-miR-84-5p", "cel-miR-241-5p", "hsa-let-7a-5p",
          "hsa-miR-206-3p", "ath-miR165a-3p"]
HAIRPINS = ["cel-lin-4", "cel-let-7"]


def fasta(path):
    """The records of a FASTA file as {first word: (accession, species, letters)}."""
    out = {}
    for part in Path(path).read_text(encoding="utf-8").split(">")[1:]:
        head, _, body = part.partition("\n")
        words = head.split()
        out[words[0]] = (words[1], " ".join(words[2:4]), body.replace("\n", ""))
    return out


def letters(name):
    return "".join((OUT / f"utr-{name}.fa").read_text(encoding="utf-8").split("\n")[1:])


def sites():
    f = io.StringIO()
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["species", "place", "before", "from_u", "whole_seed_match"])
    for name, (species, _, _) in REGIONS.items():
        rna = letters(name)
        for m in re.finditer("(?=UCAGG)", rna):
            k = m.start()
            w.writerow([species, k + 1, rna[k - 12:k], rna[k:k + 10], "yes" if rna[k + 5] == "G" else "no"])
    return f.getvalue()


def main():
    names = ["utr-elegans.fa", "utr-briggsae.fa", "small-rnas.csv", "sites.csv"]
    if "--check" in sys.argv[1:]:
        want = dict(reversed(line.split("  ")) for line in SUMS.read_text(encoding="utf-8").splitlines())
        good = all(want[f"extract/{n}"] == hashlib.sha256((OUT / n).read_bytes()).hexdigest() for n in names)
        good = good and sites() == (OUT / "sites.csv").read_text(encoding="utf-8")
        good = good and all(len(letters(n)) == size for n, (_, _, size) in REGIONS.items())
        print("The extract has its checksums, and the places come out the same." if good else "The extract differs.")
        return 0 if good else 1
    OUT.mkdir(exist_ok=True)
    for name, (species, region, size) in REGIONS.items():
        url = f"https://rest.ensembl.org/sequence/region/{region}?content-type=text/plain"
        rna = urllib.request.urlopen(url, timeout=60).read().decode().strip().upper().replace("T", "U")
        assert len(rna) == size and not set(rna) - set("ACGU"), (name, len(rna))
        rows = [rna[k:k + 60] for k in range(0, size, 60)]
        text = f">lin-14 of {species}, {size} letters behind the stop codon\n" + "\n".join(rows) + "\n"
        (OUT / f"utr-{name}.fa").write_text(text, encoding="utf-8")
    mature, hairpin = fasta(sys.argv[1]), fasta(sys.argv[2])
    with (OUT / "small-rnas.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["name", "kind", "species", "accession", "letters"])
        for kind, table, wanted in (("microRNA", mature, MATURE), ("precursor", hairpin, HAIRPINS)):
            for n in wanted:
                accession, species, rna = table[n]
                w.writerow([n, kind, species, accession, rna])
    (OUT / "sites.csv").write_text(sites(), encoding="utf-8")
    SUMS.write_text("".join(f"{hashlib.sha256((OUT / n).read_bytes()).hexdigest()}  extract/{n}\n" for n in names), encoding="utf-8")
    print((OUT / "sites.csv").read_text(encoding="utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
