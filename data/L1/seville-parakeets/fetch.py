"""Write the extract of the parakeets of Seville of L1, Chapter 6, and check it.

The rows were typed from the text of the results of hernandezbrito2022 (Animals 12:677, CC BY 4.0), opened in December
2026. The paper has a count for most years, but only in its figure and in a supplement that could not be opened. So this
file has only the years with a number in the text. `ringnecked` is the count at the roosts after breeding. `monk` is an
estimate from the number of nest chambers in use before breeding, and `monk_error` is its error when the text gives one.

Run: python fetch.py           writes extract/counts.csv, then SHA256SUMS
     python fetch.py --check   checks the file against the rows and SHA256SUMS, and writes nothing
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SUMS = os.path.join(HERE, "SHA256SUMS")

ROWS = [(2000, 10, 8, ""), (2002, 50, "", ""), (2011, 1000, "", ""), (2013, 1200, 70, 13), (2015, 1367, 96, ""),
        (2021, 6300, 1487, 273)]

FILES = {"extract/counts.csv": (["year", "ringnecked", "monk", "monk_error"], ROWS)}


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
