"""Write the extract of the data set "Changes in the human beta-globin gene" of G2, Chapter 9, and check it.

The input is the transcript ENST00000335295 (version 4) of the gene HBB in Ensembl release 116, genome GRCh38, read with the REST
service https://rest.ensembl.org on 2026-12-29: the consequence of each change (the Variant Effect Predictor of Ensembl) and the
frequencies of the 1000 Genomes Project, phase 3 (2,504 people).

extract/variants.csv   one row for each change, in the order of the gene.
  change        a short name for this table
  old_name      the name in the papers of the time. A codon number there is one lower than the number of today
  place         the place in the gene of the first base that changes. Place 1 is the first base of the message; there is no place 0
  dna           the bases before and after on the coding strand, for example A>T; "del" for lost bases
  c_name, p_name   the names of today for the coding DNA and for the protein. A p_name holds a prediction from the code
  chr11         the place of the first changed base on chromosome 11 of GRCh38 (forward strand)
  rs            the number of the change in dbSNP, as Ensembl gives it
  group         silent, missense, stop, lost bases, splice, promoter, tail signal
  AFR, AMR, EAS, EUR, SAS, ALL   the share of chromosomes with the change in the five groups of the 1000 Genomes Project and in
                all of them; empty if that project did not find the change. 0 means: found, but not in this group
extract/hba2-end.txt   the last 24 coding bases and the next 24 bases of the message of the alpha-globin gene HBA2 (ENST00000251595)

Run: python fetch.py            downloads the records, writes extract/ and SHA256SUMS
     python fetch.py --check    checks the extracts against SHA256SUMS and the changes against the gene, and writes nothing
The script needs only the Python standard library and the data set G2/beta-globin.
"""

import csv
import hashlib
import io
import json
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
GENE = os.path.join(HERE, "..", "beta-globin", "extract", "gene.fa")
SERVER = "https://rest.ensembl.org"
FILES = ["variants.csv", "hba2-end.txt"]
BEFORE, TOP = 500, 5227071
GROUPS = ["AFR", "AMR", "EAS", "EUR", "SAS", "ALL"]
HEAD = ["change", "old_name", "place", "dna", "c_name", "p_name", "chr11", "rs", "group", *GROUPS]
# change, old name, place, dna, rs, group
ROWS = [
    ("TATA box", "-29 A>G", -29, "A>G", "rs34598529", "promoter"),
    ("third base of codon 3", "codon 2 CAT>CAC", 59, "T>C", "rs713040", "silent"),
    ("haemoglobin C", "codon 6 GAG>AAG", 69, "G>A", "rs33930165", "missense"),
    ("haemoglobin S", "codon 6 GAG>GTG", 70, "A>T", "rs334", "missense"),
    ("one lost A", "codon 6 (-A)", 70, "delA", "rs63749819", "lost bases"),
    ("three lost letters", "haemoglobin Leiden", 72, "delGAG", "rs63750928", "lost bases"),
    ("two lost letters", "codon 8 (-AA)", 75, "delAA", "rs35497102", "lost bases"),
    ("stop of 1979", "codon 17 AAG>TAG", 102, "A>T", "rs33986703", "stop"),
    ("quiet change in codon 25", "codon 24 GGT>GGA", 125, "T>A", "rs33951465", "silent"),
    ("haemoglobin E", "codon 26 GAG>AAG", 129, "G>A", "rs33950507", "missense"),
    ("first base of intron 1", "IVS1-1 G>A", 143, "G>A", "rs33971440", "splice"),
    ("new end for intron 1", "IVS1-110 G>A", 252, "G>A", "rs35004220", "splice"),
    ("stop in exon 2", "codon 39 CAG>TAG", 298, "C>T", "rs11549407", "stop"),
    ("four lost letters", "codons 41/42 (-CTTT)", 306, "delCTTT", "rs80356821", "lost bases"),
    ("stop in exon 3", "codon 121 GAA>TAA", 1394, "G>T", "rs33946267", "stop"),
    ("tail signal", "AATAAA>AACAAA", 1584, "T>C", "rs33978907", "tail signal"),
]
PAIR = dict(zip("ACGT", "TGCA", strict=True))


def get(path, kind="application/json"):
    request = urllib.request.Request(SERVER + path, headers={"Accept": kind})
    with urllib.request.urlopen(request, timeout=90) as r:
        text = r.read().decode()
    return json.loads(text) if kind.endswith("json") else text.strip()


def gene():
    with open(GENE, encoding="ascii") as f:
        s = "".join(line.strip() for line in f if not line.startswith(">"))
    return lambda p, n=1: s[BEFORE + (p - 1 if p > 0 else p) :][:n]


def chromosome(p):
    return TOP - p + 1 if p > 0 else TOP - p


def coding_name(p, dna):
    if p < 0:
        return f"c.{p - 50}{dna}"
    for first, last, before in ((1, 142, 50), (273, 495, 180), (1346, 1474, 1030)):
        if first <= p <= last:
            c = p - before
            if dna.startswith("del"):
                n = len(dna) - 3
                return f"c.{c}del" if n == 1 else f"c.{c}_{c + n - 1}del"
            return f"c.{c}{dna}"
    if 143 <= p <= 207:
        return f"c.92+{p - 142}{dna}"
    if 208 <= p <= 272:
        return f"c.93-{273 - p}{dna}"
    return f"c.*{p - 1474}{dna}"


def build():
    at, rows = gene(), []
    for change, old, p, dna, rs, group in ROWS:
        before = dna[3:] if dna.startswith("del") else dna[0]
        assert at(p, len(before)) == before, change
        name = coding_name(p, dna)
        ask = f"/vep/human/hgvs/ENST00000335295.4:{name}?hgvs=1" if p > 0 else f"/vep/human/region/11:{chromosome(p)}-{chromosome(p)}:1/{PAIR[dna[2]]}"
        found = get(ask)[0]
        protein = next((t["hgvsp"].split(":")[1] for t in found["transcript_consequences"] if t["transcript_id"].startswith("ENST00000335295") and "hgvsp" in t), "")
        assert rs in {v["id"] for v in found["colocated_variants"]}, change
        record = get(f"/variation/human/{rs}?pops=1")
        new = {PAIR[dna[2]]} if ">" in dna else None
        share = {}
        for x in record["populations"]:
            name3 = x["population"].removeprefix("1000GENOMES:phase_3:")
            if name3 in GROUPS and name3 != x["population"]:
                ref = record["mappings"][0]["allele_string"].split("/")[0]
                if x["allele"] in new if new else x["allele"] != ref:
                    share[name3] = x["frequency"]
        numbers = [f"{share.get(g, 0):.4f}" for g in GROUPS] if share else [""] * 6
        rows.append((change, old, p, dna, name, protein.replace("%3D", "="), chromosome(p), rs, group, *numbers))
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(HEAD)
    w.writerows(rows)
    cdna = get("/sequence/id/ENST00000251595?type=cdna", "text/plain")
    cds = get("/sequence/id/ENST00000251595?type=cds", "text/plain")
    end = cdna.index(cds) + len(cds)
    tail = f"{cdna[end - 24 : end]}\n{cdna[end : end + 24]}\n"
    return {"variants.csv": buf.getvalue().encode("utf-8"), "hba2-end.txt": tail.encode("ascii")}


def check():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="ascii") as f:
        for line in f:
            want, name = line.split()
            with open(os.path.join(HERE, name), "rb") as g:
                if hashlib.sha256(g.read()).hexdigest() != want:
                    sys.exit(f"{name}: changed")
    at = gene()
    with open(os.path.join(HERE, "extract", "variants.csv"), encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            p, dna = int(row["place"]), row["dna"]
            before = dna[3:] if dna.startswith("del") else dna[0]
            if at(p, len(before)) != before or coding_name(p, dna) != row["c_name"] or chromosome(p) != int(row["chr11"]):
                sys.exit(f"{row['change']}: does not agree with the gene")
    print("all extracts agree with SHA256SUMS, and the changes agree with the gene")


def main():
    if sys.argv[1:] == ["--check"]:
        return check()
    if len(sys.argv) != 1:
        sys.exit(__doc__)
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    done = build()
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="ascii") as f:
        for name in FILES:
            with open(os.path.join(HERE, "extract", name), "wb") as g:
                g.write(done[name])
            f.write(f"{hashlib.sha256(done[name]).hexdigest()}  extract/{name}\n")


if __name__ == "__main__":
    main()
