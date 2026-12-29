"""Write the extract for a figure and a problem of E4, Chapter 12: the share of the genera of eleven groups of sea animals
(and foraminifers) that ended with the Permian.

The values were read from a GRAPH, Figure 2 of Payne and Clapham, 2012 (refs/payne2012.yaml). The paper prints no table.
The bars of the figure are vector shapes in the file of the paper, so their heights could be measured and compared with
the axis. The error of the reading is below one percent of the genera. See README.md.

- `group`: the name in the paper. `common`: the name in this book.
- `lost_percent`: genera of the Changhsingian, the last age of the Permian, that are not known from later rocks, percent.
- `buffering`: how well the living members keep the acidity of their body fluid steady, as the paper sorts them.

Run: python fetch.py           writes extract/end-permian-genera.csv, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and writes nothing
The script needs only the Python standard library and no network. The graph was read on 2026-12-29.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "end-permian-genera.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")
HEAD = ["group", "common", "lost_percent", "buffering", "source", "doi", "note"]
DOI = "10.1146/annurev-earth-042711-105329"
NOTE = "Read from the height of a bar in Figure 2."
TABLE = [
    ("Anthozoa", "corals", "100.0", "poor"),
    ("Ammonoidea", "ammonoids", "97.8", "good"),
    ("Strophomenata", "strophomenate brachiopods", "92.5", "moderate"),
    ("Foraminifera", "foraminifers", "91.3", "poor"),
    ("Rhynchonellata", "rhynchonellate brachiopods", "90.6", "moderate"),
    ("Nautiloidea", "nautiloids", "83.3", "good"),
    ("Stenolaemata", "bryozoans", "82.1", "moderate"),
    ("Gastropoda", "snails", "78.0", "good"),
    ("Ostracoda", "ostracods", "72.4", "good"),
    ("Bivalvia", "bivalves", "70.8", "good"),
    ("Demospongea", "sponges", "70.5", "poor"),
]


def text():
    buf = io.StringIO()
    out = csv.writer(buf, lineterminator="\n")
    out.writerow(HEAD)
    out.writerows([*one, "payne2012", DOI, NOTE] for one in TABLE)
    return buf.getvalue()


def main():
    data = text().encode()
    digest = hashlib.sha256(data).hexdigest()
    if "--check" in sys.argv:
        want = open(SUMS).read().split()[0]
        if digest != want or open(OUT, "rb").read() != data:
            sys.exit("the extract differs from the table or from SHA256SUMS")
        print("the extract matches SHA256SUMS")
        return
    with open(OUT, "wb") as f:
        f.write(data)
    with open(SUMS, "w") as f:
        f.write(f"{digest}  extract/end-permian-genera.csv\n")
    print(digest)


if __name__ == "__main__":
    main()
