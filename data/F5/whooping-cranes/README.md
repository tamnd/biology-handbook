# Whooping cranes at Aransas, winters 1938 to 2003

The peak winter count of the flock of whooping cranes (*Grus americana*) that nests in Wood Buffalo National Park in Canada and winters at and near the Aransas National Wildlife Refuge in Texas. The numbers are typed as printed in Table 1 of the draft recovery plan of 2005 (`CITATION.md`).

- `raw/table-1.txt`: the whole Table 1 as text, with the other flocks and the notes of the report.
- `extract/aransas.csv`: one line for each winter, 66 lines. `fetch.py` makes it from the raw file.

| Column | Meaning | Unit |
| --- | --- | --- |
| `winter` | the year in which the winter begins: 1938 is the winter 1938-39 | year |
| `adults` | birds in white plumage, one year old or older | birds |
| `young` | birds hatched in the last summer | birds |
| `total` | `adults` plus `young`, added by `fetch.py` | birds |
| `adjusted` | `yes` when the report prints an adjusted number and the original count in brackets; the extract has the adjusted one | |

## What the numbers say

- 18 birds in 1938, 16 in 1941 (the fewest) and 194 in 2003.
- The mean factor of one year from 1941 to 2003 is 1.0411.
- The factor of one year lies between 0.62 and 1.33. There are 45 rises, 17 falls and 3 pairs of winters with no change.

## Limits

- The number is a peak count from the air and the ground, not an estimate with an interval. Three winters are adjusted: 1941, 1945 and 1963. The report says that some birds were not counted in 1945.
- The losses of a year in Chapter 2 are worked out: the birds of one winter minus the adults of the next. They hold for deaths only when each bird is seen in both winters.
- Between 1967 and 1996 people took eggs from the nests in Canada for other flocks, as the report says. So the young of those years are not what the birds would have raised without people.
- Later surveys use another method, distance sampling, and give an estimate with an interval. They are not in this table, and nobody may join them to it without saying so.
