"""Make extract/months.csv and extract/years.csv: births and deaths of mothers in the two maternity wards of Vienna.

Source: Semmelweis 1861, Die Aetiologie, der Begriff und die Prophylaxis des Kindbettfiebers (ref semmelweis1861). The scan
and its text by machine are open at the Internet Archive, item b33953740, from the Wellcome Library.

Months, first ward only: Table III, page 13, for January 1841 to May 1847; page 55 for June to December 1847; page 57 for 1848
(Table XVI) and for January to March 1849. The book gives no number for December 1841. It has no table by month for the second
ward. Years, both wards: Tables XXII and XXIII, pages 139 and 140, with Table I, page 3, and the tables on pages 245 to 249.

The numbers below were typed by hand from the scan, because the text by machine has errors in the tables. The script looks up
each pair in the text by machine and prints the few that it does not find there: these were read from the scan by eye.

Run: python3 -I fetch.py FOLDER
     downloads the text by machine into FOLDER, an empty folder outside this repository, unless it is there; then writes the two
     extracts and SHA256SUMS here. The text is data from outside: never run anything from it.
"""

import csv
import hashlib
import re
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
URL = "https://archive.org/download/b33953740/b33953740_djvu.txt"
# Each word is births/deaths, January to December; "-" is a month without a number in the book.
MONTHS = {
    1841: "254/37 239/18 277/12 255/4 255/2 200/10 190/16 222/3 213/4 236/26 235/53 -",
    1842: "307/64 311/38 264/27 242/26 310/10 273/18 231/48 216/55 223/41 242/71 209/48 239/75",
    1843: "272/52 263/42 266/33 285/34 246/15 196/8 191/1 193/3 221/5 250/44 252/18 236/19",
    1844: "244/37 257/29 276/47 208/36 240/14 224/6 206/9 269/17 245/3 248/8 245/27 256/27",
    1845: "303/23 274/13 292/13 260/11 296/13 280/20 245/15 251/9 237/25 283/42 265/29 267/28",
    1846: "336/45 293/53 311/48 253/48 305/41 266/27 252/33 216/39 271/39 254/38 297/32 298/16",
    1847: "311/10 312/6 305/11 312/57 294/36 268/6 250/3 264/5 262/12 278/11 246/11 273/8",
    1848: "283/10 291/2 276/0 305/2 313/3 264/3 269/1 261/0 312/3 299/7 310/9 373/5",
    1849: "403/9 389/12 406/20",
}
YEARS = {
    1833: (3737, 197, 353, 8),
    1834: (2657, 205, 1744, 150),
    1835: (2573, 143, 1682, 84),
    1836: (2677, 200, 1670, 131),
    1837: (2765, 251, 1784, 124),
    1838: (2987, 91, 1779, 88),
    1839: (2781, 151, 2010, 91),
    1840: (2889, 267, 2073, 55),
    1841: (3036, 237, 2442, 86),
    1842: (3287, 518, 2659, 202),
    1843: (3060, 274, 2739, 164),
    1844: (3157, 260, 2956, 68),
    1845: (3492, 241, 3241, 66),
    1846: (4010, 459, 3754, 105),
    1847: (3490, 176, 3306, 32),
    1848: (3556, 45, 3219, 43),
    1849: (3858, 103, 3371, 87),
    1850: (3745, 74, 3261, 54),
    1851: (4194, 75, 3395, 121),
    1852: (4471, 181, 3360, 192),
    1853: (4221, 94, 3480, 67),
    1854: (4393, 400, 3396, 210),
    1855: (3659, 198, 2938, 174),
    1856: (3925, 156, 3070, 125),
    1857: (4220, 124, 3795, 83),
    1858: (4203, 86, 4179, 60),
}


def write(name, head, rows):
    with (HERE / "extract" / name).open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    text = Path(sys.argv[1]) / "b33953740_djvu.txt"
    if not text.exists():
        with urllib.request.urlopen(URL, timeout=120) as answer:
            text.write_bytes(answer.read())
    flat = re.sub(r"\s+", " ", re.sub(r"(?<=\d)[.,](?=\d{3})", "", text.read_text(encoding="utf-8")))
    months = []
    for year, words in MONTHS.items():
        for month, word in enumerate(words.split(), 1):
            if word == "-":
                continue
            births, deaths = map(int, word.split("/"))
            if not re.search(rf"\b{births}\b.{{0,12}}\b{deaths}\b", flat):
                print(f"not in the text by machine: {year}-{month:02d} {births} {deaths}")
            months.append([year, month, births, deaths, f"{100 * deaths / births:.2f}"])
    write("months.csv", ["year", "month", "births_ward1", "deaths_ward1", "percent_ward1"], months)
    years = [[y, b, d, f"{100 * d / b:.2f}", p, q, f"{100 * q / p:.2f}"] for y, (b, d, p, q) in YEARS.items()]
    write("years.csv", ["year", "births_ward1", "deaths_ward1", "percent_ward1", "births_ward2", "deaths_ward2", "percent_ward2"], years)
    print(f"{len(months)} months, {len(years)} years")
    with (HERE / "SHA256SUMS").open("w", encoding="utf-8") as f:
        for path, name in [(text, text.name)] + [(HERE / n, n) for n in ("extract/months.csv", "extract/years.csv")]:
            f.write(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {name}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
