"""Make extract/ladybird-meals.csv: aphids eaten in one day by one ladybird, at six numbers of aphids and two temperatures.

Source: the tables of mean feeding (Tables 5 and 6) of Altaf and others 2025, Biology 14(3):245 (ref altaf2025), read from
the XML of the open article at Europe PMC. The script copies the printed means and standard errors and changes no number.

Run: python3 -I fetch.py FOLDER     downloads the article into FOLDER, an empty folder outside this repository, unless it
                                    is there; then writes the extract and SHA256SUMS here
     python3 -I fetch.py --summary  downloads nothing; prints the adults with Lipaphis erysimi and the share eaten
The article is data from outside. The script reads it only as text and needs only the standard library.
"""

import csv
import hashlib
import re
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "extract" / "ladybird-meals.csv"
ADDRESS = "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11939570/fullTextXML"
STAGES = ["larva 1", "larva 2", "larva 3", "larva 4", "adult"]
OFFERED = ["4", "8", "16", "32", "64", "128"]


def words(xml):
    return " ".join(re.sub(r"<[^>]+>", "", xml).split())


def tables(text):
    """The rows of the two tables of means, with the name of the aphid."""
    for table in re.findall(r"<table-wrap.*?</table-wrap>", text, re.S):
        caption = words(re.search(r"<caption.*?</caption>", table, re.S).group(0))
        if not caption.startswith("Comparative mean"):
            continue
        aphid = "Lipaphis erysimi" if "erysimi" in caption else "Aphis nerii"
        for row in re.findall(r"<tr.*?</tr>", table, re.S):
            cells = [words(c) for c in re.findall(r"<t[dh].*?</t[dh]>", row, re.S)]
            if cells and cells[0] in OFFERED:
                assert len(cells) == 11, cells
                for k, cell in enumerate(cells[1:]):
                    mean, error = re.match(r"([\d.]+)\s*±\s*([\d.]+)", cell).groups()
                    yield aphid, STAGES[k // 2], [15, 25][k % 2], cells[0], mean, error


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    if sys.argv[1] == "--summary":
        with OUT.open(encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if r["aphid"] == "Lipaphis erysimi" and r["stage"] == "adult":
                    print(r["temperature_c"], r["offered"], r["eaten_mean"], f"{float(r['eaten_mean']) / int(r['offered']):.3f}")
        return 0
    source = Path(sys.argv[1]) / "PMC11939570.xml"
    if not source.exists():
        with urllib.request.urlopen(ADDRESS, timeout=120) as answer:
            source.write_bytes(answer.read())
    rows = sorted(tables(source.read_text(encoding="utf-8")), key=lambda r: (r[0], STAGES.index(r[1]), r[2], int(r[3])))
    with OUT.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["aphid", "stage", "temperature_c", "offered", "eaten_mean", "eaten_se"])
        w.writerows(rows)
    print(len(rows), "rows")
    digest = hashlib.sha256(OUT.read_bytes()).hexdigest()
    (HERE / "SHA256SUMS").write_text(f"{digest}  extract/{OUT.name}\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
