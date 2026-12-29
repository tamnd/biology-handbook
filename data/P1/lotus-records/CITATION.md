# How to cite the data

Biology 3.0, data set `P1/lotus-records`, counts of records of the lotus in Viet Nam, made on 2026-12-29 with `fetch.py` from the occurrence search of GBIF.

In the text or under a figure:

> GBIF.org (29 December 2026), occurrence search with the API, `country=VN`, `taxonKey=2882449`, https://www.gbif.org/occurrence/search?taxon_key=2882449&country=VN. Counts of 483 records from 12 data sets.

There is no DOI for this query. GBIF gives a DOI to a download, and a download needs an account, so we did not make one. An author with an account can register a "derived dataset" with GBIF from the columns `dataset_key` and `records` of `extract/datasets.csv`, and then cite the DOI of it.

The 12 data sets, with their DOIs, are in `extract/datasets.csv`. These four give 472 of the 483 records:

| Data set | DOI | Licence | Records |
| --- | --- | --- | --- |
| iNaturalist Research-grade Observations | 10.15468/ab3s5x | CC BY-NC 4.0 | 245 |
| INSDC Sequences | 10.15468/sbmztx | CC BY 4.0 | 205 |
| Pl@ntNet automatically identified occurrences | 10.15468/mma2ec | CC BY 4.0 | 13 |
| Pl@ntNet observations | 10.15468/gtebaa | CC BY 4.0 | 9 |

The text of the handbook cites the query as `gbiflotus2026` in `refs/`.
