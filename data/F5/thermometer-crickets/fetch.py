"""Write the extract of the data set of F5, Chapter 1: how fast tree crickets chirp at different temperatures.

The dots were read from the printed graph on page 264 of Bessey and Bessey [@bessey1898]. The paper gives no table. The
scan of the Early Journal Content at the Internet Archive (item jstor-2452666, page image 2452666_0002.jp2, 1550 by 2500
points) was opened on 2026-12-29. The places of the dots were taken by eye on a cut-out of the page that was enlarged
2000/1120 times, and set against the printed lines of the graph paper: 56 and 84 degrees Fahrenheit across, 220 and 40
chirps per minute upwards.

A dot is about 1.5 chirps per minute wide. Dots that lie on each other count once, so there are 52 dots for the 86 counts
of the paper. Check: the paper gives in its text 122, 121, 122 and 118 chirps per minute at 66.5 degrees Fahrenheit, and
the dot at 66.5 degrees reads 122.

Columns:
  temperature_f    air temperature in degrees Fahrenheit, as printed, to 0.1
  temperature_c    the same temperature in degrees Celsius, to 0.1
  chirps_per_min   chirps in one minute, to 1

Run: python fetch.py           writes extract/crickets.csv, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the rows, and writes nothing
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "crickets.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")

# The dots, in points of the enlarged cut-out: across from its left edge, and down from its upper edge.
DOTS = [
    (56, 1011), (180, 1004), (231, 980), (307, 987), (363, 888), (369, 915), (369, 924), (400, 927), (415, 907),
    (465, 864), (484, 888), (560, 827), (623, 873), (623, 882), (704, 820), (748, 828), (748, 846), (812, 760),
    (825, 743), (825, 752), (907, 720), (970, 698), (983, 673), (983, 682), (1001, 645), (1001, 660), (1095, 610),
    (1114, 624), (1158, 586), (1158, 595), (1252, 615), (1252, 624), (1333, 589), (1345, 538), (1346, 514),
    (1346, 462), (1346, 453), (1377, 479), (1380, 446), (1427, 448), (1427, 440), (1440, 482), (1484, 479),
    (1502, 442), (1567, 394), (1598, 386), (1717, 347), (1717, 338), (1724, 231), (1797, 300), (1825, 294),
    (1848, 313),
]
SCALE = 1120 / 2000        # points of the scan for each point of the cut-out
LEFT, TOP = 280, 760       # the corner of the cut-out in the scan
F56, F84 = 365.0, 1349.5   # the printed lines of 56 and 84 degrees Fahrenheit in the scan
N220, N40 = 845.2, 1469.5  # the printed lines of 220 and 40 chirps per minute in the scan


def rows():
    out = []
    for x, y in DOTS:
        f = 56 + 28 * (LEFT + SCALE * x - F56) / (F84 - F56)
        n = 220 - 180 * (TOP + SCALE * y - N220) / (N40 - N220)
        out.append([f"{f:.1f}", f"{(f - 32) / 1.8:.1f}", f"{n:.0f}"])
    return sorted(out, key=lambda r: (float(r[0]), float(r[2])))


def text():
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["temperature_f", "temperature_c", "chirps_per_min"])
    w.writerows(rows())
    return buf.getvalue()


def main():
    data = text().encode("utf-8")
    line = f"{hashlib.sha256(data).hexdigest()}  extract/crickets.csv\n"
    if "--check" in sys.argv[1:]:
        with open(OUT, "rb") as f:
            same = f.read() == data
        with open(SUMS, encoding="utf-8") as f:
            same = same and f.read() == line
        print("The extract is as the script writes it." if same else "The extract differs from the script.")
        return 0 if same else 1
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(data)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"{len(DOTS)} rows in extract/crickets.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
