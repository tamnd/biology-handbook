"""Write the globin data of M1, Chapter 16, and check it.

Sequences come from UniProtKB, release 2026_04 (https://www.uniprot.org, CC BY 4.0) [@uniprotm1ch16], read on 2026-12-29.
Times of the last common ancestor come from TimeTree 5 [@kumar2022] (https://timetree.org/api/pairwise/9606/<taxon>).
Places of the genes on the human genome GRCh38 come from Ensembl, release 116 [@ensemblm1ch16], canonical transcripts.

extract/sequences.csv    one row for each chain: UniProt entry and accession, species, a short name, length, sequence
                         without the first methionine, which the cell takes off
extract/identities.csv   each pair of ten human chains: identical places, places compared, alignment score
extract/shuffles.csv     1,000 shuffles (seed 16) for each of three pairs: the second chain is scrambled, and the best
                         alignment to the first one is counted again; row 0 is the real chain
extract/times.csv        differences between the human chain and that of eight vertebrates, with the time of the last common
                         ancestor in million years and its interval; empty where the entry was not used
extract/genes.csv        the human globin genes and pseudogenes, in the order of the chromosome
extract/globin-tree.nwk  tree of seven human chains: neighbour joining [@saitou1987] on Poisson distances, at the places
                         that all seven share, rooted on myoglobin; the numbers at the branches are per cent of 1,000
                         bootstrap samples [@felsenstein1985bootstrap]

Alignment: Needleman and Wunsch [@needleman1970], score table BLOSUM62 [@henikoff1992], a gap of n places costs 11 + n,
gaps at the ends cost the same.

Run: python fetch.py FOLDER    reads the UniProt text files (P69905.txt and so on) from FOLDER, writes extract/ and SHA256SUMS
     python fetch.py --check   checks the files of extract/ against SHA256SUMS; writes nothing
"""

import csv
import hashlib
import io
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = ("sequences.csv", "identities.csv", "shuffles.csv", "times.csv", "genes.csv", "globin-tree.nwk")

HUMAN = [("P69905", "alpha"), ("P02008", "zeta"), ("P68871", "beta"), ("P02042", "delta"), ("P69891", "gamma-1"), ("P69892", "gamma-2"), ("P02100", "epsilon"),
         ("P02144", "myoglobin"), ("Q8WWM9", "cytoglobin"), ("Q9NPG2", "neuroglobin"), ("P09105", "theta"), ("Q6B0K9", "mu")]
OTHER = [("P01966", "alpha"), ("P02070", "beta"), ("P01958", "alpha"), ("P02062", "beta"), ("P60529", "alpha"), ("P60524", "beta"), ("P01942", "alpha"),
         ("P02088", "beta"), ("P01994", "alpha"), ("P02112", "beta"), ("P02012", "alpha"), ("P02016", "alpha"), ("P02139", "beta"), ("P07408", "alpha"),
         ("P07409", "beta"), ("P02208", "globin"), ("P02185", "myoglobin"), ("P02240", "leghaemoglobin"), ("P02236", "leghaemoglobin")]
# species: alpha entry, beta entry, million years, interval
TIMES = [("mouse", "P01942", "P02088", 83.5, 80.1, 86.9), ("cattle", "P01966", "P02070", 89.5, 86.0, 92.9), ("horse", "P01958", "P02062", 89.5, 86.0, 92.9),
         ("dog", "P60529", "P60524", 89.5, 86.0, 92.9), ("chicken", "P01994", "P02112", 318.8, 316.7, 321.0), ("clawed frog", "P02012", "", 352.1, 349.4, 354.7),
         ("carp", "P02016", "P02139", 435.1, 428.1, 442.1), ("spiny dogfish", "P07408", "P07409", 463.2, 447.1, 479.4)]
GENES = [("HBE1", "11", "-", 5268345, 5269945, "gene"), ("HBG2", "11", "-", 5253188, 5254781, "gene"), ("HBG1", "11", "-", 5248269, 5249857, "gene"),
         ("HBBP1", "11", "-", 5242120, 5243537, "pseudogene"), ("HBD", "11", "-", 5232838, 5234483, "gene"), ("HBB", "11", "-", 5225464, 5227071, "gene"),
         ("HBZ", "16", "+", 152644, 154503, "gene"), ("HBZP1", "16", "+", 163122, 165156, "pseudogene"), ("HBM", "16", "+", 165978, 166764, "gene"),
         ("HBAP1", "16", "+", 168679, 169334, "pseudogene"), ("HBA2", "16", "+", 172876, 173710, "gene"), ("HBA1", "16", "+", 176680, 177522, "gene"),
         ("HBQ1", "16", "+", 180459, 181179, "gene")]
PAIRS = [("P69905", "P68871"), ("P69905", "P02144"), ("P02236", "P02144")]
TREE = ["P69905", "P02008", "P68871", "P02042", "P69891", "P02100", "P02144"]

LETTERS = "ARNDCQEGHILKMFPSTWYV"
BLOSUM = """4 -1 -2 -2 0 -1 -1 0 -2 -1 -1 -1 -1 -2 -1 1 0 -3 -2 0
-1 5 0 -2 -3 1 0 -2 0 -3 -2 2 -1 -3 -2 -1 -1 -3 -2 -3
-2 0 6 1 -3 0 0 0 1 -3 -3 0 -2 -3 -2 1 0 -4 -2 -3
-2 -2 1 6 -3 0 2 -1 -1 -3 -4 -1 -3 -3 -1 0 -1 -4 -3 -3
0 -3 -3 -3 9 -3 -4 -3 -3 -1 -1 -3 -1 -2 -3 -1 -1 -2 -2 -1
-1 1 0 0 -3 5 2 -2 0 -3 -2 1 0 -3 -1 0 -1 -2 -1 -2
-1 0 0 2 -4 2 5 -2 0 -3 -3 1 -2 -3 -1 0 -1 -3 -2 -2
0 -2 0 -1 -3 -2 -2 6 -2 -4 -4 -2 -3 -3 -2 0 -2 -2 -3 -3
-2 0 1 -1 -3 0 0 -2 8 -3 -3 -1 -2 -1 -2 -1 -2 -2 2 -3
-1 -3 -3 -3 -1 -3 -3 -4 -3 4 2 -3 1 0 -3 -2 -1 -3 -1 3
-1 -2 -3 -4 -1 -2 -3 -4 -3 2 4 -2 2 0 -3 -2 -1 -2 -1 1
-1 2 0 -1 -3 1 1 -2 -1 -3 -2 5 -1 -3 -1 0 -1 -3 -2 -2
-1 -1 -2 -3 -1 0 -2 -3 -2 1 2 -1 5 0 -2 -1 -1 -1 -1 1
-2 -3 -3 -3 -2 -3 -3 -3 -1 0 0 -3 0 6 -4 -2 -2 1 3 -1
-1 -2 -2 -1 -3 -1 -1 -2 -2 -3 -3 -1 -2 -4 7 -1 -1 -4 -3 -2
1 -1 1 0 -1 0 0 0 -1 -2 -2 0 -1 -2 -1 4 1 -3 -2 -2
0 -1 0 -1 -1 -1 -1 -2 -2 -1 -1 -1 -1 -2 -1 1 5 -2 -2 0
-3 -3 -4 -4 -2 -2 -3 -2 -2 -3 -2 -3 -1 1 -4 -3 -2 11 2 -3
-2 -2 -2 -3 -2 -1 -2 -3 2 -1 -1 -2 -1 3 -3 -2 -2 2 7 -1
0 -3 -3 -3 -1 -2 -2 -3 -3 3 1 -2 1 -1 -2 -2 0 -3 -1 4"""
SCORE = {(a, b): int(v) for a, row in zip(LETTERS, BLOSUM.split("\n")) for b, v in zip(LETTERS, row.split())}


def align(a, b, first=12, more=1):
    """The best alignment of two chains from end to end: its score and the two lines with their gaps."""
    low, n, m = -10**6, len(a), len(b)
    tab = [[[low] * (m + 1) for _ in range(n + 1)] for _ in range(3)]
    back = [[[0] * (m + 1) for _ in range(n + 1)] for _ in range(3)]
    pair, down, side = tab
    pair[0][0] = 0
    for i in range(1, n + 1):
        down[i][0] = -first - more * (i - 1)
        back[1][i][0] = 1
    for j in range(1, m + 1):
        side[0][j] = -first - more * (j - 1)
        back[2][0][j] = 2
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            for k, (r, s, cost) in enumerate(((i - 1, j - 1, (0, 0, 0)), (i - 1, j, (first, more, first)), (i, j - 1, (first, first, more)))):
                c = [tab[q][r][s] - cost[q] for q in range(3)]
                best = c.index(max(c))
                back[k][i][j] = best
                tab[k][i][j] = c[best] + (SCORE[a[i - 1], b[j - 1]] if k == 0 else 0)
    k = max(range(3), key=lambda q: tab[q][n][m])
    top, i, j, x, y = tab[k][n][m], n, m, [], []
    while i or j:
        p = back[k][i][j]
        x.append("-" if k == 2 else a[i - 1])
        y.append("-" if k == 1 else b[j - 1])
        i, j, k = i - (k != 2), j - (k != 1), p
    return top, "".join(reversed(x)), "".join(reversed(y))


def same(x, y):
    """Identical places and places compared."""
    both = [(p, q) for p, q in zip(x, y) if "-" not in (p, q)]
    return sum(p == q for p, q in both), len(both)


def join(names, dist):
    """Neighbour joining. Gives the unrooted tree as nested tuples (child, length) and the set of its splits."""
    nodes = {i: ((n,), n) for i, n in enumerate(names)}
    d = {(i, j): dist[i][j] for i in nodes for j in nodes}
    new, splits = len(names), {}
    while len(nodes) > 3:
        n, tot = len(nodes), {i: sum(d[i, j] for j in nodes) for i in nodes}
        i, j = min(((i, j) for i in nodes for j in nodes if i < j), key=lambda p: (n - 2) * d[p] - tot[p[0]] - tot[p[1]])
        li = d[i, j] / 2 + (tot[i] - tot[j]) / (2 * (n - 2))
        lj = d[i, j] - li
        for k in nodes:
            d[new, k] = d[k, new] = (d[i, k] + d[j, k] - d[i, j]) / 2
        d[new, new] = 0.0
        a, b = nodes.pop(i), nodes.pop(j)
        nodes[new] = (a[0] + b[0], ((a, li), (b, lj)))
        splits[frozenset(a[0] + b[0])] = 1
        new += 1
    i, j, k = nodes
    ends = [(nodes[i], (d[i, j] + d[i, k] - d[j, k]) / 2), (nodes[j], (d[i, j] + d[j, k] - d[i, k]) / 2), (nodes[k], (d[i, k] + d[j, k] - d[i, j]) / 2)]
    return ends, set(splits)


def poisson(rows):
    """Distances -ln(1 - p) between lines of one alignment."""
    return [[0.0 if a == b else -math.log(1 - sum(p != q for p, q in zip(a, b)) / len(a)) for b in rows] for a in rows]


def tree(seqs, names):
    """The tree of the chains rooted on the last one, in Newick form with lengths and support."""
    base = seqs["P68871"]
    lines = []
    for acc in TREE:
        _, x, y = align(base, seqs[acc])
        lines.append([q for p, q in zip(x, y) if p != "-"])
    cols = [c for c in zip(*lines) if "-" not in c]
    root, rng, count = names[-1], random.Random(16), {}
    ends, _ = join(names, poisson([list(r) for r in zip(*cols)]))
    full = frozenset(names)

    def halves(s):
        return s if root not in s else full - s

    for _ in range(1000):
        pick = [cols[rng.randrange(len(cols))] for _ in cols]
        for s in join(names, poisson([list(r) for r in zip(*pick)]))[1]:
            count[halves(s)] = count.get(halves(s), 0) + 1

    def write(node, length):
        tips, kids = node
        if isinstance(kids, str):
            return f"{kids}:{length:.3f}"
        inner = ",".join(write(n, v) for n, v in kids)
        # the branch between the root and its one large group splits off one chain only, so it has no support to give
        support = "" if len(tips) == len(names) - 1 else round(count.get(frozenset(tips), 0) / 10)
        return f"({inner}){support}:{length:.3f}"

    # the root of the three-way end lies next to myoglobin, or myoglobin sits inside: walk to it
    def reroot(ends):
        for q, (node, length) in enumerate(ends):
            if root in node[0]:
                rest = [e for r, e in enumerate(ends) if r != q]
                tips = tuple(t for n, _ in rest for t in n[0])
                other = ((tips, tuple(rest)), length)
                if node[0] == (root,):
                    return other
                return reroot([other, *node[1]])

    inside, length = reroot(ends)
    return f"({write(inside, length / 2)},{root}:{length / 2:.3f});\n", len(cols)


def table(head, rows):
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(head)
    w.writerows(rows)
    return out.getvalue()


def main():
    sums = os.path.join(HERE, "SHA256SUMS")
    if "--check" in sys.argv[1:]:
        good = True
        for line in open(sums, encoding="utf-8"):
            digest, name = line.split()
            good = good and hashlib.sha256(open(os.path.join(HERE, name), "rb").read()).hexdigest() == digest
        print("The extract is as the script wrote it." if good else "The extract differs from the script.")
        return 0 if good else 1

    seqs, rows = {}, []
    for acc, short in HUMAN + OTHER:
        text = open(os.path.join(sys.argv[1], acc + ".txt"), encoding="utf-8").read()
        entry = text.split()[1]
        species = " ".join(next(line for line in text.split("\n") if line.startswith("OS   "))[5:].split()[:2]).rstrip(".")
        chain = "".join(text.split("\nSQ ")[1].split("\n", 1)[1].split("//")[0].split())
        seqs[acc] = chain[1:] if chain[0] == "M" else chain
        rows.append([entry, acc, species, short, len(seqs[acc]), seqs[acc]])
    out = {"sequences.csv": table(["entry", "accession", "species", "chain", "length", "sequence"], rows)}

    rows = []
    for i, (a, na) in enumerate(HUMAN[:10]):
        for b, nb in HUMAN[i + 1:10]:
            top, x, y = align(seqs[a], seqs[b])
            rows.append([na, nb, *same(x, y), top])
    out["identities.csv"] = table(["first", "second", "identical", "compared", "score"], rows)

    rows, rng = [], random.Random(16)
    names = dict(HUMAN + OTHER)
    for a, b in PAIRS:
        for k in range(1001):
            s = list(seqs[b])
            if k:
                rng.shuffle(s)
            top, x, y = align(seqs[a], "".join(s))
            rows.append([names[a], names[b], k, same(x, y)[0], top])
    out["shuffles.csv"] = table(["first", "second", "shuffle", "identical", "score"], rows)

    rows = []
    for name, a, b, t, lo, hi in TIMES:
        cell = []
        for human, acc in (("P69905", a), ("P68871", b)):
            if acc:
                i, n = same(*align(seqs[human], seqs[acc])[1:])
                cell += [n - i, n]
            else:
                cell += ["", ""]
        rows.append([name, t, lo, hi, *cell])
    out["times.csv"] = table(["species", "million_years", "low", "high", "alpha_differ", "alpha_compared", "beta_differ", "beta_compared"], rows)
    out["genes.csv"] = table(["gene", "chromosome", "strand", "start", "end", "kind"], GENES)
    out["globin-tree.nwk"], places = tree(seqs, [names[t] for t in TREE])
    print(places, "places in the tree;", out["globin-tree.nwk"])

    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    with open(sums, "w", encoding="utf-8") as f:
        for name in FILES:
            data = out[name].encode()
            open(os.path.join(HERE, "extract", name), "wb").write(data)
            f.write(f"{hashlib.sha256(data).hexdigest()}  extract/{name}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
