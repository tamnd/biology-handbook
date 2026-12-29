"""Write the extract of open chromatin at two places of the human genome (G2, Chapter 11), and check it.

The signal counts cuts by the enzyme DNase I along the DNA of two lines of human cells, K562 (from blood) and HepG2 (from liver). The
measurements are by the ENCODE project, University of Washington, and the UCSC Genome Browser shows them on the genome GRCh38
[@thurman2012]. They were read on 2026-12-29 from the open interface of the browser, tracks wgEncodeRegDnaseUwK562Signal and
wgEncodeRegDnaseUwHepg2Signal (the signal) and wgEncodeRegDnaseUwK562Peak and wgEncodeRegDnaseUwHepg2Peak (the open places):

  https://api.genome.ucsc.edu/getData/track?genome=hg38;track=...;chrom=...;start=...;end=...

The two regions: globin, chr11 5,215,000 to 5,295,000 (80,000 bases), and albumin, chr4 73,390,000 to 73,430,000 (40,000 bases).

extract/signal.csv   region, cells, start (first base of a bin of 200 bases, counted from 0), signal (mean over the bin; a base with no value counts as 0)
extract/peaks.csv    region, cells, start, end, signal of each open place in the list of the browser

Run: python fetch.py            reads the browser, writes extract/ and SHA256SUMS
     python fetch.py --check    checks the files of extract/ against SHA256SUMS and counts the rows; writes nothing
"""

import csv
import hashlib
import json
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
SUMS = HERE / "SHA256SUMS"
FILES = ("extract/signal.csv", "extract/peaks.csv")
ROWS = (1200, 60)
PLACES = {"globin": ("chr11", 5215000, 5295000), "albumin": ("chr4", 73390000, 73430000)}
CELLS = {"K562": "K562", "HepG2": "Hepg2"}
URL = "https://api.genome.ucsc.edu/getData/track?genome=hg38;track=wgEncodeRegDnaseUw{}{};chrom={};start={};end={};maxItemsOutput=100000"
BIN = 200


def get(cell, kind, place):
    with urllib.request.urlopen(URL.format(CELLS[cell], kind, *PLACES[place]), timeout=60) as r:
        d = json.load(r)
    v = d.get(PLACES[place][0]) or d.get(f"wgEncodeRegDnaseUw{CELLS[cell]}{kind}")
    return (v or {}).get(PLACES[place][0], []) if isinstance(v, dict) else v or []


def sums():
    return "".join(f"{hashlib.sha256((HERE / f).read_bytes()).hexdigest()}  {f}\n" for f in FILES)


def main():
    if "--check" in sys.argv[1:]:
        good = SUMS.read_text(encoding="utf-8") == sums() and tuple((HERE / f).read_bytes().count(b"\n") - 1 for f in FILES) == ROWS
        print(f"The extract has its checksums and {ROWS[0]} and {ROWS[1]} rows." if good else "The extract differs from the script.")
        return 0 if good else 1
    signal, peaks = [], []
    for place, (_, a, b) in PLACES.items():
        for cell in CELLS:
            bins = [0.0] * ((b - a) // BIN)
            for x in get(cell, "Signal", place):
                for p in range(max(x["start"], a), min(x["end"], b)):
                    bins[(p - a) // BIN] += x["value"] / BIN
            signal += [[place, cell, a + k * BIN, f"{v:.3f}"] for k, v in enumerate(bins)]
            peaks += [[place, cell, x["chromStart"], x["chromEnd"], x["signalValue"]] for x in get(cell, "Peak", place)]
    for f, top, rows in zip(FILES, (["region", "cells", "start", "signal"], ["region", "cells", "start", "end", "signal"]), (signal, peaks)):
        with open(HERE / f, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(top)
            w.writerows(rows)
    SUMS.write_text(sums(), encoding="utf-8")
    print(len(signal), "and", len(peaks), "rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
