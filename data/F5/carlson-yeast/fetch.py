"""Write the extract for F5, Chapter 4: yeast in a flask, hour by hour.

The rows were typed in from the Appendix, Table 4, of Raymond Pearl, The Biology of Population Growth, Knopf, New York,
1925 (refs/pearl1925.yaml). Pearl took them from T. Carlson, Biochemische Zeitschrift 57, 1913 (refs/carlson1913.yaml).
`amount` is the amount of yeast that a centrifuge packed together, in the units of the table. It goes with the number
of cells but is no count. Pearl's table names the steps of time "days"; other prints of the same numbers say hours,
and only hours agree with the known speed of yeast. README.md says more about it.

Run: python fetch.py           writes extract/carlson-yeast.csv, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the rows, and writes nothing
The script needs only the Python standard library and no network. The table was read on 2026-12-29.
"""

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "carlson-yeast.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")

AMOUNT = ["9.6", "18.3", "29.0", "47.2", "71.1", "119.1", "174.6", "257.3", "350.7", "441.0",
          "513.3", "559.7", "594.8", "629.4", "640.8", "651.1", "655.9", "659.6", "661.8"]


def text():
    return "hour,amount\n" + "".join(f"{h},{a}\n" for h, a in enumerate(AMOUNT))


def main():
    data = text().encode("utf-8")
    line = f"{hashlib.sha256(data).hexdigest()}  extract/carlson-yeast.csv\n"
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
    print(line, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
