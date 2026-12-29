"""Write the extracts for the drawings of transfer RNA and of the ribosome in G2, Chapter 8, and check them.

The rows are places of atoms from four entries of the Protein Data Bank (https://www.rcsb.org), whose data are in the public
domain (CC0). The files were downloaded from https://files.rcsb.org/download/<entry>.cif.gz on 2026-12-29.
  1EHZ  phenylalanine transfer RNA of baker's yeast, 1.93 angstroms [@shi2000]
  1GTR  glutaminyl-tRNA synthetase of E. coli with its transfer RNA and ATP [@rould1991]
  1FFK  large subunit of the ribosome of Haloarcula marismortui, 2.4 angstroms [@ban2000]; of a protein the file has the CA atoms only
  1FFZ  part of the same subunit with a copy of the reaction between two amino acids in the active centre [@nissen2000]

All places are in angstroms, as in the files; 10 angstroms are 1 nanometre.
extract/trna-phe.csv       number, residue, atom, x, y, z: P, C4' and C1' of each nucleotide of 1EHZ, and the bases of 3, 4, 69 and 70
extract/glutamine.csv      part (enzyme, trna, atp), number, residue, atom, x, y, z: CA, or P, C4' and C1', or all atoms of ATP, of 1GTR
extract/contacts.csv       number, residue, distance: the shortest distance from each nucleotide of 1GTR to an atom of the enzyme
extract/large-subunit.csv  part (rna, protein, centre), chain, number, x, y, z: C1' of each nucleotide and CA of each amino acid of 1FFK, and the
                           phosphorus atom of 1FFZ that stands for the new peptide bond, moved onto 1FFK by the 496 nucleotides that both have
extract/near-centre.csv    part, chain, number, residue, distance: the 60 nucleotides (any atom) and the 20 amino acids (CA) nearest to the centre

Run: python fetch.py DIR        reads DIR/1EHZ.cif.gz and the others, writes the extracts, then SHA256SUMS
     python fetch.py --check    checks the extracts against SHA256SUMS, and writes nothing
The check needs only the standard library. Writing needs numpy. Neither uses the network.
"""

import csv
import gzip
import hashlib
import os
import shlex
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SUMS = os.path.join(HERE, "SHA256SUMS")
OUT = os.path.join(HERE, "extract")
NAMES = ("contacts.csv", "glutamine.csv", "large-subunit.csv", "near-centre.csv", "trna-phe.csv")
SUGAR = ("P", "C4'", "C1'")


def atoms(folder, entry):
    """(entity, chain, number, residue, atom, (x, y, z) as text) for each atom of an entry, water left out."""
    names, out = [], []
    with gzip.open(os.path.join(folder, entry + ".cif.gz"), "rt", encoding="utf-8") as f:
        for line in f:
            if line.startswith("_atom_site."):
                names.append(line.split(".")[1].strip())
            elif names and line.startswith(("ATOM", "HETATM")):
                r = dict(zip(names, shlex.split(line), strict=True))
                if r["label_comp_id"] != "HOH" and r["label_alt_id"] in ".A":
                    place = tuple(r[f"Cartn_{k}"] for k in "xyz")
                    out.append((r["label_entity_id"], r["auth_asym_id"], int(r["auth_seq_id"]), r["auth_comp_id"], r["auth_atom_id"], place))
            elif names and line.startswith("#"):
                break
    return out


def write(name, head, rows):
    with open(os.path.join(OUT, name), "w", newline="", encoding="utf-8") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(head)
        out.writerows(rows)


def extracts(folder):
    import numpy as np

    def at(p):
        return np.array([float(v) for v in p])

    wobble = {3, 4, 69, 70}
    rows = [
        (n, r, a, *p)
        for e, _, n, r, a, p in atoms(folder, "1EHZ")
        if e == "1" and (a in SUGAR or n in wobble and "'" not in a and "P" not in a)
    ]
    write("trna-phe.csv", ("number", "residue", "atom", "x", "y", "z"), rows)

    gln = atoms(folder, "1GTR")
    rows = [("enzyme", n, r, a, *p) for e, _, n, r, a, p in gln if e == "2" and a == "CA"]
    rows += [("trna", n, r, a, *p) for e, _, n, r, a, p in gln if e == "1" and a in SUGAR]
    rows += [("atp", n, r, a, *p) for e, _, n, r, a, p in gln if e == "3"]
    write("glutamine.csv", ("part", "number", "residue", "atom", "x", "y", "z"), rows)
    enzyme = np.array([at(p) for e, *_, p in gln if e == "2"])
    near = {}
    for e, _, n, r, _, p in gln:
        if e == "1":
            near[n, r] = min(near.get((n, r), 999.0), float(np.linalg.norm(enzyme - at(p), axis=1).min()))
    write("contacts.csv", ("number", "residue", "distance"), [(n, r, f"{d:.2f}") for (n, r), d in near.items()])

    big, part = atoms(folder, "1FFK"), atoms(folder, "1FFZ")
    q = {n: at(p) for e, _, n, _, a, p in big if e == "1" and a == "C1'"}
    s = {n: at(p) for e, _, n, _, a, p in part if e == "1" and a == "C1'"}
    both = sorted(set(q) & set(s))
    u, v = np.array([s[n] for n in both]), np.array([q[n] for n in both])
    a, _, b = np.linalg.svd((u - u.mean(0)).T @ (v - v.mean(0)))
    turn = b.T @ np.diag([1, 1, np.sign(np.linalg.det(b.T @ a.T))]) @ a.T
    centre = next(at(p) for e, _, n, r, a, p in part if r == "PU" and a == "P")
    centre = turn @ (centre - u.mean(0)) + v.mean(0)
    chains = {str(k) for k in range(3, 30)}
    rows = [("rna", c, n, *p) for e, c, n, _, a, p in big if e in "12" and a == "C1'"]
    rows += [("protein", c, n, *p) for e, c, n, _, a, p in big if e in chains and a == "CA"]
    rows += [("centre", "B", 77, *(f"{x:.3f}" for x in centre))]
    write("large-subunit.csv", ("part", "chain", "number", "x", "y", "z"), rows)
    near = {}
    for e, c, n, r, a, p in big:
        if e in "12" or e in chains and a == "CA":
            k = ("rna" if e in "12" else "protein", c, n, r)
            near[k] = min(near.get(k, 999.0), float(np.linalg.norm(at(p) - centre)))
    rows = [(*k, f"{d:.2f}") for k, d in sorted(near.items(), key=lambda t: t[1])]
    write("near-centre.csv", ("part", "chain", "number", "residue", "distance"), [r for r in rows if r[0] == "rna"][:60] + [r for r in rows if r[0] == "protein"][:20])


def digests():
    out = []
    for name in NAMES:
        with open(os.path.join(OUT, name), "rb") as f:
            out.append(f"{hashlib.sha256(f.read()).hexdigest()}  extract/{name}\n")
    return "".join(out)


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    if sys.argv[1] == "--check":
        with open(SUMS, encoding="utf-8") as f:
            same = f.read() == digests()
        print("The extracts agree with SHA256SUMS." if same else "The extracts differ from SHA256SUMS.")
        return 0 if same else 1
    os.makedirs(OUT, exist_ok=True)
    extracts(sys.argv[1])
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(digests())
    return 0


if __name__ == "__main__":
    sys.exit(main())
