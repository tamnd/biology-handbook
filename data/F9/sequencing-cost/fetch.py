"""Make the extract of the data lab "The price of a genome" of F9, Chapter 13.

Source: the table "Sequencing Costs 2022" of the National Human Genome Research Institute (NHGRI) of the United States
(ref nhgri2022cost): what it cost the large centres that the institute paid to read a million base pairs, and to read one
human genome, on 78 dates from September 2001 to May 2022.

extract/sequencing-cost.csv: date, the cost of a million base pairs in dollars (4 decimals), the cost of a genome in dollars
(no decimals). The numbers are rounded and nothing else is changed.

Run: uv run --no-project --with xlrd python -I fetch.py FOLDER
     downloads the table into FOLDER, an empty folder outside this repository, unless it is there; then writes the extract
     and SHA256SUMS here. The file is data from outside: never run a file from it.
"""

import csv
import hashlib
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAME = "Sequencing_Cost_Data_Table_May2022.xls"
URL = "https://www.genome.gov/sites/default/files/media/files/2023-05/" + NAME


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    import xlrd

    path = Path(sys.argv[1]) / NAME
    if not path.exists():
        ask = urllib.request.Request(URL, headers={"User-Agent": "research-script/1.0"})
        with urllib.request.urlopen(ask, timeout=120) as answer:
            path.write_bytes(answer.read())
    book = xlrd.open_workbook(str(path))
    sheet = book.sheet_by_index(0)
    assert sheet.row_values(0) == ["Date", "Cost per Mb", "Cost per Genome"]
    rows = []
    for r in range(1, sheet.nrows):
        day, million, genome = sheet.row_values(r)
        rows.append([xlrd.xldate_as_datetime(day, book.datemode).date().isoformat(), f"{million:.4f}", f"{genome:.0f}"])
    assert len(rows) == 78
    out = HERE / "extract"
    out.mkdir(exist_ok=True)
    with (out / "sequencing-cost.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["date", "dollars_per_million_base_pairs", "dollars_per_genome"])
        w.writerows(rows)
    with (HERE / "SHA256SUMS").open("w", encoding="utf-8") as f:
        for p, name in ((path, NAME), (out / "sequencing-cost.csv", "extract/sequencing-cost.csv")):
            f.write(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {name}\n")
    print(len(rows), "dates")
    return 0


if __name__ == "__main__":
    sys.exit(main())
