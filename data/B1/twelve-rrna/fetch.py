"""Download one gene of twelve species, and two more genes of one of them, and draw a tree from the letters.

The gene is that of the ribosomal RNA of the small part of the ribosome: 16S in bacteria and archaea, 18S in the
nucleus of eukaryotes. The two more are the genes of the chloroplast and of the mitochondrion of Arabidopsis thaliana.
The records are public and come from the European Nucleotide Archive. The script asks for fourteen short records or
parts of records, waits between two requests, and keeps nothing else.

What the script works out from the letters (all with the Python standard library):

1. extract/shared-pieces.csv: the count of Woese and Fox (1977). Each RNA is cut after each G, as the enzyme
   ribonuclease T1 cuts it. Only pieces of six letters or more count. S_AB = 2 N_AB / (N_A + N_B), where N counts the
   letters in these pieces. No sequence is lined up with another one.
   extract/chance.csv: the same count after the letters of both strands have been shuffled, 100 times for each pair.
2. extract/aligned.fasta: the fourteen sequences lined up step by step, the nearest ones first (by the count of shared
   six letter words), with +1 for equal letters, -0.5 for different letters, -3 to open a gap and -0.3 to extend it.
   The ends of a sequence are free.
   extract/sites.csv: of the sites with a letter in all twelve, how many are the same in all, and how many have
   one letter in each domain.
3. extract/distances.csv: the share of the sites that differ between two species, over the sites where all twelve
   species have a letter.
4. extract/tree.nwk: the tree of the twelve species by neighbour joining (Saitou and Nei 1987) from the distances
   d = -3/4 ln(1 - 4p/3) of Jukes and Cantor, with the support of each branch from 1,000 bootstrap samples.
   extract/tree-with-organelles.nwk: the same for the fourteen sequences.

The files are data from outside. The script reads them only as text.

Run: python3 -I fetch.py          downloads the sequences, then works out the rest (about two minutes)
     python3 -I fetch.py --again  downloads nothing, works out the rest from extract/sequences.fasta
Date of the first download: 2026-12-29.
"""

import csv
import hashlib
import math
import os
import random
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
EXTRACT = os.path.join(HERE, "extract")
API = "https://www.ebi.ac.uk/ena/browser/api/fasta/"
SPECIES = {
    "Escherichia_coli": "J01859.1",
    "Bacillus_subtilis": "AB042061.1",
    "Streptomyces_coelicolor": "AB184800.1",
    "Synechocystis_PCC_6803": "CP191168.1?range=3325053-3326541",
    "Methanothermobacter_thermautotrophicus": "AE000666.1?range=1602210-1603688",
    "Haloferax_volcanii": "AB663383.1",
    "Saccharolobus_solfataricus": "X90478.1",
    "Promethearchaeum_syntrophicum": "LC490619.2",
    "Homo_sapiens": "X03205.1",
    "Saccharomyces_cerevisiae": "J01353.1",
    "Arabidopsis_thaliana": "X16077.1",
    "Paramecium_caudatum": "HE662763.1",
}
ORGANELLES = {
    "Arabidopsis_chloroplast": "AP000423.1?range=101012-102502",
    "Arabidopsis_mitochondrion": "BK010421.1?range=126289-128223",  # the gene lies on the other strand
}
OTHER_STRAND = {"Arabidopsis_mitochondrion"}
LETTERS = "ACGT"


def download(accession):
    request = urllib.request.Request(API + accession, headers={"User-Agent": "bhb-data-fetch"})
    with urllib.request.urlopen(request, timeout=60) as answer:
        text = answer.read().decode("ascii")
    time.sleep(1)
    return "".join(text.split("\n")[1:]).upper().replace("U", "T")


def read_fasta(name):
    found, key = {}, None
    with open(os.path.join(EXTRACT, name), encoding="ascii") as f:
        for line in f:
            if line.startswith(">"):
                key = line[1:].split()[0]
                found[key] = []
            else:
                found[key].append(line.strip())
    return {k: "".join(v) for k, v in found.items()}


def write_fasta(name, sequences, notes=None):
    with open(os.path.join(EXTRACT, name), "w", encoding="ascii") as f:
        for key, letters in sequences.items():
            f.write(f">{key}{' ' + notes[key] if notes else ''}\n")
            for i in range(0, len(letters), 60):
                f.write(letters[i:i + 60] + "\n")


def pieces(letters):
    """The pieces of six letters or more after a cut behind each G."""
    cut = letters.replace("G", "G ").split()
    return sorted(p for p in cut if len(p) >= 6 and all(x in LETTERS for x in p))


def shared(a, b):
    left, both = list(b), 0
    for p in a:
        if p in left:
            left.remove(p)
            both += len(p)
    return both, 2 * both / (sum(map(len, a)) + sum(map(len, b)))


def words(letters):
    return {letters[i:i + 6] for i in range(len(letters) - 5)}


def profile(group):
    n = len(group)
    return [[sum(s[i] == x for s in group) / n for x in LETTERS] for i in range(len(group[0]))]


def merge(one, two):
    """Line up two groups of lined-up sequences (affine gaps, free ends)."""
    p, q = profile(one), profile(two)
    n, m, open_gap, extend = len(p), len(q), -3.0, -0.3
    low = -1e9
    sums = [sum(x) for x in q]
    match = [0.0] * (m + 1)
    up = [low] * (m + 1)
    steps, up_steps, left_steps = [bytearray(m + 1)], [bytearray(m + 1)], [bytearray(m + 1)]
    ends = [(0.0, 0, m)]
    for i in range(1, n + 1):
        a, c, g, t = p[i - 1]
        whole = a + c + g + t
        new, new_up = [0.0] * (m + 1), [low] * (m + 1)
        step, up_step, left_step = bytearray(m + 1), bytearray(m + 1), bytearray(m + 1)
        left = low
        for j in range(1, m + 1):
            w = q[j - 1]
            equal = a * w[0] + c * w[1] + g * w[2] + t * w[3]
            diagonal = match[j - 1] + 1.5 * equal - 0.5 * whole * sums[j - 1]
            first, more = match[j] + open_gap, up[j] + extend
            if more > first:
                new_up[j] = more
                up_step[j] = 1
            else:
                new_up[j] = first
            first, more = new[j - 1] + open_gap, left + extend
            if more > first:
                left = more
                left_step[j] = 1
            else:
                left = first
            best = diagonal
            if new_up[j] > best:
                best = new_up[j]
                step[j] = 1
            if left > best:
                best = left
                step[j] = 2
            new[j] = best
        match, up = new, new_up
        steps.append(step)
        up_steps.append(up_step)
        left_steps.append(left_step)
        ends.append((new[m], i, m))
    ends += [(match[j], n, j) for j in range(m + 1)]
    _, i, j = max(ends)
    path = [(k, None) for k in range(n - 1, i - 1, -1)] + [(None, k) for k in range(m - 1, j - 1, -1)]
    state = 0
    while i > 0 and j > 0:
        if state == 0:
            state = steps[i][j]
            if state == 0:
                i, j = i - 1, j - 1
                path.append((i, j))
        elif state == 1:
            state = up_steps[i][j]
            i -= 1
            path.append((i, None))
        else:
            state = 2 if left_steps[i][j] else 0
            j -= 1
            path.append((None, j))
    path += [(k, None) for k in range(i - 1, -1, -1)] + [(None, k) for k in range(j - 1, -1, -1)]
    path.reverse()
    done = ["".join("-" if i is None else s[i] for i, _ in path) for s in one]
    return done + ["".join("-" if j is None else s[j] for _, j in path) for s in two]


def line_up(sequences):
    names = list(sequences)
    bags = {n: words(sequences[n]) for n in names}
    far = {(a, b): 1 - len(bags[a] & bags[b]) / min(len(bags[a]), len(bags[b])) for a in names for b in names}
    groups = [[n] for n in names]
    lined = {(n,): [sequences[n]] for n in names}
    while len(groups) > 1:
        _, x, y = min((sum(far[a, b] for a in x for b in y) / len(x) / len(y), x, y)
                      for i, x in enumerate(groups) for y in groups[i + 1:])
        both = x + y
        lined[tuple(both)] = merge(lined.pop(tuple(x)), lined.pop(tuple(y)))
        groups = [g for g in groups if g not in (x, y)] + [both]
    done = dict(zip(groups[0], lined[tuple(groups[0])]))
    return {n: done[n] for n in names}


def full_columns(aligned, names):
    return [c for c in zip(*(aligned[n] for n in names)) if all(x in LETTERS for x in c)]


def differences(columns, weights):
    n = len(columns[0])
    total = sum(weights)
    table = [[0.0] * n for _ in range(n)]
    for column, w in zip(columns, weights):
        if not w:
            continue
        for i in range(n):
            for j in range(i):
                if column[i] != column[j]:
                    table[i][j] += w
    for i in range(n):
        for j in range(i):
            table[i][j] = table[j][i] = table[i][j] / total
    return table


def jukes_cantor(p):
    return -0.75 * math.log(1 - 4 * p / 3)


def join(names, table):
    """Neighbour joining. Returns the tree as nested (children, length) and the splits it holds."""
    nodes = {i: (n, None) for i, n in enumerate(names)}
    tips = {i: frozenset([n]) for i, n in enumerate(names)}
    d = {(i, j): jukes_cantor(table[i][j]) for i in nodes for j in nodes if i != j}
    fresh, splits, lengths = len(names), [], {}
    live = list(nodes)
    while len(live) > 3:
        r = {i: sum(d[i, k] for k in live if k != i) for i in live}
        n = len(live)
        _, i, j = min(((n - 2) * d[i, j] - r[i] - r[j], i, j) for x, i in enumerate(live) for j in live[x + 1:])
        li = d[i, j] / 2 + (r[i] - r[j]) / (2 * (n - 2))
        u, fresh = fresh, fresh + 1
        lengths[i], lengths[j] = li, d[i, j] - li
        nodes[u] = (None, (i, j))
        tips[u] = tips[i] | tips[j]
        splits.append(tips[u])
        for k in live:
            if k not in (i, j):
                d[u, k] = d[k, u] = (d[i, k] + d[j, k] - d[i, j]) / 2
        live = [k for k in live if k not in (i, j)] + [u]
    a, b, c = live
    lengths[a] = (d[a, b] + d[a, c] - d[b, c]) / 2
    lengths[b] = (d[a, b] + d[b, c] - d[a, c]) / 2
    lengths[c] = (d[a, c] + d[b, c] - d[a, b]) / 2
    return nodes, tips, lengths, live, splits


def tree(aligned, names, samples=1000):
    columns = full_columns(aligned, names)
    table = differences(columns, [1] * len(columns))
    nodes, tips, lengths, top, splits = join(names, table)
    everything = frozenset(names)
    votes = {s: 0 for s in splits}
    dice = random.Random(10)
    for _ in range(samples):
        weights = [0] * len(columns)
        for k in dice.choices(range(len(columns)), k=len(columns)):
            weights[k] += 1
        other = set(join(names, differences(columns, weights))[4])
        for s in votes:
            if s in other or everything - s in other:
                votes[s] += 1

    def write(k):
        name, children = nodes[k]
        if children is None:
            return f"{name}:{lengths[k]:.4f}"
        inside = ",".join(write(c) for c in children)
        return f"({inside}){round(100 * votes[tips[k]] / samples)}:{lengths[k]:.4f}"

    return "(" + ",".join(write(k) for k in top) + ");", table, len(columns)


def by_chance(sequences, samples=100):
    """The share of pieces that two strands have in common after the letters of both have been shuffled."""
    dice = random.Random(10)
    names = list(sequences)
    for k, a in enumerate(names):
        for b in names[k + 1:]:
            found = []
            for _ in range(samples):
                one, two = list(sequences[a]), list(sequences[b])
                dice.shuffle(one)
                dice.shuffle(two)
                found.append(shared(pieces("".join(one)), pieces("".join(two)))[1])
            found.sort()
            yield a, b, sum(found) / samples, found[samples * 95 // 100 - 1]


def sites_by_domain(columns):
    """Of the sites with a letter in all twelve: how many are the same in all, and how many have one letter in each
    domain. The species stand in the order of SPECIES: four bacteria, four archaea, four eukaryotes."""
    count = {"all": len(columns), "same in all twelve": 0, "archaea and eukaryotes against bacteria": 0,
             "bacteria and archaea against eukaryotes": 0, "bacteria and eukaryotes against archaea": 0,
             "a letter of its own in each domain": 0}
    for column in columns:
        groups = [set(column[i:i + 4]) for i in (0, 4, 8)]
        if any(len(g) > 1 for g in groups):
            continue
        b, a, e = (next(iter(g)) for g in groups)
        if b == a == e:
            count["same in all twelve"] += 1
        elif a == e:
            count["archaea and eukaryotes against bacteria"] += 1
        elif b == a:
            count["bacteria and archaea against eukaryotes"] += 1
        elif b == e:
            count["bacteria and eukaryotes against archaea"] += 1
        else:
            count["a letter of its own in each domain"] += 1
    return list(count.items())


def work_out():
    sequences = read_fasta("sequences.fasta")
    names, all_names = list(SPECIES), list(SPECIES) + list(ORGANELLES)
    cut = {n: pieces(sequences[n]) for n in all_names}
    with open(os.path.join(EXTRACT, "shared-pieces.csv"), "w", encoding="ascii", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["sequence", "letters", "pieces", "letters_in_pieces"] + all_names)
        for a in all_names:
            row = [f"{shared(cut[a], cut[b])[1]:.3f}" for b in all_names]
            out.writerow([a, len(sequences[a]), len(cut[a]), sum(map(len, cut[a]))] + row)
    with open(os.path.join(EXTRACT, "chance.csv"), "w", encoding="ascii", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["first", "second", "mean_after_shuffling", "highest_of_95_percent"])
        for a, b, mean, high in by_chance({n: sequences[n] for n in names}):
            out.writerow([a, b, f"{mean:.3f}", f"{high:.3f}"])
    aligned = line_up(sequences)
    write_fasta("aligned.fasta", aligned)
    with open(os.path.join(EXTRACT, "sites.csv"), "w", encoding="ascii", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["sites", "number"])
        out.writerows(sites_by_domain(full_columns(aligned, names)))
    newick, table, sites = tree(aligned, names)
    print("sites with a letter in all twelve:", sites)
    with open(os.path.join(EXTRACT, "distances.csv"), "w", encoding="ascii", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["species"] + names)
        for a, row in zip(names, table):
            out.writerow([a] + [f"{x:.4f}" for x in row])
    with open(os.path.join(EXTRACT, "tree.nwk"), "w", encoding="ascii") as f:
        f.write(newick + "\n")
    print(newick)
    newick, _, sites = tree(aligned, all_names)
    print("sites with a letter in all fourteen:", sites)
    with open(os.path.join(EXTRACT, "tree-with-organelles.nwk"), "w", encoding="ascii") as f:
        f.write(newick + "\n")
    print(newick)
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="ascii") as f:
        for name in sorted(os.listdir(EXTRACT)):
            with open(os.path.join(EXTRACT, name), "rb") as g:
                f.write(f"{hashlib.sha256(g.read()).hexdigest()}  extract/{name}\n")


def main():
    if len(sys.argv) == 1:
        sources = {**SPECIES, **ORGANELLES}
        sequences = {n: download(a) for n, a in sources.items()}
        turned = str.maketrans("ACGT", "TGCA")
        for n in OTHER_STRAND:
            sequences[n] = sequences[n].translate(turned)[::-1]
        write_fasta("sequences.fasta", sequences, sources)
    elif sys.argv[1:] != ["--again"]:
        print(__doc__)
        return 2
    work_out()
    return 0


if __name__ == "__main__":
    sys.exit(main())
