"""Write the extract of the data lab "Which molecules stand where the roads meet?" of M2, Chapter 1, and check it.

The rows are all reactions that Reactome files under its human pathway Metabolism (R-HSA-1430728) and that are not marked
as a reaction of a disease. They were asked from the Content Service of Reactome, https://reactome.org/ContentService, on
2026-12-29, release 99 [@reactome2026]. Nothing was typed by hand.

  data/pathway/R-HSA-1430728/containedEvents   gives the reactions
  data/query/ids                               gives, for 20 reactions at a time, what goes in and what comes out

Columns:
  id       the stable number of the reaction in Reactome
  name     the name that Reactome gives to the reaction
  in_      what goes in, each as "name [room of the cell]", each once, parted by " | "
  out      what comes out, in the same way

Reactome writes the short names of its curators, for example PYR for pyruvate, 2OG for 2-oxoglutarate and Ac-CoA for
acetyl-CoA. How many copies of a molecule a reaction takes is not in the extract. The enzyme is not in `in_` or `out`
unless the reaction changes it. A step that carries a molecule through a membrane is a row too, with the same name on
both sides and two rooms.

Run: python fetch.py --write    asks Reactome (about 120 requests, two minutes), writes extract/ and SHA256SUMS
     python fetch.py --check    checks the extract against SHA256SUMS and prints the counts, and writes nothing
The script needs only the Python standard library.
"""

import collections
import csv
import hashlib
import io
import json
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "human-reactions.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")
SERVICE = "https://reactome.org/ContentService/data/"
HEAD = ["id", "name", "in_", "out"]


def ask(path, body=None):
    head = {"Accept": "application/json", "Content-Type": "text/plain", "User-Agent": "python-urllib"}
    with urllib.request.urlopen(urllib.request.Request(SERVICE + path, data=body, headers=head), timeout=90) as f:
        return json.load(f)


def by_number(tree, found):
    """All objects of an answer by their number: Reactome writes an object once and then only its number."""
    if isinstance(tree, dict):
        if "displayName" in tree:
            found.setdefault(tree["dbId"], tree["displayName"])
        for v in tree.values():
            by_number(v, found)
    elif isinstance(tree, list):
        for v in tree:
            by_number(v, found)
    return found


def extract():
    events = [e for e in ask("pathway/R-HSA-1430728/containedEvents") if isinstance(e, dict)]
    ids = sorted({e["stId"] for e in events if "Pathway" not in e["schemaClass"] and not e.get("isInDisease")})
    rows = []
    for k in range(0, len(ids), 20):
        answer = ask("query/ids", ",".join(ids[k:k + 20]).encode())
        names = by_number(answer, {})
        for e in answer:
            sides = [sorted({x["displayName"] if isinstance(x, dict) else names[x] for x in e.get(s, [])}) for s in ("input", "output")]
            rows.append([e["stId"], e["displayName"], *(" | ".join(s) for s in sides)])
        time.sleep(0.5)
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(HEAD)
    w.writerows(sorted(rows))
    return buf.getvalue()


def molecules(row):
    """The molecules of a reaction, each once, without the room."""
    return {x.rsplit(" [", 1)[0] for side in ("in_", "out") for x in row[side].split(" | ") if x}


def main():
    args = sys.argv[1:]
    if args == ["--check"]:
        with open(OUT, encoding="utf-8", newline="") as f:
            text = f.read()
        line = f"{hashlib.sha256(text.encode()).hexdigest()}  extract/human-reactions.csv\n"
        with open(SUMS, encoding="utf-8") as f:
            same = f.read() == line
        rows = list(csv.DictReader(io.StringIO(text)))
        count = collections.Counter(m for r in rows for m in molecules(r))
        print("The extract has the sum of SHA256SUMS." if same else "The extract differs from SHA256SUMS.")
        print(f"{len(rows)} reactions, {len(count)} molecules, {sum(1 for n in count.values() if n == 1)} of them in one reaction only")
        for name, n in count.most_common(60):
            print(f"{n:5d}  {name}")
        return 0 if same else 1
    if args != ["--write"]:
        print(__doc__)
        return 2
    data = extract().encode()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(data)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(f"{hashlib.sha256(data).hexdigest()}  extract/human-reactions.csv\n")
    print(f"{data.count(10) - 1} rows in extract/human-reactions.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
