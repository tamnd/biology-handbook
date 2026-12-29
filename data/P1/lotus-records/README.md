# Records of one plant in Viet Nam: the lotus

This data set tells how many records of the sacred lotus, *Nelumbo nucifera*, GBIF holds for Viet Nam, by year, by month, by province and by data set. GBIF is an open archive that joins the records of museums, projects and people who watch plants and animals. The data are for the data lab of P1, Chapter 16 (`lab:p1-16-records-of-a-plant`).

Date of the query: 2026-12-29. The numbers change each day, because people send new records. A new run gives other numbers, so the text says the date.

## What was asked

The filters are `country=VN` and `taxonKey=2882449`, the lotus in the taxonomy of GBIF. For comparison we asked for all plants (`taxonKey=6`) in each province. Each request goes to the open occurrence search with `limit=0`, so the answer is a count and holds no record. One request reads records: for the 205 records of the archive of DNA sequences we read the remarks, because only they give the name of the sample behind each sequence.

The provinces are the 63 regions of the table of regions that GBIF uses, with the borders before 1 July 2025. A record counts for a province only when it has a position on the map.

## Files

| File | Rows | Columns |
| --- | --- | --- |
| `extract/years.csv` | one for each year from 1908 to 2026, and one for records with no year | `year`; `records`, all records of the lotus; `inaturalist`, of these the ones from iNaturalist; `insdc_sequences`, the ones from the archives of DNA sequences; `others` |
| `extract/months.csv` | one for each month, and one for records with no month | `month`, 1 to 12; the same four columns |
| `extract/provinces.csv` | one for each of the 63 provinces | `gadm_id`; `name`; `lotus`, records of the lotus; `all_plants`, records of all plants; `all_plants_inaturalist`, records of all plants from iNaturalist |
| `extract/kinds-of-record.csv` | one for each kind of record | `kind`; `records`; `records_with_position` |
| `extract/datasets.csv` | one for each of the 12 data sets behind the records | `dataset_key`, `title`, `doi`, `licence`, `records`, `records_with_position` |
| `extract/people.csv` | Viet Nam, and the province with the most records | `place`; `inaturalist_records`; `people`, the number of different people who sent them; `most_records_of_one_person`. No name of a person is kept |
| `extract/sequences.csv` | one for each date and place of the DNA sequences, and one for all | `date`, `place`, `records`, `records_with_a_sample_name`, `samples`, the number of different sample names |

All columns of numbers are counts and have no unit. A dash in a title is written as a hyphen.

## Main result

- There are 483 records from 12 data sets. Two data sets hold 450 of them: iNaturalist 245 and the archives of DNA sequences 205.
- June has 230 records, nearly half of all. Of these, 202 are DNA sequences with the date 20 June in 2017 or 2018. They carry the names of only 44 samples, and all names begin with "Hue". Without the sequences, June has 28 records, July 31 and August 34.
- 2017 has 161 records, more than each other year. Of these, 153 are DNA sequences.
- 269 records have a province. They lie in 33 of the 63 provinces. Ninh Bình has 60, Hồ Chí Minh City 52, and Đồng Tháp 9.
- iNaturalist has 245 records of the lotus from 186 people, and no person sent more than 7. In Ninh Bình 46 people sent 57 records.
- 30 provinces have no record of the lotus with a position. Each of them has records of other plants, from 38 in Hưng Yên to 6,839 in Lào Cai.

`python3 -I fetch.py --summary` prints these numbers from the extract, with no network.

## Limits

- **Records follow people, and not plants.** The lotus grows in ponds and fields all over the plains. A province with no record has no record; this does not show that it has no lotus.
- **A record is not a plant.** Up to seven sequences come from one sample. A pond on a famous path can give a record to each visitor.
- **A lotus is a crop.** The records do not tell which plants were planted. Many collectors leave out planted plants.
- **The month tells when people looked.** A leaf, a fruit or a photograph of a dry pond gives a record too.
- **Names can be wrong.** We did not check a name.

## Get the data again

```sh
mkdir /tmp/lotus-records
python3 -I data/P1/lotus-records/fetch.py /tmp/lotus-records
```

The script makes about 30 requests, one at a time, with a pause of 2 seconds before each. It keeps each answer in the folder and stops when the server refuses a request.
