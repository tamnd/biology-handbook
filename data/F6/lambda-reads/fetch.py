"""Download one small run of reads of phage lambda from the European Nucleotide Archive and write the extract.

The run is SRR22857920, 9,909 pairs of reads of 154 letters, made on an Illumina MiSeq. The extract holds the first 1,000
reads of the second file, because the second read of a pair shows the fall of the quality best. The first reads of a file are
not a random sample: they come from one part of the glass.

The file is data from outside. The script reads it only as text.

Run: python3 -I fetch.py          downloads, writes extract/lambda-reads.fastq and SHA256SUMS
     python3 -I fetch.py --count  downloads nothing, prints the counts of the README
The script needs only the Python standard library. Date of the first download: 2026-12-29.
"""

import gzip
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "lambda-reads.fastq")
GENOME = os.path.join(HERE, "..", "lambda-genome", "extract", "lambda.fasta")
URL = "https://ftp.sra.ebi.ac.uk/vol1/fastq/SRR228/020/SRR22857920/SRR22857920_2.fastq.gz"
MD5 = "693de4b2a67ea2c0714d5dec6814bfbe"  # the sum that the archive gives for the whole file
READS = 1000


def count():
    with open(OUT, encoding="ascii") as f:
        lines = f.read().split("\n")[:-1]
    reads = [(lines[i + 1], [ord(c) - 33 for c in lines[i + 3]]) for i in range(0, len(lines), 4)]
    print(len(reads), "reads,", sum(len(s) for s, _ in reads), "letters, lengths", sorted({len(s) for s, _ in reads}))
    every = [q for _, qs in reads for q in qs]
    print("scores from", min(every), "to", max(every), "mean %.2f" % (sum(every) / len(every)))
    for i in (0, 9, 49, 99, 124, 149, 153):
        column = [qs[i] for _, qs in reads]
        print(f"mean score at letter {i + 1}: {sum(column) / len(column):.2f}")
    wrong = [sum(10 ** (-q / 10) for q in qs) for _, qs in reads]
    print("expected wrong letters: %.1f in all, %d reads with less than 1" % (sum(wrong), sum(w < 1 for w in wrong)))
    print("reads with a mean score of 30 or more:", sum(sum(qs) / len(qs) >= 30 for _, qs in reads))
    if os.path.exists(GENOME):
        with open(GENOME, encoding="ascii") as f:
            dna = "".join(f.read().split("\n")[1:])
        both = dna + "|" + dna[::-1].translate(str.maketrans("ACGT", "TGCA"))
        print("reads whose letters 21 to 45 stand in the genome of lambda:", sum(s[20:45] in both for s, _ in reads))


def main():
    if "--count" not in sys.argv:
        request = urllib.request.Request(URL, headers={"User-Agent": "bhb-data-fetch"})
        with urllib.request.urlopen(request, timeout=120) as answer:
            packed = answer.read()
        if hashlib.md5(packed).hexdigest() != MD5:
            sys.exit("the file is not the one that this script knows")
        data = b"".join(gzip.decompress(packed).splitlines(keepends=True)[:4 * READS])
        with open(OUT, "wb") as f:
            f.write(data)
        with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="ascii") as f:
            f.write(f"{hashlib.sha256(data).hexdigest()}  extract/lambda-reads.fastq\n")
    count()


if __name__ == "__main__":
    main()
