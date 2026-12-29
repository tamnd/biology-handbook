"""Download the genome of phage lambda from the European Nucleotide Archive and write the extract.

The extract is the record J02459.1 in FASTA format, as the archive gives it: one line that starts with ">" and then lines of
60 letters. The archive holds the same record as GenBank.

The file is data from outside. The script reads it only as text.

Run: python3 -I fetch.py          downloads, writes extract/lambda.fasta and SHA256SUMS
     python3 -I fetch.py --count  downloads nothing, prints the counts of the README
The script needs only the Python standard library. Date of the first download: 2026-12-29.
"""

import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "lambda.fasta")
URL = "https://www.ebi.ac.uk/ena/browser/api/fasta/J02459.1"
STOPS = {"TAA", "TAG", "TGA"}


def count():
    with open(OUT, encoding="ascii") as f:
        head, *lines = f.read().split("\n")
    dna = "".join(lines)
    print(head)
    print(len(dna), "letters:", {b: dna.count(b) for b in "ACGT"}, "others:", sum(c not in "ACGT" for c in dna))
    print("G and C: %.2f percent; first half %.2f, second half %.2f" % tuple(
        100 * sum(p.count(b) for b in "GC") / len(p) for p in (dna, dna[: len(dna) // 2], dna[len(dna) // 2:])))
    other = dna[::-1].translate(str.maketrans("ACGT", "TGCA"))
    total = 0
    for name, strand in (("+", dna), ("-", other)):
        for shift in range(3):
            found, start = [], None
            for i in range(shift, len(strand) - 2, 3):
                codon = strand[i:i + 3]
                if start is None and codon == "ATG":
                    start = i
                elif start is not None and codon in STOPS:
                    found.append((i - start) // 3)
                    start = None
            long = [n for n in found if n >= 100]
            total += len(long)
            print(f"strand {name}, frame {shift + 1}: {len(found)} open frames from ATG to a stop, {len(long)} with 100 codons "
                  f"or more before the stop, longest {max(found)} codons")
    print("all six frames with 100 codons or more:", total)


def main():
    if "--count" not in sys.argv:
        request = urllib.request.Request(URL, headers={"User-Agent": "bhb-data-fetch"})
        with urllib.request.urlopen(request, timeout=60) as answer:
            data = answer.read()
        with open(OUT, "wb") as f:
            f.write(data)
        with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="ascii") as f:
            f.write(f"{hashlib.sha256(data).hexdigest()}  extract/lambda.fasta\n")
    count()


if __name__ == "__main__":
    main()
