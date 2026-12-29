# Ticks on great tits

This data set tells how many ticks sat on each of 810 great tits (*Parus major*) that a team caught in nest box plots in southern Germany in the spring of 2017, 2018 and 2019. The counts are for the section on uneven numbers of guests in L1, Chapter 10, and for its data lab (`lab:l1-10-ticks-on-tits`).

Source: Rollins and others, record 10.5061/dryad.v41ns1rtz, file `TickData_072019.csv`, version of 2020-12-16, downloaded on 2026-12-29. The sha256 of the raw file is `832f0fcf575363f0cee594c26bd8946bb080c5229a379623941df02bf7fb4f7d`. The raw file stays outside the repository, and `fetch.py` gets it again.

## Files

| File | Rows | Columns |
| --- | --- | --- |
| `extract/ticks-per-bird.csv` | one for each bird in each year, 810 rows | `year`; `sex`, empty where the source gives none; `ticks`, the number of ticks that the team counted on the bird |
| `extract/birds-by-ticks.csv` | one for each number of ticks in each year | `year`; `ticks`; `birds`, how many birds had this number |

What the script leaves out: rows with no bird, birds with no count, and the second catch of a bird in the same year. It does not copy the ring numbers, the boxes, the dates or the body measures.

## Main numbers

| Year | Birds | Ticks | Mean | Variance | Birds with none | Most on one bird | Share of the ticks on the fifth of the birds with most |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2017 | 162 | 545 | 3.36 | 33.4 | 39 | 59 | 65 % |
| 2018 | 283 | 1,746 | 6.17 | 130.7 | 102 | 72 | 80 % |
| 2019 | 365 | 681 | 1.87 | 7.5 | 145 | 18 | 65 % |

`python3 -I fetch.py --summary` prints these numbers from the extract, with no network.

## Limits

- A count is what a person saw on a live bird in the hand. Small ticks under the feathers can be missed.
- The birds were breeding adults at nest boxes. They do not stand for all great tits.
- A bird that was caught in two years has a row in each year.
- The season is short, March to June, and ticks have their own season.
