# How to cite the data

Biology 3.0, data set `L5/records-near-home`, counts of records in two squares around two cities, and of the orange-tip butterfly in the United Kingdom by day of the year, made on 2026-12-28 with `fetch.py` from the occurrence search of GBIF.

In the text or under a figure:

> GBIF.org (28 December 2026), occurrence search with the API, https://api.gbif.org/v1/occurrence/search. Ho Chi Minh City: `decimalLatitude=10.7,10.9`, `decimalLongitude=106.6,106.8`, 40,769 records from 124 data sets. Bristol: `decimalLatitude=51.4,51.6`, `decimalLongitude=-2.7,-2.5`, 2,293,710 records from 337 data sets. Orange-tip: `country=GB`, `taxonKey=1919712`, 783,504 records from 148 data sets.

There is no DOI for this query. GBIF gives a DOI to a download, and a download needs an account, so we did not make one. An author with an account can register a "derived dataset" with GBIF from the column `dataset_key` and the counts of `extract/datasets.csv`, and then cite the DOI of it.

The 541 data sets, with their DOIs, are in `extract/datasets.csv`. These are the largest:

| Data set | DOI | Licence | Records |
| --- | --- | --- | --- |
| EOD - eBird Observation Dataset | 10.15468/aomfnb | CC BY 4.0 | Ho Chi Minh City 22,210; Bristol 322,955 |
| iNaturalist Research-grade Observations | 10.15468/ab3s5x | CC BY-NC 4.0 | Ho Chi Minh City 10,731 |
| Study of microbial diversity from sediment samples of the SaiGon-DongNai system | 10.15468/otrtgr | CC BY 4.0 | Ho Chi Minh City 5,080 |
| BRERC species records from all years at full resolution excluding Notable Species within the last 10 years | 10.15468/h1ln5p | CC BY-NC 4.0 | Bristol 957,583 |
| BRERC Notable Species records within the last 10 years | 10.15468/vntgox | CC BY-NC 4.0 | Bristol 329,072 |
| Butterfly distribution records for the UK from Butterfly Conservation, up to 2019 | 10.15468/mddxjg | CC BY-NC 4.0 | orange-tip 471,033 |
| UK Butterfly Monitoring Scheme (UKBMS) | 10.15468/gmqvmk | CC BY 4.0 | orange-tip 216,271 |

In `refs/` the query is `gbifnearhome2026`. The counts of all records of GBIF on the same day, which the chapter also gives, are `gbifall2026`; they are not in this data set.
