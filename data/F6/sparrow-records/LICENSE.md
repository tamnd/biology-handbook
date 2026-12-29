# Licence of the data

Each record of GBIF has its own licence, in the column `licence` of `extract/records.csv`. The extract holds only records under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/); no record of this question was under CC0. Records under CC BY-NC 4.0 are left out, and only their number stands in `extract/datasets.csv`.

- CC BY asks for the names of the sources. `extract/datasets.csv` gives the title and the DOI of each data set, and `CITATION.md` names them.
- An agent read the licence of each record in the answer of the public interface (https://api.gbif.org/v1/occurrence/search) on the date below. See also `data/L5/records-near-home/LICENSE.md` for two pages of GBIF that a person must still read.

`fetch.py` is under the code licence of this repository (LICENSE-CODE).

licence_checked_on: 2026-12-29
