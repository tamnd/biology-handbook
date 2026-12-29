"""Write the two tables of M2, Chapter 2, on the content and the use of ATP, and check them.

Source: single entries of BioNumbers [@milo2010], each with its number (BNID) and the paper behind it, read on
2026-12-28. The page of an entry is https://bionumbers.hms.harvard.edu/bionumber.aspx?id= followed by the number.

extract/content.csv   ATP, ADP and phosphate in mmol/L. The six entries of the rat liver cell and the human red cell
                      go back to a table of a textbook (Lehninger, 3rd edition, page 501; the entries say so). They
                      count all of a substance in the cell, bound or free. The entry of the rat nerve cell is from the
                      same table. The entry of E. coli on acetate goes back to Lowry and co-workers (1971).
extract/use.csv       ATP used or made in a unit of time. The row of the red cell is not from BioNumbers: Lew and
                      Tiffert (2017) print it for a litre of packed cells. It has no BNID.

A trap that we left out: the entries 100874 to 100877 say "human erythrocyte", but their values are those of the row of
E. coli in the same table of the textbook.

Run: python fetch.py           writes the two tables, then SHA256SUMS
     python fetch.py --check   checks the tables against this script and SHA256SUMS, and writes nothing
The script needs only the Python standard library and no network.
"""

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SUMS = os.path.join(HERE, "SHA256SUMS")
CONTENT = [
    ("Escherichia coli on acetate", "ATP", 2.6, 101181, "lowry1971"),
    ("rat nerve cell", "ATP", 2.59, 100868, "nelson2021"),
    ("human red cell", "ATP", 2.25, 100870, "nelson2021"),
    ("human red cell", "ADP", 0.25, 100873, "nelson2021"),
    ("human red cell", "phosphate", 1.65, 100872, "nelson2021"),
    ("rat liver cell", "ATP", 3.38, 100858, "nelson2021"),
    ("rat liver cell", "ADP", 1.32, 100859, "nelson2021"),
    ("rat liver cell", "phosphate", 4.8, 100865, "nelson2021"),
]
USE = [
    ("Escherichia coli on acetate", "855", "855", "mmol per litre of cell water in a minute", "105260", "walsh1984"),
    ("human brain", "0.080", "0.080", "mmol per litre in a second", "110641", "bernstein2003"),
    ("human red cell", "1.0", "2.0", "mmol per litre of cells in an hour", "", "lew2017"),
]


def tables():
    content = ["cell,substance,mmol_per_litre,bnid,source", *(",".join(map(str, r)) for r in CONTENT)]
    use = ["cell,lowest,highest,unit,bnid,source", *(",".join(r) for r in USE)]
    return {"content.csv": content, "use.csv": use}


def main():
    files = {f"extract/{k}": ("\n".join(v) + "\n").encode() for k, v in tables().items()}
    sums = "".join(f"{hashlib.sha256(d).hexdigest()}  {k}\n" for k, d in sorted(files.items()))
    if "--check" in sys.argv[1:]:
        same = open(SUMS, encoding="utf-8").read() == sums
        for k, d in files.items():
            same = same and open(os.path.join(HERE, k), "rb").read() == d
        print("The extract is as the script writes it." if same else "The extract differs from the script.")
        return 0 if same else 1
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    for k, d in files.items():
        with open(os.path.join(HERE, k), "wb") as f:
            f.write(d)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(sums)
    print(", ".join(files))
    return 0


if __name__ == "__main__":
    sys.exit(main())
