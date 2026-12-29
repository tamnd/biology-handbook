# The deep sea as a thermometer: 66 million years

This data set holds two short tables from the climate curve of Westerhold and co-workers (Science, 2020), called CENOGRID. The curve joins measurements on the shells of foraminifera that lived on the floor of the deep sea. The number is the oxygen isotope value of the shells, written δ18O, in per mil against the standard PDB. The figure `fig:e4-15-climate-curve` of E4, Chapter 15 is drawn from it.

A higher value means colder deep water, more ice on land, or both. The table holds measured values and no temperatures.

## Files

| File | Rows | Columns |
| --- | --- | --- |
| `extract/sixty-six-million-years.csv` | one for each 0.1 million years with a value | `age_ma`, the middle of the bin in millions of years ago; `d18o_mean`, the mean of the binned values, in per mil; `d18o_smooth`, the mean of the long-term smooth curve of the source, in per mil; `values`, how many values of the source are in the bin |
| `extract/last-million-years.csv` | one for each 2,000 years | `age_ka`, thousands of years ago; `d18o_smooth`, the short smooth curve of the source (10 points), in per mil |

The source has one row for each 2,000 to 5,000 years, 17,186 rows with a value of oxygen. The first table takes means over 0.1 million years. Nothing else was changed.

## Main result

`python3 -I fetch.py --summary` prints these numbers from the extract, with no network.

| Time, million years ago | Mean δ18O, per mil |
| --- | --- |
| 49 to 51 | -0.42 |
| 34.5 to 35.5 | 1.46 |
| 32 to 33 | 2.24 |
| 14.5 to 16 | 2.06 |
| 0 to 1 | 4.45 |

In the last 800,000 years the curve has cold peaks about 100,000 years apart: near 16, 138, 254, 362, 428, 536, 632, 748 and 800 thousand years ago.

## Limits

- **Two causes in one number.** Cold water and ice on land both raise the value. Before there was much ice on land, the value is close to a thermometer of the deep water. Since the ice of Antarctica it is not.
- **The deep sea is not the air of a place.** The curve says nothing of the weather of one forest.
- **The ages rest on a model.** The authors fitted the layers to the changes of the orbit of the Earth.
- **A bin hides what is short.** The warm time at the start of the Eocene lasted less than 0.2 million years and is one low bin or two in the table.

## Get the data again

```sh
mkdir /tmp/deep-sea
python3 -I data/E4/deep-sea-thermometer/fetch.py /tmp/deep-sea
```

The script asks for one file of 2.3 MB.
