# The lives of mammals

This data set gives five numbers of the life of 592 species of mammals: the adult mass, the age at which females mature, the number of young in a litter, the number of litters in a year, and the longest life on record. It is an extract of AnAge, build 15, the open database of animal ageing and longevity. The data are for Volume L1, Chapter 5, its figures of fast and slow lives and of old bats, and its data lab (`lab:l1-05-fast-or-slow`).

Date of the download: 2026-12-28. Date of the build: 3 July 2023.

## What was kept

AnAge build 15 has 4,645 species, and 1,349 of them are mammals. The script keeps a mammal when all five numbers are there and above 0, and when AnAge calls the quality of the entry "acceptable" or "high". This leaves 592 species in 23 orders. No value was changed.

## Files

| File | Rows | Columns |
| --- | --- | --- |
| `extract/mammals.csv` | 592, one for each species | `order`, `species`, `common_name`; `adult_mass_g`, grams; `female_maturity_d`, days; `litter_size`, young; `litters_per_year`; `longest_life_yr`, years; `origin`, whether the longest life was in the wild or in captivity; `sample_size` and `quality`, words of AnAge |

The number of young in a year is `litter_size` times `litters_per_year`.

## Main result

| Group | Species | Age at maturity | Young in a year | Longest life |
| --- | --- | --- | --- | --- |
| mature before 1 year | 242 | 183 d | 7.5 | 8.7 yr |
| mature from 1 year to under 3 years | 220 | 548 d | 1.3 | 21.8 yr |
| mature at 3 years or later | 130 | 1,486 d | 0.5 | 37.5 yr |

The three last columns are medians, the values in the middle of each group. Between the logarithms of the age at maturity and of the young in a year the correlation is -0.82. After the part that follows from the mass is taken out of both, it is -0.69. The mean bat has a record 2.02 times as long as the straight line through all species gives for its mass.

`python3 -I fetch.py --summary` prints these numbers, with no network.

## Limits

- **A longest life is a record and not a mean.** It grows with the number of animals that people watched and with the years of watching. A species that few people studied has a record that is too low.
- **Many records come from zoos.** The column `origin` says which.
- **Related species are alike.** 592 species are not 592 independent tests. A study of causes must use the family tree.
- **The kept species are not a random sample.** Large mammals and zoo animals are there more often than small ones of the tropics.
- **One number for one species.** Age at maturity and litter size differ between populations and years.

## Get the data again

```sh
mkdir /tmp/mammal-lives
python3 -I data/L1/mammal-lives/fetch.py /tmp/mammal-lives
```

The script makes one request, for `dataset.zip` (about 0.2 MB).
