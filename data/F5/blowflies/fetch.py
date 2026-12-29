"""Write the extract of the blowflies of Chapter 8, Rhythms, from the raw file, and check it.

The raw file `raw/NichAdults.txt` is one of the files of Ecological Archives E083-042-S1, the supplement of Ellner,
Seifu and Smith (2002). It came from figshare, https://doi.org/10.6084/m9.figshare.3522365.v1, on 2026-12-28, in the
archive ECOL_83_42.zip (MD5 17af04e927f6d447cbba1a2616c784a1, the sum that figshare gives). It has one count on each
line, one count for every second day.

Run: python3 -I fetch.py           writes extract/adults.csv, then SHA256SUMS
     python3 -I fetch.py --check   checks both files against SHA256SUMS, and writes nothing
The script needs only the Python standard library and no network.
"""

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = "raw/NichAdults.txt"
OUT = "extract/adults.csv"


def read(name):
    with open(os.path.join(HERE, name), "rb") as f:
        return f.read()


def extract():
    counts = [int(line) for line in read(RAW).decode("ascii").split()]
    if len(counts) != 180:
        raise ValueError(f"{len(counts)} counts, and not 180")
    return ("day,adults\n" + "".join(f"{2 * i},{n}\n" for i, n in enumerate(counts))).encode("ascii")


def sums(out):
    return "".join(f"{hashlib.sha256(data).hexdigest()}  {name}\n" for name, data in ((RAW, read(RAW)), (OUT, out)))


def main():
    out = extract()
    if "--check" in sys.argv[1:]:
        same = read(OUT) == out and read("SHA256SUMS").decode("ascii") == sums(out)
        print("The files are the files of SHA256SUMS." if same else "A file differs from SHA256SUMS.")
        return 0 if same else 1
    with open(os.path.join(HERE, OUT), "wb") as f:
        f.write(out)
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="ascii") as f:
        f.write(sums(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
