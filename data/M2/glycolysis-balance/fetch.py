"""Write the table of the ten steps of glycolysis of M2, Chapter 4, and check it.

The steps were read from Rhea (https://www.rhea-db.org), release 143 of 2026-11-04, and the formula and the charge of
each compound from ChEBI (https://www.ebi.ac.uk/chebi), both on 2026-12-29. Rhea writes each compound in the form that
is most common at pH 7.3, and so do these tables. All steps are balanced for atoms and for charge.

compounds.csv, one row for each compound:
  name      name of the compound in the book
  chebi     number of the compound in ChEBI
  formula   formula of the form at pH 7.3
  C, H, N, O, P, S   number of atoms of each element
  charge    charge of the form at pH 7.3, in units of the charge of a proton

steps.csv, one row for each step, in the order and in the direction of glycolysis:
  step      number of the step, 1 to 10
  rhea      number of the reaction in Rhea, without a direction
  turned    yes when Rhea writes the reaction the other way round
  ec        class of the enzyme that the chapter names
  enzyme    name of the enzyme
  equation  the step as it goes in glycolysis

matrix.csv, the stoichiometric matrix:
  name      the compound of the row
  1 to 10   how many molecules of it one round of the step makes; a minus sign means that it uses them

Rhea gives glucose 6-phosphate a different number in ChEBI in step 1 (any ring form, CHEBI:61548) and in step 2 (the
alpha ring, CHEBI:58225). The formula and the charge are the same, and the tables have one row for both.

Run: python fetch.py FOLDER    reads FOLDER/rhea/list.tsv and FOLDER/chebi/<number>.json, checks that each step
                               balances, and writes the extract, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS, and writes nothing
list.tsv holds the answers of https://www.rhea-db.org/rhea?query=rhea:<number>&columns=rhea-id,equation,chebi-id,ec&format=tsv
and the JSON files those of https://www.ebi.ac.uk/chebi/backend/api/public/compound/CHEBI:<number>/.
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SUMS = os.path.join(HERE, "SHA256SUMS")
FILES = ("compounds.csv", "matrix.csv", "steps.csv")
ELEMENTS = ("C", "H", "N", "O", "P", "S")

NAMES = {
    4167: "glucose",
    61548: "glucose 6-phosphate",
    57634: "fructose 6-phosphate",
    32966: "fructose 1,6-bisphosphate",
    57642: "dihydroxyacetone phosphate",
    59776: "glyceraldehyde 3-phosphate",
    57604: "1,3-bisphosphoglycerate",
    58272: "3-phosphoglycerate",
    58289: "2-phosphoglycerate",
    58702: "phosphoenolpyruvate",
    15361: "pyruvate",
    30616: "ATP",
    456216: "ADP",
    43474: "phosphate",
    57540: "NAD+",
    57945: "NADH",
    15378: "H+",
    15377: "water",
}
SAME = {58225: 61548}  # the alpha ring of glucose 6-phosphate
# Rhea number, class of the enzyme, its name, compounds used up, compounds made
STEPS = [
    (17825, "2.7.1.1", "hexokinase", (4167, 30616), (61548, 456216, 15378)),
    (11816, "5.3.1.9", "glucose-6-phosphate isomerase", (61548,), (57634,)),
    (16109, "2.7.1.11", "6-phosphofructokinase", (57634, 30616), (32966, 456216, 15378)),
    (14729, "4.1.2.13", "fructose-bisphosphate aldolase", (32966,), (57642, 59776)),
    (18585, "5.3.1.1", "triose-phosphate isomerase", (57642,), (59776,)),
    (10300, "1.2.1.12", "glyceraldehyde-3-phosphate dehydrogenase", (59776, 43474, 57540), (57604, 57945, 15378)),
    (14801, "2.7.2.3", "phosphoglycerate kinase", (57604, 456216), (58272, 30616)),
    (15901, "5.4.2.11", "phosphoglycerate mutase", (58272,), (58289,)),
    (10164, "4.2.1.11", "enolase", (58289,), (58702, 15377)),
    (18157, "2.7.1.40", "pyruvate kinase", (58702, 456216, 15378), (15361, 30616)),
]


def compounds(folder):
    rows = {}
    for number, name in {**NAMES, **{k: NAMES[v] for k, v in SAME.items()}}.items():
        with open(os.path.join(folder, "chebi", f"{number}.json"), encoding="utf-8") as f:
            data = json.load(f)["chemical_data"]
        count = dict.fromkeys(ELEMENTS, 0)
        for element, n in re.findall(r"([A-Z][a-z]?)(\d*)", data["formula"]):
            count[element] += int(n or 1)
        rows[number] = (name, number, data["formula"], *count.values(), int(data["charge"]))
    for other, number in SAME.items():
        assert rows.pop(other)[2:] == rows[number][2:]
    return rows


def rhea(folder):
    """number of the reaction -> the compounds left and right of the sign, in the order of ChEBI numbers of Rhea"""
    out = {}
    with open(os.path.join(folder, "rhea", "list.tsv"), encoding="utf-8") as f:
        for line in f:
            if line.startswith("RHEA:"):
                name, equation, ids, ec = line.rstrip("\n").split("\t")
                ids = [SAME.get(int(v[6:]), int(v[6:])) for v in ids.split(";")]
                left = equation.split(" = ")[0].count(" + ") + 1
                out[int(name[5:])] = (tuple(ids[:left]), tuple(ids[left:]), ec)
    return out


def build(folder):
    table, known = compounds(folder), rhea(folder)
    steps, matrix = [], {number: [0] * len(STEPS) for number in NAMES}
    for k, (number, ec, enzyme, used, made) in enumerate(STEPS):
        left, right, classes = known[number]
        assert ec in classes, number
        turned = set(left) != set(used)
        assert {frozenset(left), frozenset(right)} == {frozenset(used), frozenset(made)}, number
        for c in used:
            matrix[c][k] -= 1
        for c in made:
            matrix[c][k] += 1
        for column in range(3, 10):  # the six elements and the charge
            assert sum(table[c][column] * matrix[c][k] for c in NAMES) == 0, (number, column)
        equation = " + ".join(NAMES[c] for c in used) + " -> " + " + ".join(NAMES[c] for c in made)
        steps.append([k + 1, number, "yes" if turned else "no", ec, enzyme, equation])
    return {
        "compounds.csv": text(["name", "chebi", "formula", *ELEMENTS, "charge"], [table[c] for c in NAMES]),
        "matrix.csv": text(["name", *range(1, 11)], [[NAMES[c], *matrix[c]] for c in NAMES]),
        "steps.csv": text(["step", "rhea", "turned", "ec", "enzyme", "equation"], steps),
    }


def text(head, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(head)
    w.writerows(rows)
    return buf.getvalue()


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    if sys.argv[1] == "--check":
        lines = []
        for name in FILES:
            with open(os.path.join(HERE, "extract", name), "rb") as f:
                lines.append(f"{hashlib.sha256(f.read()).hexdigest()}  extract/{name}\n")
        with open(SUMS, encoding="utf-8") as f:
            same = f.read() == "".join(lines)
        print("The extract is as the checksums say." if same else "The extract differs from the checksums.")
        return 0 if same else 1
    files = build(sys.argv[1])
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    with open(SUMS, "w", encoding="utf-8") as sums:
        for name in FILES:
            data = files[name].encode("utf-8")
            with open(os.path.join(HERE, "extract", name), "wb") as f:
                f.write(data)
            sums.write(f"{hashlib.sha256(data).hexdigest()}  extract/{name}\n")
            print(f"{data.count(10) - 1} rows in extract/{name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
