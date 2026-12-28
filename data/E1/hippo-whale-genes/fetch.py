"""Download two genes of five mammals from the European Nucleotide Archive, line them up, and write the extract.

The genes are the gene of the milk protein kappa-casein (exon 4) and a large part of BRCA1 (exon 11). Each gene
comes from a camel or a llama, a pig, a cow, a hippopotamus and a whale. The script asks the archive for ten short
records, waits between two requests, and keeps nothing else. The archive holds the same records as GenBank.

One sequence is the ruler of the gene: the hippopotamus for kappa-casein and the cow for BRCA1. Each other sequence is
lined up with the ruler by dynamic programming: +2 for equal letters, -2 for different letters, -6 for a gap, with free
ends. A letter that the ruler does not have is left out, and a letter that another animal does not have is "-".

The files are data from outside. The script reads them only as text.

Run: python3 -I fetch.py          downloads, writes extract/*.csv and SHA256SUMS
     python3 -I fetch.py --count  downloads nothing, counts the sites of the extract that group two animals
     python3 -I fetch.py --repeat downloads nothing, draws 1,000 repeated samples and prints the share of each pair
The script needs only the Python standard library. Date of the first download: 2026-12-28.
"""

import csv
import hashlib
import os
import random
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
API = "https://www.ebi.ac.uk/ena/browser/api/fasta/"
ANIMALS = ["camel", "pig", "cow", "hippo", "whale"]
GENES = {
    "kappa-casein": ("hippo", {
        "camel": "Y10082.1",  # Camelus dromedarius
        "pig": "X51977.1",  # Sus scrofa
        "cow": "X00565.1",  # Bos taurus
        "hippo": "U53889.1",  # Hippopotamus amphibius
        "whale": "U53888.1",  # Balaenoptera physalus, the fin whale
    }),
    "brca1": ("cow", {
        "camel": "AF284012.1",  # Lama glama, the llama, of the camel family
        "pig": "AF284014.1",  # Sus scrofa
        "cow": "AF284013.1",  # Bos taurus
        "hippo": "AF284015.1",  # Hippopotamus amphibius
        "whale": "JN414146.1",  # Eschrichtius robustus, the grey whale
    }),
}


def download(accession):
    request = urllib.request.Request(API + accession, headers={"User-Agent": "bhb-data-fetch"})
    with urllib.request.urlopen(request, timeout=60) as answer:
        text = answer.read().decode("ascii")
    time.sleep(1)
    return "".join(text.split("\n")[1:]).upper()


def line_up(ruler, other):
    n, m, gap = len(ruler), len(other), -6
    above = [0] * (m + 1)
    step = [bytearray(m + 1) for _ in range(n + 1)]
    ends = [(0, 0, m)]
    for i in range(1, n + 1):
        row = [0] * (m + 1)
        for j in range(1, m + 1):
            diagonal = above[j - 1] + (2 if ruler[i - 1] == other[j - 1] else -2)
            up, left = above[j] + gap, row[j - 1] + gap
            best = max(diagonal, up, left)
            row[j] = best
            step[i][j] = 0 if best == diagonal else (1 if best == up else 2)
        above = row
        ends.append((row[m], i, m))
    ends += [(above[j], n, j) for j in range(m + 1)]
    _, i, j = max(ends)
    letters = ["-"] * n
    while i > 0 and j > 0:
        if step[i][j] == 0:
            letters[i - 1] = other[j - 1]
            i, j = i - 1, j - 1
        elif step[i][j] == 1:
            i -= 1
        else:
            j -= 1
    return "".join(letters)


def count(rows, outgroup, three):
    votes = {}
    compared = 0
    for row in rows:
        letters = [row[a] for a in [outgroup] + three]
        if any(x not in "ACGT" for x in letters):
            continue
        compared += 1
        new = [a for a in three if row[a] != row[outgroup]]
        if len(new) == 2 and row[new[0]] == row[new[1]]:
            votes.setdefault(" + ".join(new), []).append(int(row["position"]))
    return compared, votes


def repeat(rows, outgroup, three, samples=1000):
    """The share of the samples, drawn with replacement, in which each pair has the most votes. A tie is shared."""
    compared, votes = count(rows, outgroup, three)
    pairs = [" + ".join([a, b]) for i, a in enumerate(three) for b in three[i + 1:]]
    columns = [k for k, pair in enumerate(pairs, 1) for _ in votes.get(pair, [])]
    columns += [0] * (compared - len(columns))
    dice = random.Random(13)
    wins = [0.0] * 3
    for _ in range(samples):
        drawn = dice.choices(columns, k=compared)
        counts = [drawn.count(k) for k in (1, 2, 3)]
        best = [k for k in range(3) if counts[k] == max(counts)]
        for k in best:
            wins[k] += 1 / len(best)
    return {pair: win / samples for pair, win in zip(pairs, wins)}


def main():
    if sys.argv[1:] == ["--repeat"]:
        genes = {}
        for gene in GENES:
            with open(os.path.join(HERE, "extract", gene + ".csv"), encoding="utf8") as f:
                genes[gene] = list(csv.DictReader(f))
        genes["both"] = [row for gene in GENES for row in genes[gene]]
        for three in (["pig", "hippo", "whale"], ["cow", "hippo", "whale"]):
            for gene, rows in genes.items():
                print(gene, {pair: round(share, 4) for pair, share in repeat(rows, "camel", three).items()})
        return 0
    if sys.argv[1:] == ["--count"]:
        for gene in GENES:
            with open(os.path.join(HERE, "extract", gene + ".csv"), encoding="utf8") as f:
                rows = list(csv.DictReader(f))
            for three in (["pig", "hippo", "whale"], ["cow", "hippo", "whale"], ["pig", "cow", "whale"]):
                compared, votes = count(rows, "camel", three)
                print(gene, "sites compared:", compared)
                for pair, places in sorted(votes.items(), key=lambda v: -len(v[1])):
                    print("   ", pair, len(places), places)
        return 0
    if len(sys.argv) != 1:
        print(__doc__)
        return 2
    sums = []
    for gene, (ruler, accessions) in GENES.items():
        raw = {animal: download(accession) for animal, accession in accessions.items()}
        lined = {animal: line_up(raw[ruler], raw[animal]) for animal in ANIMALS}
        path = os.path.join(HERE, "extract", gene + ".csv")
        with open(path, "w", encoding="utf8", newline="") as f:
            writer = csv.writer(f, lineterminator="\n")
            writer.writerow(["position"] + ANIMALS)
            for i in range(len(raw[ruler])):
                writer.writerow([i + 1] + [lined[a][i] for a in ANIMALS])
        with open(path, "rb") as f:
            sums.append(f"{hashlib.sha256(f.read()).hexdigest()}  extract/{gene}.csv\n")
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf8") as f:
        f.writelines(sums)
    return 0


if __name__ == "__main__":
    sys.exit(main())
