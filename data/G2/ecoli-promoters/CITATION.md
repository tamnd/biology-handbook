# How to cite the data

Biology 3.0, data set `G2/ecoli-promoters`: 53 promoters of *Escherichia coli* with their two boxes, compared with random pieces of the genome. Read on 2026-12-29. The key is the name of the file in `refs/`.

| Key | What was read | Files |
| --- | --- | --- |
| harley1990 | names and sequences of 53 promoters, 57 bases each | `promoters.csv`, `columns.csv` |
| harley1987 | the paper behind the table (abstract) | none |
| blattner1997 | the genome of K-12 MG1655, in its later version U00096.3 | `random-pieces.csv`, `scores.csv`, `lpp.fa` |

The boxes, the counts of agreeing bases, and the places in the genome were computed by this repository with one rule, which stands in `fetch.py`.
