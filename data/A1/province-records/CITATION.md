# How to cite the data

Biology 3.0, data set `A1/province-records`, counts of animal records of Lâm Đồng, Viet Nam, made on 2026-12-28 with `fetch.py` from the occurrence search of GBIF.

In the text or under a figure:

> GBIF.org (28 December 2026), occurrence search with the API, `gadmGid=VNM.37_1`, `taxonKey=1`, https://www.gbif.org/occurrence/search?taxon_key=1&gadm_gid=VNM.37_1. Counts of 148,919 records from 154 data sets.

There is no DOI for this query. GBIF gives a DOI to a download, and a download needs an account, so we did not make one. An author with an account can register a "derived dataset" with GBIF from the columns `dataset_key` and `records` of `extract/datasets.csv`, and then cite the DOI of it.

The 154 data sets, with their DOIs, are in `extract/datasets.csv`. These five give 97 percent of the records:

| Data set | DOI | Licence | Records |
| --- | --- | --- | --- |
| EOD - eBird Observation Dataset | 10.15468/aomfnb | CC BY 4.0 | 131,780 |
| iNaturalist Research-grade Observations | 10.15468/ab3s5x | CC BY-NC 4.0 | 8,999 |
| Observation.org, Nature data from around the World | 10.15468/5nilie | CC BY-NC 4.0 | 2,403 |
| Xeno-canto - Bird sounds from around the world | 10.15468/qv0ksn | CC BY-NC 4.0 | 754 |
| ZFMK Ichthyology collection | 10.15468/nvuhqv | CC BY 4.0 | 679 |

The border of the province before 2025, and its change: Resolution 202/2025/QH15 of the National Assembly of Viet Nam, 12 June 2025, item 14 (https://english.luatvietnam.vn/co-cau-to-chuc/resolution-202-2025-qh15-reorganization-of-provincial-level-administrative-divisions-402728-d1.html).

There is no file for GBIF in `refs/` yet. The chapter that cites the data adds it.
