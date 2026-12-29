"""Write the extract of the data lab "How much ATP for one atom of oxygen?" of M2, Chapter 7, and check it.

The rows are published ratios: moles of ATP made for each mole of oxygen atoms used up, by mitochondria outside the cell.
Each value was read in the abstract of its paper, at PubMed or Europe PMC, on 2026-12-29. The papers were not read in full.

extract/ratios.csv
  source      the key of the paper in refs/
  year        year of the paper
  animal      rat or cattle
  organ       liver or heart
  fuel        what gave the electrons, as the abstract names it
  enters      where the electrons enter the chain: NADH (complex I) or ubiquinone (succinate, complex II)
  ratio       moles of ATP for each mole of oxygen atoms
  low, high   the range that the abstract gives, or the value less and plus its uncertainty; empty when it gives none
  kind        measured: as counted; bounds: the middle of the range in which the ratio without leak must lie, from the authors

Lemasters gives a ratio from the total oxygen, which is copied here, and another one (3.04, 3.23 and 2.03) from the
extra oxygen after ADP, which is left out. Hinkle and co-workers of 1991 also give 2.5 and 1.5 after a correction for the
leak; these are left out, because the lab compares the measured values with them. The review of 2005 and values counted
from protein structures are not measurements and are left out too.

Run: python fetch.py           writes extract/ and SHA256SUMS
     python fetch.py --check   compares the files with this script; writes nothing
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SUMS = os.path.join(HERE, "SHA256SUMS")
HEAD = ["source", "year", "animal", "organ", "fuel", "enters", "ratio", "low", "high", "kind"]
ROWS = [
    ["hinkle1979", "1979", "rat", "liver", "3-hydroxybutyrate", "NADH", "2.0", "", "", "measured"],
    ["lemasters1984", "1984", "rat", "liver", "glutamate and malate", "NADH", "2.71", "", "", "measured"],
    ["lemasters1984", "1984", "rat", "liver", "3-hydroxybutyrate", "NADH", "2.61", "", "", "measured"],
    ["beavis1986", "1986", "rat", "liver", "fuels that give NADH", "NADH", "2.75", "2.66", "2.90", "bounds"],
    ["stoner1987", "1987", "cattle", "heart", "NADH", "NADH", "2.5", "", "", "measured"],
    ["hinkle1991", "1991", "rat", "liver", "3-hydroxybutyrate", "NADH", "2.27", "2.19", "2.35", "measured"],
    ["hinkle1979", "1979", "rat", "liver", "succinate", "ubiquinone", "1.3", "", "", "measured"],
    ["lemasters1984", "1984", "rat", "liver", "succinate", "ubiquinone", "1.71", "", "", "measured"],
    ["beavis1986", "1986", "rat", "liver", "succinate", "ubiquinone", "1.75", "1.63", "1.80", "bounds"],
    ["stoner1987", "1987", "cattle", "heart", "succinate", "ubiquinone", "1.5", "", "", "measured"],
    ["hinkle1991", "1991", "rat", "liver", "succinate", "ubiquinone", "1.48", "1.44", "1.52", "measured"],
]


def text(rows):
    buf = io.StringIO()
    csv.writer(buf, lineterminator="\n").writerows(rows)
    return buf.getvalue().encode("utf-8")


def main():
    files = {"extract/ratios.csv": text([HEAD] + ROWS)}
    sums = "".join(f"{hashlib.sha256(data).hexdigest()}  {name}\n" for name, data in files.items())
    if "--check" in sys.argv[1:]:
        same = True
        for name, data in files.items():
            with open(os.path.join(HERE, name), "rb") as f:
                same = same and f.read() == data
        with open(SUMS, encoding="utf-8") as f:
            same = same and f.read() == sums
        print("The extract is as the script writes it." if same else "The extract differs from the script.")
        return 0 if same else 1
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    for name, data in files.items():
        with open(os.path.join(HERE, name), "wb") as f:
            f.write(data)
        print(f"{data.count(10) - 1} rows in {name}")
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(sums)
    return 0


if __name__ == "__main__":
    sys.exit(main())
