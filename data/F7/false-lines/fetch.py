"""Write the data of F7, Chapter 3, on false cell lines, and check them.

extract/register.csv     counts from the ICLAC Register of Misidentified Cell Lines, version 14 of 15 February 2026
                         [@iclac2026] (https://iclac.org/databases/cross-contaminations/), counted on 2026-12-29. The
                         register has the licence CC BY-NC-ND 4.0, so this folder holds counts and no row of it.
extract/profiles.csv     profiles of repeats of nine human cell lines, at twelve places and amelogenin, from Cellosaurus,
                         release 57.0 [@cellosaurus2026] (https://www.cellosaurus.org, CC BY 4.0), read on 2026-12-29. Where the cell
                         banks disagree, the row has the value of ATCC; for ECV-304 at D8S1179, where ATCC is not named,
                         it has the value that two sources share. Empty: not measured. No profile of HeLa is here.
extract/match.csv        for each pair of lines: numbers in the two profiles, numbers shared, and the match in percent
                         (twice the shared numbers over all numbers), at the places that both profiles have, without amelogenin
extract/lines.nwk        tree of eight lines: UPGMA [@sokal1958] on the distance 100 minus the match, in percent
extract/papers.csv       numbers of papers from Horbach and Halffman 2017 [@horbach2017] (CC BY 4.0)
extract/mycoplasma.csv   data series with mycoplasma among the RNA reads, from Olarerin-George and Hogenesch 2015
                         [@olarerin2015] (CC BY 4.0)

Run: python fetch.py FOLDER    reads the register (Cross-Contaminations_v14_distribution.xlsx) and the text files of Cellosaurus
                               (CVCL_0554.txt and so on, from https://api.cellosaurus.org/cell-line/CVCL_0554?format=txt)
                               from FOLDER, writes extract/ and SHA256SUMS
     python fetch.py --check   checks the files of extract/ against SHA256SUMS; writes nothing
"""

import collections
import csv
import hashlib
import io
import os
import re
import sys
import xml.etree.ElementTree as ET
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = ("register.csv", "profiles.csv", "match.csv", "lines.nwk", "papers.csv", "mycoplasma.csv")
REGISTER = "Cross-Contaminations_v14_distribution.xlsx"
# accession, short name, tissue on the label, tissue of origin
LINES = [
    ("CVCL_0554", "T24", "bladder", "bladder"),
    ("CVCL_2029", "ECV304", "blood vessel", "bladder"),
    ("CVCL_4015", "JCA-1", "prostate", "bladder"),
    ("CVCL_0023", "A-549", "lung", "lung"),
    ("CVCL_0031", "MCF-7", "breast", "breast"),
    ("CVCL_0035", "PC-3", "prostate", "prostate"),
    ("CVCL_0004", "K-562", "blood", "blood"),
    ("CVCL_0025", "Caco-2", "colon", "colon"),
    ("CVCL_0320", "HT-29", "colon", "colon"),
]
PLACES = ["CSF1PO", "D3S1358", "D5S818", "D7S820", "D8S1179", "D13S317", "D16S539", "D18S51", "D21S11", "FGA", "TH01", "TPOX", "vWA"]
TREE = ["T24", "ECV304", "A-549", "MCF-7", "PC-3", "K-562", "Caco-2", "HT-29"]
PAPERS = [
    ("all lines searched", "lines searched", 451),
    ("all lines searched", "papers found", 32755),
    ("all lines searched", "percent of the papers from 2000 or later", 57),
    ("ALVA-31", "papers found", 56),
    ("ALVA-31", "papers after the line was shown to be false", 22),
    ("ALVA-31", "of these: used the line", 20),
    ("ALVA-31", "of these: name the wrong identity", 2),
    ("JCA-1", "papers found", 64),
    ("JCA-1", "papers after the line was shown to be false", 18),
    ("JCA-1", "of these: used the line under its old name", 14),
    ("JCA-1", "of these: name the wrong identity", 3),
]
MYCOPLASMA = [("cells grown in a dish", 484, 52), ("samples not grown in a dish", 344, 0)]


def sheet(path, number):
    """The rows of one sheet of the workbook, each a dict from column letter to text."""
    space = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    book = zipfile.ZipFile(path)
    tag = "{%s}t" % space["m"]
    words = ["".join(t.text or "" for t in s.iter(tag)) for s in ET.fromstring(book.read("xl/sharedStrings.xml")).findall("m:si", space)]
    out = []
    for row in ET.fromstring(book.read(f"xl/worksheets/sheet{number}.xml")).iter("{%s}row" % space["m"]):
        cells = {}
        for cell in row.findall("m:c", space):
            value = cell.find("m:v", space)
            if value is not None:
                text = words[int(value.text)] if cell.get("t") == "s" else value.text
                cells[re.match("[A-Z]+", cell.get("r"))[0]] = text.strip()
        if cells.get("B", "").startswith("ICLAC-"):
            out.append(cells)
    return out


def register(folder):
    """Counts of the two tables of the register."""
    one, two = sheet(os.path.join(folder, REGISTER), 1), sheet(os.path.join(folder, REGISTER), 2)
    rows = [("1", "false lines, no true stock known", len(one)), ("2", "false lines, a true stock is known", len(two))]
    human = [r for r in one if r["C"].startswith("Human") and r["G"].startswith("Human")]
    rows += [("1", "label says human, cells are human", len(human))]
    rows += [("1", "label says human, cells are not human", sum(r["C"].startswith("Human") for r in one) - len(human))]
    real = collections.Counter(r["F"] for r in one)
    rows += [("1", f"cells are {name}", real[name]) for name in ("HeLa", "T-24", "M14", "HT-29", "U-937", "K-562")]
    rows += [("1", "true line unknown", real["Unknown"])]
    return rows


def profile(path):
    """Place -> numbers of repeats, from the text of one entry of Cellosaurus."""
    seen = collections.defaultdict(list)
    for line in open(path, encoding="utf-8"):
        found = re.match(r"ST   ([^:]+): (\S+)(?: \((.*)\))?", line)
        if found and found[1] != "Source(s)":
            seen[found[1]].append((found[2], found[3] or ""))
    out = {}
    for place, values in seen.items():
        atcc = [v for v, source in values if "ATCC=" in source]
        most = max(values, key=lambda v: v[1].count(";"))[0]
        out[place] = atcc[0] if atcc else most
    return out


def match(a, b):
    """Numbers in a, numbers in b, numbers shared, places used."""
    na = nb = shared = places = 0
    for place in PLACES:
        x, y = set(filter(None, a[place].split(","))), set(filter(None, b[place].split(",")))
        if x and y:
            na, nb, shared, places = na + len(x), nb + len(y), shared + len(x & y), places + 1
    return na, nb, shared, places


def upgma(names, distance):
    """Newick text of the UPGMA tree; the length of a branch is in percent of the match."""
    groups = [(n, [n], 0.0) for n in names]
    while len(groups) > 1:
        best = None
        for i in range(len(groups)):
            for j in range(i + 1, len(groups)):
                pairs = [distance[a, b] for a in groups[i][1] for b in groups[j][1]]
                d = sum(pairs) / len(pairs)
                if best is None or d < best[0] - 1e-9:
                    best = (d, i, j)
        d, i, j = best
        a, b = groups[i], groups[j]
        joined = (f"({a[0]}:{d / 2 - a[2]:.1f},{b[0]}:{d / 2 - b[2]:.1f})", a[1] + b[1], d / 2)
        groups = [g for k, g in enumerate(groups) if k not in (i, j)] + [joined]
    return groups[0][0] + ";\n"


def table(head, rows):
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows([head, *rows])
    return out.getvalue()


def build(folder):
    data = {name: profile(os.path.join(folder, code + ".txt")) for code, name, _, _ in LINES}
    for one in data.values():
        for place in PLACES:
            one.setdefault(place, "")
    texts = {"register.csv": table(["table", "what", "lines"], register(folder))}
    head = ["line", "accession", "label", "origin", "amelogenin", *PLACES]
    texts["profiles.csv"] = table(head, [[n, c, lab, org, data[n]["Amelogenin"], *(data[n][p] for p in PLACES)] for c, n, lab, org in LINES])
    names, rows, distance = [n for _, n, _, _ in LINES], [], {}
    for i, a in enumerate(names):
        for b in names[i + 1 :]:
            na, nb, shared, places = match(data[a], data[b])
            per_cent = 200 * shared / (na + nb)
            distance[a, b] = distance[b, a] = 100 - per_cent
            rows.append([a, b, places, na, nb, shared, f"{per_cent:.1f}"])
    texts["match.csv"] = table(["a", "b", "places", "numbers_a", "numbers_b", "shared", "match_per_cent"], rows)
    texts["lines.nwk"] = upgma(TREE, distance)
    texts["papers.csv"] = table(["line", "what", "number"], PAPERS)
    texts["mycoplasma.csv"] = table(["samples", "series", "with_mycoplasma"], MYCOPLASMA)
    return texts


def main(argument):
    sums = os.path.join(HERE, "SHA256SUMS")
    if argument == "--check":
        bad = 0
        for line in open(sums, encoding="utf-8"):
            want, name = line.split()
            with open(os.path.join(HERE, name), "rb") as f:
                bad += hashlib.sha256(f.read()).hexdigest() != want
        print("all files agree with SHA256SUMS" if not bad else f"{bad} files differ")
        return bad
    texts = build(argument)
    with open(sums, "w", encoding="utf-8") as total:
        for name in FILES:
            with open(os.path.join(HERE, "extract", name), "w", encoding="utf-8") as f:
                f.write(texts[name])
            total.write(f"{hashlib.sha256(texts[name].encode()).hexdigest()}  extract/{name}\n")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
