# How to cite the data

Biology 3.0, data set `G2/lin-4-and-lin-14`: eight microRNAs, two precursors, the part of the *lin-14* message behind the stop codon in *Caenorhabditis elegans*, and the 1,400 letters behind the stop codon of the same gene in *Caenorhabditis briggsae*. Read on 2026-12-29. The key is the name of the file in `refs/`.

| Key | What was read | Files |
| --- | --- | --- |
| kozomara2019 | miRBase, release 23.1, mature and hairpin sequences with their accessions | `small-rnas.csv` |
| ensembl2024 | transcript T25C12.1a.1 of *C. elegans*, genome WBcel235, and the places behind transcript CBG17326a.1 of *C. briggsae*, genome CB4 | `utr-elegans.fa`, `utr-briggsae.fa` |

The table `sites.csv`, with every UCAGG in the two files, was computed by this repository. The elements were described first by Wightman, Ha and Ruvkun in 1993 [@wightman1993].
