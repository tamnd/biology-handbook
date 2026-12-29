# How to cite the data

Home Office (2026). Annual statistics of scientific procedures on living animals, Great Britain 2025. Data tables. Published on 9 July 2026, updated on 27 August 2026. https://www.gov.uk/government/statistics/scientific-procedures-on-living-animals-great-britain-2025

Biology 3.0, data set `F11/animals-by-year`, an extract made with `fetch.py` on 2026-12-29. The key is the name of the file in `refs/`.

| File | What it holds | Rows |
| --- | --- | --- |
| `extract/species.csv` | procedures by group of species, experiments and breeding apart, 2014 to 2025 | 72 |
| `extract/severity.csv` | procedures by kind and level of severity, 2014 to 2025 | 120 |
| `extract/purpose.csv` | experiments by purpose | 84 |
| `extract/rabbit-eye-tests.csv` | tests of eye irritation in rabbits, 2014 to 2025 | 12 |

Key: homeoffice2026animals.

What to know before you use the numbers: a procedure is not an animal, since an animal that is used again is counted again. In 2014 the way of counting changed. The severity of breeding before 2017 cannot be compared with later years. The low count of 2020 is due in part to the pandemic.
