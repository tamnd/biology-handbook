"""Write the extract for the figure "More doses, more RNA bound" of G2, Chapter 4, and check it.

The rows are the points of Figure 1 of Ritossa and Spiegelman (1965) [@ritossa1965], read by eye with a ruler on an
enlarged picture of the page on 2026-12-29. DNA of fruit flies with one to four doses of the nucleolus organiser was held
on a filter and got more and more radioactive ribosomal RNA. A point may be off by 0.003 percent of the DNA.

extract/points.csv
  dose            copies of the nucleolus organiser in each cell of the fly, 1 to 4
  sex             male or female, the flies that gave the DNA
  rna_added_ug    ribosomal RNA in the tube, in micrograms
  bound_percent   RNA held by the DNA, in percent of the mass of the DNA

Run: python fetch.py           writes the extract and SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS, and writes nothing
The script needs only the Python standard library and no network.
"""

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SUMS = os.path.join(HERE, "SHA256SUMS")
PATH = os.path.join(HERE, "extract", "points.csv")
POINTS = """1,male,0.7,0.107
1,male,1.4,0.139
1,male,2.1,0.151
1,male,2.1,0.156
1,male,2.8,0.148
1,male,3.5,0.157
2,male,0.7,0.148
2,female,0.7,0.141
2,male,1.4,0.227
2,female,1.4,0.219
2,female,2.1,0.258
2,male,2.1,0.253
2,male,2.1,0.246
2,female,2.1,0.241
2,female,2.8,0.266
2,male,2.8,0.253
2,female,3.5,0.289
2,male,3.5,0.279
3,male,1.4,0.349
3,male,2.1,0.386
3,male,2.8,0.422
3,male,2.8,0.396
3,male,3.5,0.415
3,male,4.2,0.403
4,female,0.7,0.341
4,female,1.4,0.407
4,female,2.1,0.499
4,female,2.1,0.489
4,female,2.8,0.513
4,female,3.5,0.534
"""


def main():
    if sys.argv[1:] == ["--check"]:
        with open(PATH, "rb") as f, open(SUMS, encoding="utf-8") as g:
            same = g.read() == f"{hashlib.sha256(f.read()).hexdigest()}  extract/points.csv\n"
        print("The extract agrees with SHA256SUMS." if same else "The extract differs from SHA256SUMS.")
        return 0 if same else 1
    data = ("dose,sex,rna_added_ug,bound_percent\n" + POINTS).encode("utf-8")
    os.makedirs(os.path.dirname(PATH), exist_ok=True)
    with open(PATH, "wb") as f:
        f.write(data)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(f"{hashlib.sha256(data).hexdigest()}  extract/points.csv\n")
    print(f"{data.count(10) - 1} rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
