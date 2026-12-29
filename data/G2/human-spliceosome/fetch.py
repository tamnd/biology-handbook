"""Write the paths of the RNAs and a thin cloud of the proteins of a human spliceosome for G2, Chapter 6, and check them.

The source is Protein Data Bank entry 5XJC [@zhang2017splice], the human C* complex by cryo-electron microscopy, a
machine that has made the first cut and holds an intron as a lariat. The coordinates are turned so that the RNA lies
flat on the page: the three axes are the principal axes of all phosphorus atoms of the RNAs.

extract/rna.csv
  chain          U2, U5, U6 or pre (the RNA that is spliced)
  residue        the number in the entry; in pre, 1 is the first base of the intron, and the exon before it ends at -1
  base           A, C, G or U
  x, y, z        the phosphorus atom in units of 0.1 nm; x to the right, y up, z toward the reader
extract/protein.csv
  chain          the letter of the chain in the entry
  x, y, z        the alpha carbon of each fifth amino acid, turned in the same way
extract/magnesium.csv
  x, y, z        the magnesium ions of the U6 RNA

Run: python fetch.py <folder>   reads 5XJC.cif.gz in the folder (from https://files.rcsb.org/download/), writes the
                                extract and SHA256SUMS; needs numpy
     python fetch.py --check    checks the extract against SHA256SUMS, and writes nothing
"""

import gzip
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = ("rna.csv", "protein.csv", "magnesium.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")
RNA = {"H": "U2", "B": "U5", "F": "U6", "G": "pre"}


def digest(name):
    with open(os.path.join(HERE, "extract", name), "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def sums():
    return "".join(f"{digest(n)}  extract/{n}\n" for n in FILES)


def read(path):
    cols, rows = [], []
    with gzip.open(path, "rt", encoding="utf-8") as f:
        for line in f:
            if line.startswith("_atom_site."):
                cols.append(line.strip().split(".")[1])
            elif cols and line.startswith(("ATOM", "HETATM")):
                rows.append(dict(zip(cols, line.split(), strict=True)))
            elif rows:
                break
    return rows


def write(folder):
    import numpy as np

    rna, protein, ions = [], [], []
    count = {}
    for r in read(os.path.join(folder, "5XJC.cif.gz")):
        p = [float(r[k]) for k in ("Cartn_x", "Cartn_y", "Cartn_z")]
        chain, atom, n = r["auth_asym_id"], r["label_atom_id"].strip('"'), r["auth_seq_id"]
        if chain in RNA and atom == "P" and r["label_comp_id"] in "ACGU":
            rna.append(((RNA[chain], n, r["label_comp_id"]), p))
        elif atom == "CA" and r["group_PDB"] == "ATOM":
            count[chain] = count.get(chain, 0) + 1
            if count[chain] % 5 == 0:
                protein.append(((chain,), p))
        elif atom == "MG" and chain == "F":
            ions.append(((), p))
    xyz = np.array([p for _, p in rna])
    mid = xyz.mean(axis=0)
    _, _, axes = np.linalg.svd(xyz - mid, full_matrices=False)
    axes[2] = np.cross(axes[0], axes[1])  # a right-handed frame, so the picture is not a mirror image
    heads = ("chain,residue,base,x,y,z", "chain,x,y,z", "x,y,z")
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    for name, head, rows in zip(FILES, heads, (rna, protein, ions), strict=True):
        with open(os.path.join(HERE, "extract", name), "w", encoding="utf-8", newline="\n") as f:
            f.write(head + "\n")
            for key, p in rows:
                f.write(",".join([*key, *(f"{v + 0.0:.1f}" for v in axes @ (np.array(p) - mid))]) + "\n")
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(sums())
    print(len(rna), "phosphorus atoms,", len(protein), "alpha carbons,", len(ions), "ions,", len(count), "protein chains")


def main():
    if sys.argv[1:] == ["--check"]:
        with open(SUMS, encoding="utf-8") as f:
            same = f.read() == sums()
        print("The extract is as the script writes it." if same else "The extract differs from the script.")
        return 0 if same else 1
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    write(sys.argv[1])
    return 0


if __name__ == "__main__":
    sys.exit(main())
