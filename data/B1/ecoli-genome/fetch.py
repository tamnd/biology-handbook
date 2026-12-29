"""Write the two extracts of the genome of Escherichia coli K-12 for B1, Chapter 9: the letters in windows, and the places of the genes.

The source is the flat file of the record U00096.3 at the European Nucleotide Archive: Escherichia coli strain K-12, substrain MG1655,
one circle of 4,641,652 base pairs. The file has 11 MB, so it stays outside the repository; only the extracts are committed.

extract/windows.csv    465 rows: start, end, then the counts of G, C, A and T on the strand of the record, in steps of 10,000 base pairs
                       (the last window holds 1,652). Then the count of protein genes whose middle lies in the window.
extract/features.csv   the kind, start, end, strand and name of each protein gene (CDS), each ribosomal and transfer RNA gene, the
                       origin of copying and the cryptic prophages, as the record gives them.

Run: python -I fetch.py            downloads the record, writes extract/ and SHA256SUMS
     python -I fetch.py FILE       the same from a copy of the flat file on the disk
     python -I fetch.py --check    checks the extracts against SHA256SUMS and against each other, and downloads nothing
The script needs only the Python standard library.
"""

import csv
import hashlib
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://www.ebi.ac.uk/ena/browser/api/embl/U00096.3"
LONG = 4641652
STEP = 10000
KINDS = ("CDS", "rRNA", "tRNA", "rep_origin", "misc_feature")


def path(name):
    return os.path.join(HERE, "extract", name)


def read(text):
    """The sequence, and the features as [key, place, qualifiers]."""
    seq, feats, inside, now = [], [], False, None
    for row in text.split("\n"):
        if row.startswith("FT"):
            key, body = row[5:21].strip(), row[21:]
            if key:
                now = [key, body, ""]
                feats.append(now)
            elif now is not None:
                if body.startswith("/"):
                    now[2] += "\n" + body
                elif now[2]:
                    now[2] += " " + body
                else:
                    now[1] += body
        elif row.startswith("SQ"):
            inside = True
        elif row.startswith("//"):
            inside = False
        elif inside:
            seq.append(re.sub("[^a-z]", "", row))
    return "".join(seq).upper(), feats


def value(quals, key):
    m = re.search(r'/%s="([^"]*)"' % key, quals)
    return m.group(1) if m else ""


def features(feats):
    rows = []
    for key, place, quals in feats:
        note = value(quals, "note")
        if key not in KINDS or (key == "misc_feature" and "cryptic prophage" not in note):
            continue
        n = [int(k) for k in re.findall(r"\d+", place)]
        kind = "prophage" if key == "misc_feature" else "origin" if key == "rep_origin" else key
        name = note.replace("cryptic prophage ", "") if kind == "prophage" else "oriC" if kind == "origin" else value(quals, "gene")
        rows.append([kind, min(n), max(n), "-" if "complement" in place else "+", name])
    return rows


def windows(seq, rows):
    mid = [(a + b) // 2 for kind, a, b, _, _ in rows if kind == "CDS"]
    out = []
    for i in range(0, LONG, STEP):
        part = seq[i:i + STEP]
        a, b = i + 1, min(i + STEP, LONG)
        out.append([a, b] + [part.count(k) for k in "GCAT"] + [sum(a <= m <= b for m in mid)])
    return out


def write(name, head, rows):
    with open(path(name), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)


def digest(name):
    with open(path(name), "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def table(name):
    with open(path(name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        for row in f:
            want, name = row.split()
            assert digest(os.path.basename(name)) == want, name
    win, fea = table("windows.csv"), table("features.csv")
    assert len(win) == 465 and int(win[-1]["end"]) == LONG
    assert sum(int(r[k]) for r in win for k in "GCAT") == LONG
    genes = [r for r in fea if r["kind"] == "CDS"]
    assert len(genes) == 4318 == sum(int(r["genes"]) for r in win)
    assert sum(r["kind"] == "rRNA" for r in fea) == 22 and sum(r["kind"] == "tRNA" for r in fea) == 86
    print(f"{len(win)} windows and {len(fea)} features are as the record gives them")


def main():
    args = sys.argv[1:]
    if args == ["--check"]:
        return check()
    if args:
        with open(args[0], encoding="utf-8") as f:
            text = f.read()
    else:
        with urllib.request.urlopen(URL) as f:
            text = f.read().decode("utf-8")
    seq, feats = read(text)
    assert len(seq) == LONG, len(seq)
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    rows = features(feats)
    write("features.csv", ["kind", "start", "end", "strand", "name"], rows)
    write("windows.csv", ["start", "end", "G", "C", "A", "T", "genes"], windows(seq, rows))
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf-8") as f:
        for name in ("features.csv", "windows.csv"):
            f.write(f"{digest(name)}  extract/{name}\n")
    check()


if __name__ == "__main__":
    main()
