# How to cite the data

Biology 3.0, data set `B1/ecoli-genome`, two tables made on 2026-12-29 from the record U00096.3, *Escherichia coli* strain K-12, substrain MG1655, complete genome, European Nucleotide Archive, https://www.ebi.ac.uk/ena/browser/view/U00096.3.

The first paper on this genome is F. R. Blattner and co-workers, "The complete genome sequence of *Escherichia coli* K-12", *Science* 277 (1997), 1453 to 1462, doi 10.1126/science.277.5331.1453. The first version had 4,639,221 base pairs. Version 3 has 4,641,652.

| File | Rows | What it holds |
| --- | --- | --- |
| `extract/windows.csv` | 465 | start, end, counts of G, C, A and T on the strand of the record, and the count of protein genes whose middle lies in the window |
| `extract/features.csv` | 4,439 | 4,318 protein genes, 22 genes of ribosomal RNA, 86 genes of transfer RNA, the origin of copying and 12 cryptic prophages |
