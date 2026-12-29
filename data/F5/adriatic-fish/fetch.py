"""Write the extract of the share of sharks and their kin in the catch of three Adriatic ports, 1905 to 1923, and check it.

The rows were typed by hand from the printed table of Vito Volterra, Leçons sur la théorie mathématique de la lutte pour
la vie (1931). A picture of that table is Figure 4 of the preprint arXiv:2611.24855. The numbers are those of Umberto
D'Ancona. Each number is the percentage of selachians (sharks, rays and their kin) in all the fish of the market.

Run: python3 fetch.py           writes extract/selachians.csv and SHA256SUMS
     python3 fetch.py --check   checks the two files, and writes nothing
The script needs only the Python standard library and no network.
"""

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "selachians.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")

PORTS = {
    "Trieste": {1910: 5.7, 1911: 8.8, 1912: 9.5, 1913: 15.7, 1914: 14.6, 1915: 7.6, 1916: 16.2, 1917: 15.4, 1919: 19.9,
                1920: 15.8, 1921: 13.3, 1922: 10.7, 1923: 10.2},
    "Fiume": {1914: 11.9, 1915: 21.4, 1916: 22.1, 1917: 21.2, 1918: 36.4, 1919: 27.3, 1920: 16.0, 1921: 15.9,
              1922: 14.8, 1923: 10.7},
    "Venice": {1905: 21.8, 1919: 30.9, 1920: 25.3, 1921: 25.9, 1922: 26.8, 1923: 26.6},
}


def text():
    lines = ["port,year,selachian_percent"]
    lines += [f"{port},{year},{share}" for port, years in PORTS.items() for year, share in years.items()]
    return "\n".join(lines) + "\n"


def main():
    data = text().encode("utf-8")
    line = f"{hashlib.sha256(data).hexdigest()}  extract/selachians.csv\n"
    if "--check" in sys.argv[1:]:
        with open(OUT, "rb") as f:
            same = f.read() == data
        with open(SUMS, encoding="utf-8") as f:
            same = same and f.read() == line
        print("The extract is as the script writes it." if same else "The extract differs from the script.")
        return 0 if same else 1
    with open(OUT, "wb") as f:
        f.write(data)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(line)
    print(data.count(b"\n") - 1, "rows in extract/selachians.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
