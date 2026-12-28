# Records near two homes, and the days of one butterfly

This data set tells how many records GBIF holds for one square around the centre of Ho Chi Minh City and one around the centre of Bristol, and what the records say about their year, kind, licence, evidence and error of position. It also gives the records of the orange-tip butterfly in the United Kingdom by day of the year. GBIF is an open archive that joins the records of museums, projects and people. The data are for Volume L5, Chapter 15, its figure of the end of the year and its data lab (`lab:l5-15-records-near-home`).

Date of the query: 2026-12-28. The numbers change each day, because people send new records. A new run gives other numbers, so the text says the date.

## What was asked

- **Two squares.** Each has sides of 0.2 degrees: latitude 10.7 to 10.9 and longitude 106.6 to 106.8, and latitude 51.4 to 51.6 and longitude -2.7 to -2.5. The first is about 22 by 22 km, the second about 22 by 14 km. They are squares in degrees and not the borders of the cities.
- **One butterfly.** *Anthocharis cardamines*, `taxonKey=1919712`, with `country=GB`, by month and day.

Each request goes to the open occurrence search with `limit=0`. The answer is a count and holds no record, so no place of a record is in this folder.

## Files

| File | Rows | Columns |
| --- | --- | --- |
| `extract/parts.csv` | 25, one for each value of a part of the record | `part`, `value`; `ho_chi_minh_city`, `bristol`, records |
| `extract/years.csv` | 225, one for each year with a record and one for the records with no year | `year`; `ho_chi_minh_city`, `bristol`, records |
| `extract/orange-tip-days.csv` | 379, one for each day of the year, one for each month for the records with no day, and one for those with no month | `month`, `day`, `records` |
| `extract/datasets.csv` | 541, one for each data set behind the records | `dataset_key`, `title`, `doi`, `licence`; `ho_chi_minh_city`, `bristol`, `orange_tip`, records |

All columns of numbers are counts and have no unit. The rows "error of position" count the stated coordinate uncertainty. A dash in a title is written as a hyphen.

## Main result

| | Ho Chi Minh City | Bristol |
| --- | --- | --- |
| Records | 40,769 | 2,293,710 |
| With a picture or a sound | 28 % | 4 % |
| With no stated error of position | 76 % | 17 % |
| Birds | 64 % | 50 % |
| Dated 31 December | 0.2 % | 14 % |
| From 2016 on | 32,124 | 991,928 |

- In Bristol 327,358 records have the date 31 December, and 321,961 of them are in one data set of the region (BRERC, `10.15468/h1ln5p`). If the records were spread evenly over the year, a day would have 0.27 percent of them.
- The orange-tip flies in spring. Of its 783,504 records, 1,139 stand in December, and 1,097 of these on day 31. In January 136 of 165 stand on day 1.

`python3 -I fetch.py --summary` prints the numbers of the extract, with no network. Two counts of the chapter come from more questions to the same search on the same day and are not in the extract: the 321,961 records of the BRERC data set (`datasetKey`, `month=12`, `day=31`), and the share of single data sets in the December records of the orange-tip.

## Limits

- **Records follow people.** Bristol has a centre that has collected records for a long time. Its larger number does not show that more living things are there.
- **A date can stand for less than a day.** We read the peak on 31 December as records of which only the year was known. This is our reading. The data sets do not say it in the counts.
- **One study can weigh much.** In the square of Ho Chi Minh City 5,080 records, 12 percent, come from one study of microbes in river mud.
- **No stated error is not a small error.** It means that nobody wrote one.
- **Names can be wrong.** We did not check a name or a record.

## Get the data again

```sh
mkdir /tmp/records-near-home
python3 -I data/L5/records-near-home/fetch.py /tmp/records-near-home
```

The script makes about 580 requests, one at a time, with a pause of 2 seconds before each. Most of them ask for the title and licence of one data set. It keeps each answer in the folder and stops at an error. Start it again with the same folder, and it goes on where it stopped.
