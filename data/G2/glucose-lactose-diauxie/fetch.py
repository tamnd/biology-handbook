"""Write the extract of the data lab "Glucose or lactose" of G2, Chapter 10, and check it.

The numbers are the summed peak intensities of 947 proteins of Escherichia coli K-12 MG1655 in a flask that holds two sugars,
0.5 g of glucose and 1.5 g of lactose in each litre [@mostovenko2011]. The table is Additional file 2 of the article, under CC BY 2.0.
It was downloaded on 2026-12-29 from the BioStudies copy of the article at the EMBL-EBI:

  https://www.ebi.ac.uk/biostudies/files/S-EPMC3121593/1471-2180-11-126-S2.XLS

The workbook stays out of git. Nothing was left out or scaled; the intensities are written as whole numbers.

Columns of extract/intensities.csv, one row for each protein in the order of the workbook:
  uniprot, entry        accession and entry name at UniProt, as the authors give them
  r1_m90, r1_p10, ...   summed peak intensity in run 1, 2 or 3; m90 is 90 minutes before the pause, p10 is 10 minutes after its start,
                        and p0 is the start of the pause. 0 means that no peak was found, not that the protein was absent.

Run: python fetch.py FILE.XLS   reads the workbook, writes the extract and SHA256SUMS (needs the package xlrd)
     python fetch.py --check    checks the extract against SHA256SUMS and counts the rows; writes nothing
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "intensities.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")
RUNS = [range(2, 11), range(12, 22), range(23, 33)]


def name(run, minute):
    minute = int(minute)
    return f"r{run}_{'m' if minute < 0 else 'p'}{abs(minute)}"


def table(path):
    import xlrd

    sheet = xlrd.open_workbook(path).sheet_by_index(0)
    times = sheet.row_values(0)
    rows = [["uniprot", "entry"] + [name(k, times[c]) for k, run in enumerate(RUNS, 1) for c in run]]
    for r in range(1, sheet.nrows):
        v = sheet.row_values(r)
        rows.append([v[0].strip(), v[1].strip()] + [int(round(v[c])) for run in RUNS for c in run])
    return rows


def line(data):
    return f"{hashlib.sha256(data).hexdigest()}  extract/intensities.csv\n"


def main():
    if sys.argv[1:] == ["--check"]:
        with open(OUT, "rb") as f:
            data = f.read()
        with open(SUMS, encoding="utf-8") as f:
            same = f.read() == line(data)
        same = same and data.count(b"\n") == 948
        print("The extract has its checksum and 947 rows." if same else "The extract differs.")
        return 0 if same else 1
    buf = io.StringIO()
    csv.writer(buf, lineterminator="\n").writerows(table(sys.argv[1]))
    data = buf.getvalue().encode("utf-8")
    with open(OUT, "wb") as f:
        f.write(data)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(line(data))
    print(data.count(b"\n") - 1, "rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
