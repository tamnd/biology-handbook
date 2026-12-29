"""Write the reads of F7, Chapter 11, and count their errors.

Two machines read DNA of one strain of baker's yeast, S288C (prototrophic haploid). The raw reads lie in the European
Nucleotide Archive, study PRJNA1426933 [@enaf7ch11]:
  SRR37344480  short reads, Illumina, first end of each pair, 151 letters
  SRR37344447  long reads, Oxford Nanopore PromethION
The known sequence is the genome R64-1-1 of the same strain from Ensembl, release 116 [@ensemblf7ch11].

Only the start of each packed file is read, 16,000,000 bytes of the short reads and 3,000,001 of the long ones. So the reads
are those at the start of the file and not a random sample. For the short reads that is one end of the glass.

extract/short.fastq        the first 500 short reads, and the reads 12,931 to 12,940 (count from 1) that the opening uses
extract/long.fastq         the first 12 long reads
extract/known.fasta        for each long read of long.fastq that fits the genome: the stretch of the genome, on the strand of the read
extract/placed.csv         where each read of the two files fits: chromosome, start, end, strand, letters compared, differences
extract/errors.csv         each difference in the reads of the two files: place in the read (from 1), kind, letters of the genome,
                           letters of the read, length of the run of equal letters in the genome, score of the letter
extract/totals.csv         all reads of the two starts of files: letters compared and differences of each kind
extract/rounds.csv         short reads, for each round 1 to 149: letters compared, wrong letters, letters N, letters with a score under 30
extract/runs.csv           long reads: runs of equal letters in the genome by length, and how many the read gave too short, right, too long
extract/fields.csv         short reads by field of the glass (one picture): letters compared and wrong letters in rounds 82, 83 and 84
extract/depth.csv          depth c of the first short reads that fit, share of the genome with no read, and exp(-c)

Placing: words of 21 letters that stand once in the genome. Between two such words the read and the genome are laid along each
other with the least cost: a changed letter costs 4, a gap of n letters 4 + 2n. Differences are counted only between the first and
the last word that fits. The mitochondrial DNA is left out. A lost or added letter counts as "run" when it is equal to the letter
beside it in the genome, the rule of Wenger and co-workers [@wenger2019]. Helper DNA at the end of a short read is cut off.
One or two letters of helper DNA cannot be told from a wrong letter with certainty, so rounds 150 and 151 are not in rounds.csv.
A few of the differences may be real differences between the yeast in the tube and the yeast of the genome.

Run: python -I fetch.py FOLDER    FOLDER holds the three files named in FILES below; writes extract/ and SHA256SUMS
     python -I fetch.py --check   checks the files of extract/ against SHA256SUMS; writes nothing
"""

import collections
import gzip
import hashlib
import math
import os
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
ENA = "https://ftp.sra.ebi.ac.uk/vol1/fastq/SRR373/"
FILES = {
    "SRR37344480_1.part.gz": ENA + "080/SRR37344480/SRR37344480_1.fastq.gz (bytes 0 to 15999999)",
    "SRR37344447_1.part.gz": ENA + "047/SRR37344447/SRR37344447_1.fastq.gz (bytes 0 to 3000000)",
    "genome.fa.gz": "https://ftp.ensembl.org/pub/release-116/fasta/saccharomyces_cerevisiae/dna/Saccharomyces_cerevisiae.R64-1-1.dna.toplevel.fa.gz",
}
OUT = ("short.fastq", "long.fastq", "known.fasta", "placed.csv", "errors.csv", "totals.csv", "rounds.csv", "runs.csv", "depth.csv", "fields.csv")
WORD = 21
HELPER = "CTGTCTCTTATACACATCT"
TURN = str.maketrans("ACGTN", "TGCAN")


def back(s):
    return s.translate(TURN)[::-1]


def reads(path):
    """The complete reads in the start of a packed FASTQ file: (name, letters, scores)."""
    raw, text = open(path, "rb").read(), b""
    d = zlib.decompressobj(31)
    text = d.decompress(raw)
    while d.unused_data:
        raw = d.unused_data
        d = zlib.decompressobj(31)
        text += d.decompress(raw)
    rows = text.decode().split("\n")
    return [(rows[4 * i][1:], rows[4 * i + 1], rows[4 * i + 3]) for i in range((len(rows) - 1) // 4)]


def genome(path):
    out, name = {}, None
    for line in gzip.open(path, "rt"):
        if line[0] == ">":
            name = line[1:].split()[0]
            out[name] = []
        else:
            out[name].append(line.strip())
    return {k: "".join(v) for k, v in out.items() if k != "Mito"}


def align(a, b):
    """Lay b along a with the least cost, end to end. Returns two rows with '-' for a gap."""
    n, m, far = len(a), len(b), 10**9
    if not n or not m:
        return a + "-" * m, "-" * n + b
    D = [[0] * (m + 1) for _ in range(n + 1)]
    P = [[far] * (m + 1) for _ in range(n + 1)]
    Q = [[far] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        D[i][0] = P[i][0] = 4 + 2 * i
    for j in range(1, m + 1):
        D[0][j] = Q[0][j] = 4 + 2 * j
    for i in range(1, n + 1):
        up, here, pu, ph, qh, x = D[i - 1], D[i], P[i - 1], P[i], Q[i], a[i - 1]
        for j in range(1, m + 1):
            p = min(up[j] + 6, pu[j] + 2)
            q = min(here[j - 1] + 6, qh[j - 1] + 2)
            c = up[j - 1] + (0 if x == b[j - 1] else 4)
            ph[j], qh[j], here[j] = p, q, min(p, q, c)
    i, j, s, t, state = n, m, [], [], "D"
    while i or j:
        if state == "D":
            if i and j and D[i][j] == D[i - 1][j - 1] + (0 if a[i - 1] == b[j - 1] else 4):
                i, j = i - 1, j - 1
                s.append(a[i])
                t.append(b[j])
                continue
            state = "P" if i and D[i][j] == P[i][j] else "Q"
        if state == "P":
            if j == 0:
                state = "P" if i > 1 else "D"
            elif P[i][j] == D[i - 1][j] + 6:
                state = "D"
            i -= 1
            s.append(a[i])
            t.append("-")
        else:
            if i == 0:
                state = "Q" if j > 1 else "D"
            elif Q[i][j] == D[i][j - 1] + 6:
                state = "D"
            j -= 1
            s.append("-")
            t.append(b[j])
    return "".join(reversed(s)), "".join(reversed(t))


def words(genome, wanted):
    """Place of each wanted word that stands once in the genome, both strands counted."""
    place, twice = {}, set()
    for name, seq in genome.items():
        for i in range(len(seq) - WORD + 1):
            w = seq[i:i + WORD]
            if w in wanted:
                if w in place:
                    twice.add(w)
                place[w] = (name, i)
    for w in list(place):
        if back(w) in place and back(w) != w:
            twice.add(w)
            twice.add(back(w))
    for w in twice:
        place.pop(w, None)
    return place


def anchors(seq, step):
    return [(i, seq[i:i + WORD]) for i in range(0, len(seq) - WORD + 1, step)]


def run_at(ref, i, letter):
    """Length of the run of this letter that touches place i of the stretch."""
    if i >= len(ref) or ref[i] != letter:
        i -= 1
    if i < 0 or ref[i] != letter:
        return 0
    lo = hi = i
    while lo and ref[lo - 1] == letter:
        lo -= 1
    while hi + 1 < len(ref) and ref[hi + 1] == letter:
        hi += 1
    return hi - lo + 1


def compare(ref, read, x0):
    """Differences between a stretch of the genome and the part of a read that starts at letter x0 (from 0)."""
    out, i, j, k = [], 0, x0, 0
    a, b = ref, read
    n = len(a)
    while k < n:
        if a[k] == "-":
            e = k
            while e < n and a[e] == "-":
                e += 1
            g = b[k:e]
            plain = REF_PLAIN[0]
            r = run_at(plain, i, g[0]) if len(set(g)) == 1 else 0
            out.append((j + 1, "added in a run" if r else "added", "", g, r))
            j += e - k
            k = e
        elif b[k] == "-":
            e = k
            while e < n and b[e] == "-":
                e += 1
            g = a[k:e]
            r = run_at(REF_PLAIN[0], i, g[0]) if len(set(g)) == 1 else 0
            out.append((j + 1, "lost in a run" if r > len(g) else "lost", g, "", r))
            i += e - k
            k = e
        else:
            if b[k] == "N":
                out.append((j + 1, "no letter", a[k], "N", 0))
            elif a[k] != b[k]:
                out.append((j + 1, "changed", a[k], b[k], 0))
            i, j, k = i + 1, j + 1, k + 1
    return out


REF_PLAIN = [""]


def fit_long(seq, place, gen):
    """Best chain of words for a long read: (chromosome, strand, rows of the alignment, first letter of the read)."""
    hits = collections.defaultdict(list)
    for strand, s in (("+", seq), ("-", back(seq))):
        for i, w in anchors(s, 1 if len(s) < 400 else 10):
            if w in place:
                c, p = place[w]
                hits[c, strand].append((i, p))
    if not hits:
        return None
    (c, strand), h = max(hits.items(), key=lambda v: len(v[1]))
    if len(h) < 5:
        return None
    s = seq if strand == "+" else back(seq)
    # keep the longest set of words that go forward together, with no jump of more than 60 letters
    best, prev = [1] * len(h), [-1] * len(h)
    for k in range(len(h)):
        for q in range(max(0, k - 60), k):
            if h[q][1] < h[k][1] and h[q][0] < h[k][0] and abs((h[k][1] - h[k][0]) - (h[q][1] - h[q][0])) <= 60 and best[q] + 1 > best[k]:
                best[k], prev[k] = best[q] + 1, q
    k = max(range(len(h)), key=lambda q: best[q])
    chain = []
    while k >= 0:
        chain.append(h[k])
        k = prev[k]
    chain.reverse()
    g, top, low = gen[c], [], []
    ri, gi = chain[0]
    for i, p in chain[1:]:
        x, y = g[gi:p], s[ri:i]
        if x == y:
            top.append(x)
            low.append(y)
        elif len(x) == len(y) and sum(u != v for u, v in zip(x, y)) <= 2:
            top.append(x)
            low.append(y)
        elif len(x) * len(y) > 4_000_000:
            return None
        else:
            u, v = align(x, y)
            top.append(u)
            low.append(v)
        ri, gi = i, p
    top.append(g[gi:gi + WORD])
    low.append(s[ri:ri + WORD])
    top, low = "".join(top), "".join(low)
    first = chain[0][0]
    start, end = chain[0][1], chain[-1][1] + WORD
    if strand == "-":
        top, low = back2(top), back2(low)
        first = len(s) - (chain[-1][0] + WORD)
    return c, strand, start, end, top, low, first


def back2(s):
    return s.translate(str.maketrans("ACGTN-", "TGCAN-"))[::-1]


def cut_helper(s, ref):
    """Cut the helper DNA off the end of a short read. ref is the genome under the read."""
    k = s.find(HELPER[:10])
    if k >= 0:
        return k
    for k in range(len(s) - 9, len(s)):
        tail = s[k:]
        if tail == HELPER[:len(tail)] and ref[k:] != tail:
            return k
    return len(s)


def fit_short(seq, place, gen):
    votes = collections.Counter()
    for strand, s in (("+", seq), ("-", back(seq))):
        for i in range(0, len(s) - WORD + 1, 26):
            w = s[i:i + WORD]
            if w in place:
                c, p = place[w]
                votes[c, strand, p - i] += 1
    if not votes:
        return None
    (c, strand, start), n = votes.most_common(1)[0]
    g = gen[c]
    if start < 0 or start + len(seq) > len(g):
        return None
    ref = g[start:start + len(seq)]
    if strand == "-":
        ref = back(ref)
    cut = cut_helper(seq, ref)
    if cut < 60:
        return None
    ref, s = ref[:cut], seq[:cut]
    if strand == "+":
        end = start + cut
    else:
        start, end = start + len(seq) - cut, start + len(seq)
    bad = sum(a != b and b != "N" for a, b in zip(ref, s))
    if bad > 5:
        whole = g[max(0, start - 20):end + 20]
        if strand == "-":
            whole = back(whole)
        u, v = align(whole, s)
        # the free ends of the genome stretch cost nothing
        lead = len(v) - len(v.lstrip("-"))
        tail = len(v) - len(v.rstrip("-"))
        u, v = u[lead:len(u) - tail or None], v[lead:len(v) - tail or None]
        if sum(a != b for a, b in zip(u, v)) > 15:
            return None
        return c, strand, start, end, u, v, 0
    return c, strand, start, end, ref, s, 0


def main():
    sums = os.path.join(HERE, "SHA256SUMS")
    if "--check" in sys.argv[1:]:
        good = all(hashlib.sha256(open(os.path.join(HERE, n), "rb").read()).hexdigest() == d for d, n in (line.split() for line in open(sums, encoding="utf-8")))
        print("The extract is as the script wrote it." if good else "The extract differs from the script.")
        return 0 if good else 1

    src = sys.argv[1]
    gen = genome(os.path.join(src, "genome.fa.gz"))
    short = reads(os.path.join(src, "SRR37344480_1.part.gz"))
    long_ = reads(os.path.join(src, "SRR37344447_1.part.gz"))
    wanted = set()
    for _, s, _ in short:
        for t in (s, back(s)):
            wanted.update(t[i:i + WORD] for i in range(0, len(t) - WORD + 1, 26))
    for _, s, _ in long_:
        for t in (s, back(s)):
            wanted.update(w for _, w in anchors(t, 1 if len(t) < 400 else 10))
    both = wanted | {back(w) for w in wanted}
    place = words(gen, both)
    print(len(short), "short reads,", len(long_), "long reads,", len(place), "words placed")

    keep_short = set(range(500)) | set(range(12930, 12940))
    keep_long = set(range(12))
    placed, errors, known = [], [], []
    totals = {}
    rounds = [[0, 0, 0, 0] for _ in range(151)]
    cover = {c: bytearray(len(g)) for c, g in gen.items()}
    size, depth, laid = sum(map(len, gen.values())), [], 0
    fields = collections.defaultdict(lambda: [0] * 6)
    runs = collections.defaultdict(lambda: [0, 0, 0])
    for kind, data, fit, keep in (("short", short, fit_short, keep_short), ("long", long_, fit_long, keep_long)):
        t = collections.Counter()
        for n, (name, seq, sig) in enumerate(data):
            t["reads"] += 1
            t["letters"] += len(seq)
            f = fit(seq, place, gen)
            if f is None:
                if n in keep:
                    placed.append([name.split()[0], kind, len(seq), "", "", "", "", 0, ""])
                continue
            c, strand, start, end, top, low, first = f
            REF_PLAIN[0] = top.replace("-", "")
            diff = compare(top, low, first)
            if kind == "short":
                cover[c][start:end] = b"\1" * (end - start)
                laid += end - start
                if t["reads placed"] % 20000 == 19999:
                    depth.append([t["reads placed"] + 1, round(laid / size, 3), round(1 - sum(map(sum, cover.values())) / size, 3), round(math.exp(-laid / size), 3)])
            both_there = sum(a != "-" and b != "-" for a, b in zip(top, low))
            t["reads placed"] += 1
            t["letters compared"] += both_there
            for at, what, was, now, run in diff:
                t[what] += 1
                if n in keep:
                    q = ord(sig[at - 1]) - 33 if what in ("changed", "no letter") else ""
                    errors.append([name.split()[0], at, what, was, now, run or "", q])
            if n in keep:
                placed.append([name.split()[0], kind, len(seq), c, start + 1, end, strand, both_there, len(diff)])
                if kind == "long":
                    known.append(f">{name.split()[0]} chromosome {c} {start + 1}-{end} strand {strand}\n" + REF_PLAIN[0] + "\n")
            if kind == "short" and "-" not in top + low:
                field = fields[name.split()[1].split(":")[4]]
                for k, (a, b) in enumerate(zip(top, low)):
                    if 81 <= k <= 83:
                        field[2 * (k - 81)] += 1
                        field[2 * (k - 81) + 1] += a != b
                    r = rounds[k]
                    r[0] += 1
                    r[1] += b != "N" and a != b
                    r[2] += b == "N"
                    r[3] += ord(sig[k]) - 33 < 30
            if kind == "long":
                count_runs(top, low, runs)
        totals[kind] = t
        print(kind, dict(t))

    def fastq(data, keep):
        return "".join(f"@{n}\n{s}\n+\n{q}\n" for k, (n, s, q) in enumerate(data) if k in keep)

    def table(head, rows):
        return ",".join(head) + "\n" + "".join(",".join(map(str, r)) + "\n" for r in rows)

    kinds = ["reads", "letters", "reads placed", "letters compared", "changed", "no letter", "lost in a run", "added in a run", "lost", "added"]
    out = {
        "short.fastq": fastq(short, keep_short),
        "long.fastq": fastq(long_, keep_long),
        "known.fasta": "".join(known),
        "placed.csv": table(["read", "machine", "letters", "chromosome", "start", "end", "strand", "compared", "differences"], placed),
        "errors.csv": table(["read", "place", "kind", "genome", "read_letters", "run_length", "score"], errors),
        "totals.csv": table(["what", "short", "long"], [[k, totals["short"][k], totals["long"][k]] for k in kinds]),
        "rounds.csv": table(["round", "compared", "wrong", "no_letter", "score_under_30"], [[k + 1, *r] for k, r in enumerate(rounds[:149])]),
        "runs.csv": table(["run_length", "too_short", "right", "too_long"], [[k, *runs[k]] for k in sorted(runs)]),
        "depth.csv": table(["reads", "depth", "share_with_no_read", "exp_minus_depth"], depth),
        "fields.csv": table(["field", "compared_82", "wrong_82", "compared_83", "wrong_83", "compared_84", "wrong_84"], [[k, *fields[k]] for k in sorted(fields)]),
    }
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    with open(sums, "w", encoding="utf-8") as f:
        for name in OUT:
            data = out[name].encode()
            open(os.path.join(HERE, "extract", name), "wb").write(data)
            f.write(f"{hashlib.sha256(data).hexdigest()}  extract/{name}\n")
    return 0


def count_runs(top, low, runs):
    """For each run of equal letters in the genome, with its two neighbours read right: is the run too short, right or too long?"""
    n, k = len(top), 0
    cols = [i for i in range(n) if top[i] != "-"]
    ref = "".join(top[i] for i in cols)
    while k < len(ref):
        e = k
        while e < len(ref) and ref[e] == ref[k]:
            e += 1
        if k and e < len(ref):
            a, b = cols[k - 1], cols[e]
            if low[a] == top[a] and low[b] == top[b]:
                got = low[a + 1:b].replace("-", "")
                if set(got) <= {ref[k]}:
                    size = len(got) - (e - k)
                    runs[e - k][0 if size < 0 else 1 if size == 0 else 2] += 1
        k = e


if __name__ == "__main__":
    sys.exit(main())
