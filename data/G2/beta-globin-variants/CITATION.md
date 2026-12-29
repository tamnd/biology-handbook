# How to cite the data

Biology 3.0, data set `G2/beta-globin-variants`: sixteen known changes of the human beta-globin gene *HBB*, and the end of the coding part of the human gene *HBA2* with the 25 bases after it. Read on 2026-12-29 from Ensembl release 116, genome GRCh38. The key is the name of the file in `refs/`.

| Key | What was read | Files |
| --- | --- | --- |
| ensembl2026 | places on chromosome 11, rs numbers, names c. and p., sequence of *HBA2* | `variants.csv`, `hba2-end.txt` |
| auton2015 | frequencies in five groups and in all 2,504 people (1000 Genomes, phase 3) | `variants.csv` |

The column `place` counts from the first base of the message, as the data set `G2/beta-globin` does. The columns `change`, `old_name` and `group` were written by this repository after the papers that the chapter cites. An empty frequency means that the 1000 Genomes Project gives none.
