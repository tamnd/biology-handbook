"""Write the extract of the data lab "Which tissue is it?" of G2, Chapter 11, and check it.

The numbers are median counts of messages in human tissues from the GTEx Portal, release V8 [@gtex2020]. The unit is TPM, transcripts per
million: of one million messages of the sample, so many come from this gene. They were read on 2026-12-29 from the open interface

  https://gtexportal.org/api/v2/expression/medianGeneExpression?datasetId=gtex_v8&gencodeId=...

Later releases of GTEx exist, so these are not the latest numbers.

extract/medians.csv, one row for each gene
  gene       gene symbol
  gencode    gene number of Ensembl with its version in GENCODE 26
  the other columns are tissues, with the median TPM over all donors, as the portal gives it

Run: python fetch.py            reads the portal, writes extract/ and SHA256SUMS
     python fetch.py --check    checks the file of extract/ against SHA256SUMS and counts the rows; writes nothing
"""

import csv
import hashlib
import json
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "extract" / "medians.csv"
SUMS = HERE / "SHA256SUMS"
GENES = {
    "HBB": "ENSG00000244734.3", "HBA2": "ENSG00000188536.12", "ALB": "ENSG00000163631.16", "PRSS1": "ENSG00000204983.13", "INS": "ENSG00000254647.6",
    "PGC": "ENSG00000096088.16", "CKM": "ENSG00000104879.4", "KRT1": "ENSG00000167768.4", "TG": "ENSG00000042832.11", "MBP": "ENSG00000197971.14",
    "UMOD": "ENSG00000169344.15", "ACTB": "ENSG00000075624.13", "RPLP0": "ENSG00000089157.15", "KLF1": "ENSG00000105610.4", "GATA1": "ENSG00000102145.13"}
TISSUES = {"blood": "Whole_Blood", "liver": "Liver", "pancreas": "Pancreas", "stomach": "Stomach", "muscle": "Muscle_Skeletal", "skin": "Skin_Sun_Exposed_Lower_leg",
           "thyroid": "Thyroid", "brain_cortex": "Brain_Cortex", "kidney_cortex": "Kidney_Cortex"}
URL = "https://gtexportal.org/api/v2/expression/medianGeneExpression?datasetId=gtex_v8&itemsPerPage=2000"


def main():
    if "--check" in sys.argv[1:]:
        data = OUT.read_bytes()
        good = SUMS.read_text(encoding="utf-8").split()[0] == hashlib.sha256(data).hexdigest() and data.count(b"\n") - 1 == len(GENES)
        print(f"The extract has its checksum and {len(GENES)} rows." if good else "The extract differs from the script.")
        return 0 if good else 1
    with urllib.request.urlopen(URL + "".join("&gencodeId=" + g for g in GENES.values()), timeout=60) as r:
        found = {(x["geneSymbol"], x["tissueSiteDetailId"]): x["median"] for x in json.load(r)["data"]}
    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["gene", "gencode", *TISSUES])
        for g, number in GENES.items():
            w.writerow([g, number] + [f"{found[g, t]:.6g}" for t in TISSUES.values()])
    SUMS.write_text(f"{hashlib.sha256(OUT.read_bytes()).hexdigest()}  extract/medians.csv\n", encoding="utf-8")
    print(len(GENES), "rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
