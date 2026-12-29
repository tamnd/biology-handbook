"""Write the extract of the five warblers of L1, Chapter 8, and check it.

The rows were typed from the numbers that are printed inside figures 2 to 6 of macarthur1958 (Ecology 39:599-619), opened
in December 2026 as a scan of the journal. They are percentages of the seconds of observation, on the side of each figure
that counts seconds. The zones of one height (new needles, old needles, bare base of the branches) are added together here.

Run: python fetch.py           writes the files of extract/, then SHA256SUMS
     python fetch.py --check   checks the files against the rows and SHA256SUMS, and writes nothing
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SUMS = os.path.join(HERE, "SHA256SUMS")

# species in the names of today, number of observations, seconds of observation, then the percent of the seconds in the height
# zones 1 (the top 10 feet) to 6 (near the ground)
ZONES = [("Setophaga tigrina", "Cape May", 80, 2589, 63.1, 28.9, 4.5, 0.0, 0.0, 3.5),
         ("Setophaga coronata", "yellow-rumped", 263, 4777, 11.0, 14.0, 22.7, 8.1, 16.5, 27.7),
         ("Setophaga virens", "black-throated green", 164, 2611, 17.8, 26.8, 37.4, 15.4, 2.6, 0.0),
         ("Setophaga fusca", "Blackburnian", 77, 1631, 48.5, 26.1, 24.8, 0.6, 0.0, 0.0),
         ("Setophaga castanea", "bay-breasted", 242, 4166, 6.8, 20.4, 43.6, 26.6, 2.6, 0.0)]


FILES = {
    "extract/zones.csv": (["species", "common_name", "observations", "seconds", "zone1", "zone2", "zone3", "zone4", "zone5", "zone6"], ZONES),
}


def text(head, rows):
    buf = io.StringIO()
    out = csv.writer(buf, lineterminator="\n")
    out.writerow(head)
    out.writerows(rows)
    return buf.getvalue().encode("utf-8")


def main():
    data = {name: text(*spec) for name, spec in FILES.items()}
    sums = "".join(f"{hashlib.sha256(b).hexdigest()}  {name}\n" for name, b in data.items())
    if "--check" in sys.argv[1:]:
        same = open(SUMS, encoding="utf-8").read() == sums
        for name, b in data.items():
            with open(os.path.join(HERE, name), "rb") as f:
                same = same and f.read() == b
        print("The extract is as the script writes it." if same else "The extract differs from the script.")
        return 0 if same else 1
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    for name, b in data.items():
        with open(os.path.join(HERE, name), "wb") as f:
            f.write(b)
        print(name)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(sums)
    return 0


if __name__ == "__main__":
    sys.exit(main())
