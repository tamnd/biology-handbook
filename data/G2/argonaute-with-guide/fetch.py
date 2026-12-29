"""Write the extract of human Argonaute2 with a guide and a target RNA (G2, Chapter 12), and check it.

The rows are coordinates of entry 4W5O of the Protein Data Bank (https://www.rcsb.org), which is in the public domain (CC0)
[@schirle2014]. The coordinate file was downloaded from https://files.rcsb.org/download/4W5O.cif on 2026-12-29.

extract/protein.csv   one row for each amino acid seen: number, name, and the place of its alpha carbon in angstroms
extract/rna.csv       one row for each nucleotide seen: strand (guide or target), number from the 5' end, base, place of the
                      phosphorus (empty where there is none), place of C1', and the middle of the atoms of the base

Run: python fetch.py 4W5O.cif   writes extract/ and SHA256SUMS
     python fetch.py --check    checks the files of extract/ against SHA256SUMS and counts the rows; writes nothing
"""

import csv
import hashlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "extract"
SUMS = HERE / "SHA256SUMS"
ROWS = {"protein.csv": 801, "rna.csv": 30}
BACKBONE = {"P", "OP1", "OP2", "OP3"}


def main():
    if "--check" in sys.argv[1:]:
        want = dict(reversed(line.split("  ")) for line in SUMS.read_text(encoding="utf-8").splitlines())
        good = True
        for name, rows in ROWS.items():
            data = (OUT / name).read_bytes()
            good = good and want[f"extract/{name}"] == hashlib.sha256(data).hexdigest() and data.count(b"\n") - 1 == rows
        print(f"The extract has its checksums and {sum(ROWS.values())} rows." if good else "The extract differs from the script.")
        return 0 if good else 1
    text = Path(sys.argv[1]).read_text(encoding="utf-8")
    fields = re.findall(r"^_atom_site\.(\w+)", text, re.M)
    seen = {}
    for line in text.splitlines():
        if line.startswith(("ATOM ", "HETATM ")):
            a = dict(zip(fields, line.split(), strict=True))
            if a["label_entity_id"] in "123" and a["label_alt_id"] in ".A":
                key = (a["label_entity_id"], int(a["auth_seq_id"]), a["auth_comp_id"])
                place = [float(a[f"Cartn_{v}"]) for v in "xyz"]
                seen.setdefault(key, {})[a["label_atom_id"].strip('"')] = place
    protein, rna = [], []
    for (entity, number, name), atoms in seen.items():
        if entity == "1":
            protein.append([number, name, *atoms["CA"]])
        else:
            base = [p for n, p in atoms.items() if "'" not in n and n not in BACKBONE]
            mid = [round(sum(p[k] for p in base) / len(base), 3) for k in range(3)] if base else ["", "", ""]
            strand = "guide" if entity == "2" else "target"
            rna.append([strand, number, name, *atoms.get("P", ["", "", ""]), *atoms.get("C1'", ["", "", ""]), *mid])
    OUT.mkdir(exist_ok=True)
    heads = {
        "protein.csv": ["number", "residue", "x", "y", "z"],
        "rna.csv": ["strand", "number", "base", "px", "py", "pz", "x", "y", "z", "bx", "by", "bz"],
    }
    for name, rows in (("protein.csv", protein), ("rna.csv", rna)):
        assert len(rows) == ROWS[name], (name, len(rows))
        with (OUT / name).open("w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(heads[name])
            w.writerows(rows)
    sums = "".join(f"{hashlib.sha256((OUT / n).read_bytes()).hexdigest()}  extract/{n}\n" for n in ROWS)
    SUMS.write_text(sums, encoding="utf-8")
    print(sums)
    return 0


if __name__ == "__main__":
    sys.exit(main())
