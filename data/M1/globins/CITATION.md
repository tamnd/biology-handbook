# How to cite the data

Biology 3.0, data set `M1/globins`: 31 globin chains, the comparison of ten human chains, the genes of the human globins on two chromosomes, and a tree of seven human chains, made on 2026-12-29. Cite the sources below. The key is the name of the file in `refs/`.

| Key | What was read | Rows |
| --- | --- | --- |
| uniprotm1ch16 | 31 entries of UniProtKB, release 2026_04 | 31 in sequences.csv |
| kumar2022 | time of the last common ancestor of people and eight other vertebrates, with its interval | 8 in times.csv |
| ensemblm1ch16 | start and end of ten genes and three pseudogenes on the human genome GRCh38 | 13 in genes.csv |

The methods are those of needleman1970 (alignment), henikoff1992 (score table), saitou1987 (tree) and felsenstein1985bootstrap (support). The files identities.csv, shuffles.csv and globin-tree.nwk were computed by this repository.
