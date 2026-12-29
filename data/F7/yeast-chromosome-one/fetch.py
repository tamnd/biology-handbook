"""Fetch chromosome I of baker's yeast for the data lab of F7, Chapter 12, and check the extract.

The sequence is chromosome I of the reference strain S288C of Saccharomyces cerevisiae, assembly R64-1-1, 230,218 letters.
It was read on 2026-12-29 from the REST service of Ensembl:
  https://rest.ensembl.org/sequence/region/saccharomyces_cerevisiae/I:1..230218:1?coord_system_version=R64-1-1

extract/chromosome-one.txt holds the letters of one strand from the left end to the right end, 100 letters in a line.
count.py counts near matches of a word of 20 letters in it.

Run: python fetch.py           downloads the sequence, writes the extract, and then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS, and writes nothing
The script needs only the Python standard library. The request names no person and no address.
"""

import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SUMS = os.path.join(HERE, "SHA256SUMS")
NAME = "extract/chromosome-one.txt"
LETTERS = 230218
URL = f"https://rest.ensembl.org/sequence/region/saccharomyces_cerevisiae/I:1..{LETTERS}:1?coord_system_version=R64-1-1"


def main():
    path = os.path.join(HERE, NAME)
    if "--check" not in sys.argv:
        ask = urllib.request.Request(URL, headers={"Content-Type": "text/plain", "User-Agent": "python"})
        with urllib.request.urlopen(ask, timeout=60) as answer:
            text = answer.read().decode("ascii").strip()
        if len(text) != LETTERS or set(text) - set("ACGT"):
            sys.exit("The answer is not the sequence that was expected.")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="ascii", newline="\n") as f:
            f.writelines(text[i : i + 100] + "\n" for i in range(0, len(text), 100))
    with open(path, "rb") as f:
        line = f"{hashlib.sha256(f.read()).hexdigest()}  {NAME}\n"
    if "--check" not in sys.argv:
        with open(SUMS, "w", encoding="utf-8") as f:
            f.write(line)
    with open(SUMS, encoding="utf-8") as f:
        same = f.read() == line
    print("The extract is as the checksums say." if same else "The extract differs from the checksums.")
    return 0 if same else 1


if __name__ == "__main__":
    sys.exit(main())
