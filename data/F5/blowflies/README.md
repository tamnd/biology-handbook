# Blowflies in a cage, a count every second day

The number of adult sheep blowflies (*Lucilia cuprina*) in a cage of A. J. Nicholson in Australia, series I of his paper of 1957, as Ellner, Seifu and Smith gave it with their paper of 2002 (`CITATION.md`).

- `raw/NichAdults.txt`: the file of the supplement, unchanged. One count on each line, every second day.
- `extract/adults.csv`: the same counts with the day, 180 lines. `fetch.py` makes it from the raw file.

| Column | Meaning | Unit |
| --- | --- | --- |
| `day` | days since the first count of the file | day |
| `adults` | adult flies, alive | flies |

## What the numbers say

- 180 counts, from day 0 to day 358. The fewest are 60, the most are 8,921 (day 26), and the mean is 2,480.
- Nine peaks, each the largest count within 16 days on both sides: days 26, 66, 96, 144, 188, 220, 254, 288 and 334. The gaps are 40, 30, 48, 44, 32, 34, 34 and 46 days, with a mean of 38.5 days.
- The counts agree best with themselves when they are moved by 38 days (correlation 0.57), and least when they are moved by 18 to 20 days (-0.69).

## Limits

- The supplement does not say how the numbers were taken from the paper of 1957. Nicholson counted, and others read the numbers later, perhaps from a graph.
- The paper of 1957 was not open to the writer of this folder. How the flies were kept is told in the notes of the program `pomp` (its file `R/blowflies.R`), which cites the pages 163 and 164 of Nicholson: the larvae had food without limit, and the adults 0.4 grams of ground liver each day.
- It is one cage, so it has no replicate.
