"""Write the sequence of hen lysozyme, three open spectra of its peptides and the rivals of one of them, for F7, Chapter 14.

The spectra are three of the tandem mass spectra of the control sample OE0087 in the PRIDE project PXD037983
[@pridepxd037983], made public with the paper [@abdelhameed2023]: hen egg white lysozyme, cut with trypsin and weighed
on an Orbitrap Exploris 240. The sequence is entry P00698 of UniProt [@uniprotlysozymehen] without its first 18 amino
acids, which the ready protein does not have. Each cysteine was changed before the cut and is heavier by 57.0215.
The peaks are as the deposited list has them: the partners with one or more heavy isotopes are taken out already.

sequence.csv
  accession, first, last   the entry, and the numbers of the first and the last amino acid in it
  sequence                 the 129 amino acids of the ready protein in one-letter names
peptides.csv
  scan                     the number of the spectrum in the run
  sequence                 the peptide, as the search or the calculation of the chapter names it
  charge                   the number of extra protons
  mz                       the mass over charge of the whole peptide, as measured
  minute                   the time when the peptide left the column
  named_by                 authors: named so in a result file of the project; book: matched by our own calculation
spectra.csv
  scan                     the number of the spectrum
  mz                       mass over charge of one peak
  height                   the height of the peak, as a percentage of the tallest peak of the spectrum
candidates.csv             the rivals of scan 10226: each piece that trypsin would cut from a protein of baker's yeast
                           [@uniprotyeastproteome] with a mass within 1 u of the peptide, and the peptide itself
  sequence, accession      the piece and one protein that has it
  mass                     the mass of the neutral piece, calculated
  hits, places             fragments b and y with a peak within 0.02 of their m/z, and all fragments that could be there

Run: python -I fetch.py <folder>   reads OE0087.mgf (from https://ftp.pride.ebi.ac.uk/pride/data/archive/2023/01/
                                   PXD037983/) and P00698.fasta (from https://rest.uniprot.org/uniprotkb/) and
                                   yeast.fasta.gz (the proteome UP000002311, same place) in the folder, writes the
                                   four files of extract/, then SHA256SUMS
     python fetch.py --check       checks the extract against SHA256SUMS and its numbers of rows, and writes nothing
The script needs only the Python standard library and no network.
"""

import gzip
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SUMS = os.path.join(HERE, "SHA256SUMS")
PEPTIDES = {
    "10226": ("NTDGSTDYGILQINSR", "authors"),
    "6860": ("FESNFNTQATNR", "book"),
    "9717": ("GTDVQAWIR", "book"),
}
ROWS = {"candidates.csv": 84, "peptides.csv": 3, "sequence.csv": 1, "spectra.csv": 538}

MASS = dict(  # the mass of an amino acid in a chain, all atoms as their lightest isotope; cysteine as it was changed
    G=57.02146, A=71.03711, S=87.03203, P=97.05276, V=99.06841, T=101.04768, C=160.03065, L=113.08406, I=113.08406,
    N=114.04293, D=115.02694, Q=128.05858, K=128.09496, E=129.04259, M=131.04048, H=137.05891, F=147.06841,
    R=156.10111, Y=163.06333, W=186.07931,
)
WATER, PROTON = 18.01056, 1.00728


def mass(piece):
    return sum(MASS[a] for a in piece) + WATER


def hits(piece, peaks):
    """How many fragments b and y of a piece have a peak within 0.02."""
    n = 0
    for k in range(1, len(piece)):
        for x in (mass(piece[:k]) - WATER + PROTON, mass(piece[k:]) + PROTON):
            n += any(abs(p - x) <= 0.02 for p, _ in peaks)
    return n


def candidates(path, goal, peaks):
    """The pieces of all proteins of yeast with nearly the mass of the peptide, with their hits."""
    proteins, name = {}, ""
    with gzip.open(path, "rt", encoding="utf-8") as f:
        for line in f:
            if line.startswith(">"):
                name = line.split("|")[1]
                proteins[name] = ""
            else:
                proteins[name] += line.strip()
    found = {goal: "P00698"}
    for name, chain in proteins.items():
        start = 0
        for i, a in enumerate(chain, 1):
            if a in "KR" or i == len(chain):
                piece, start = chain[start:i], i
                if set(piece) <= set(MASS) and abs(mass(piece) - mass(goal)) <= 1:
                    found.setdefault(piece, name)
    rows = [(hits(p, peaks), p, name) for p, name in found.items()]
    return [f"{p},{name},{mass(p):.4f},{n},{2 * len(p) - 2}" for n, p, name in sorted(rows, key=lambda r: (-r[0], r[1]))]


def spectra(path):
    """The three spectra of the peak list, by scan number."""
    out, head, peaks = {}, {}, []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line == "BEGIN IONS":
                head, peaks = {}, []
            elif line == "END IONS":
                if head.get("SCANS") in PEPTIDES:
                    out[head["SCANS"]] = (head, peaks)
            elif "=" in line:
                key, value = line.split("=", 1)
                head[key] = value
            elif line and line[0].isdigit():
                peaks.append([float(x) for x in line.split()[:2]])
    return out


def tables(folder):
    with open(os.path.join(folder, "P00698.fasta"), encoding="utf-8") as f:
        whole = "".join(line.strip() for line in f if not line.startswith(">"))
    found = spectra(os.path.join(folder, "OE0087.mgf"))
    names = ["scan,sequence,charge,mz,minute,named_by"]
    peaks = ["scan,mz,height"]
    for scan, (peptide, who) in PEPTIDES.items():
        head, rows = found[scan]
        top = max(h for _, h in rows)
        minute = float(head["RTINSECONDS"]) / 60
        names.append(f"{scan},{peptide},{head['CHARGE'].rstrip('+')},{float(head['PEPMASS'].split()[0]):.4f},{minute:.1f},{who}")
        peaks += [f"{scan},{x:.4f},{100 * h / top:.2f}" for x, h in rows]
    rivals = candidates(os.path.join(folder, "yeast.fasta.gz"), PEPTIDES["10226"][0], found["10226"][1])
    return {
        "candidates.csv": ["sequence,accession,mass,hits,places", *rivals],
        "peptides.csv": names,
        "sequence.csv": ["accession,first,last,sequence", f"P00698,19,{len(whole)},{whole[18:]}"],
        "spectra.csv": peaks,
    }


def main():
    args = sys.argv[1:]
    if args == ["--check"]:
        same, sums = True, ""
        for name, rows in sorted(ROWS.items()):
            with open(os.path.join(HERE, "extract", name), "rb") as f:
                data = f.read()
            sums += f"{hashlib.sha256(data).hexdigest()}  extract/{name}\n"
            same = same and data.decode().count("\n") == rows + 1
        with open(SUMS, encoding="utf-8") as f:
            same = same and f.read() == sums
        print("The extract is as the script writes it." if same else "The extract differs from the script.")
        return 0 if same else 1
    if len(args) != 1:
        print(__doc__)
        return 2
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    sums = ""
    for name, lines in sorted(tables(args[0]).items()):
        data = ("\n".join(lines) + "\n").encode()
        with open(os.path.join(HERE, "extract", name), "wb") as f:
            f.write(data)
        sums += f"{hashlib.sha256(data).hexdigest()}  extract/{name}\n"
        print(f"{len(lines) - 1} rows in extract/{name}")
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(sums)
    return 0


if __name__ == "__main__":
    sys.exit(main())
