"""Write the three tables of M1, Chapter 1, that come from UniProt, and check them.

Source: UniProt release 2026_04 [@uniprot2025], read on 2026-12-28. The page of an entry is
https://www.uniprot.org/uniprotkb/ followed by its accession.

extract/length-classes.csv   the number of proteins in each class of length. Human: the 20,414 entries of Swiss-Prot,
                             the part of UniProt that people have checked, in the human reference proteome
                             UP000005640, one protein for each gene. E. coli: the 4,403 entries of the reference
                             proteome UP000000625 of the strain K-12. The lengths count the whole chain as the gene
                             codes it. The last class is open.
extract/functions.csv        the number of human entries of Swiss-Prot with a term of the Gene Ontology for what a
                             protein does. An entry can have several terms, so the numbers do not add up to a total.
extract/chains.csv           four proteins: length of the chain that does the work, number of cysteines, number of oily
                             side chains (Ala, Gly, Val, Leu, Ile, Met, Pro, Phe, Trp), of side chains with a positive
                             charge (Lys, Arg) and with a negative one (Asp, Glu), and the first 24 amino acids in the
                             one-letter code.

Run: python fetch.py           writes the three tables, then SHA256SUMS
     python fetch.py --check   checks the tables against this script and SHA256SUMS, and writes nothing
The script needs only the Python standard library and no network.
"""

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SUMS = os.path.join(HERE, "SHA256SUMS")
HUMAN = [750, 2907, 2815, 3354, 2509, 2007, 1321, 1027, 706, 609, 458, 350, 272, 204, 173, 115, 104, 97, 89, 80, 467]
ECOLI = [556, 939, 975, 798, 551, 235, 117, 90, 63, 22, 18, 12, 9, 8, 5, 3, 1, 0, 0, 0, 1]
FUNCTIONS = [
    ("catalytic activity", "GO:0003824", 5497),
    ("transporter activity", "GO:0005215", 1233),
    ("signaling receptor activity", "GO:0038023", 1616),
    ("DNA-binding transcription factor activity", "GO:0003700", 1444),
    ("structural molecule activity", "GO:0005198", 827),
    ("antigen binding", "GO:0003823", 179),
    ("cytoskeletal motor activity", "GO:0003774", 115),
]
CHAINS = [
    ("hair keratin K31", "Q15323", 416, 25, 152, 42, 60, "MPYNFCLPSLSCRTSCSSRPCVPP"),
    ("haemoglobin, beta chain", "P68871", 146, 2, 82, 14, 15, "VHLTPEEKSAVTALWGKVNVDEVG"),
    ("haemoglobin, alpha chain", "P69905", 141, 1, 76, 14, 12, "VLSPADKTNVKAAWGKVGAHAGEY"),
    ("salivary amylase", "P0DUB6", 496, 11, 238, 51, 55, "QYSSNTQQGRTSIVHLFEWRWVDI"),
]


def tables():
    lengths = ["from,to,human,ecoli"]
    for k, (h, e) in enumerate(zip(HUMAN, ECOLI)):
        lengths.append(f"{100 * k},{100 * k + 99 if k < 20 else ''},{h},{e}")
    functions = ["term,go,human_entries", *(f"{t},{g},{n}" for t, g, n in FUNCTIONS)]
    chains = ["protein,uniprot,length,cysteines,oily,positive,negative,first_24"]
    chains += [",".join([f'"{r[0]}"' if "," in r[0] else r[0], *map(str, r[1:])]) for r in CHAINS]
    return {"length-classes.csv": lengths, "functions.csv": functions, "chains.csv": chains}


def main():
    files = {f"extract/{k}": ("\n".join(v) + "\n").encode() for k, v in tables().items()}
    sums = "".join(f"{hashlib.sha256(d).hexdigest()}  {k}\n" for k, d in sorted(files.items()))
    if "--check" in sys.argv[1:]:
        same = open(SUMS, encoding="utf-8").read() == sums
        for k, d in files.items():
            same = same and open(os.path.join(HERE, k), "rb").read() == d
        print("The extract is as the script writes it." if same else "The extract differs from the script.")
        return 0 if same else 1
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    for k, d in files.items():
        with open(os.path.join(HERE, k), "wb") as f:
            f.write(d)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(sums)
    print(", ".join(files))
    return 0


if __name__ == "__main__":
    sys.exit(main())
