# Marine genera of twelve periods, and how often each was found

This data set tells how many genera of marine animals the Paleobiology Database holds for each period from the Cambrian to the Quaternary, and how many of them were found once, twice, three times and so on. A second table has the genera that enter each stage and those that end in it. The Paleobiology Database is an open archive of fossil finds, typed in by scientists from published papers. The data are for Volume E4, Chapter 16: the data lab `lab:e4-16-count-the-genera`, the figures of the curve and of the losses, and several exercises.

Date of the query: 2026-12-28. The numbers change, because people add finds and correct names. A new run gives other numbers, so the text says the date.

## What was asked

- All animals (`base_name=Animalia`), marine rocks (`envtype=marine`), body fossils and no trace fossils (`pres=regular`).
- For each period the service `occs/taxa` with `rank=genus` and `taxon_status=accepted`: the accepted genera, each with its finds in the period. A find with a wide date counts for the period that holds the larger part of its range (`timerule=major`, the default of the service).
- For the stages the service `occs/diversity` with `count=genera` and `time_reso=age`.

A *find* is one genus in one collection, an "occurrence" of the database. A hundred shells of one genus in one collection are one find.

## Files

| File | Rows | Columns |
| --- | --- | --- |
| `extract/found-times.csv` | one for each period and number of finds | `period`; `finds_of_a_genus`, how often; `genera`, how many genera were found so often in the period |
| `extract/periods.csv` | 12, the oldest first | `period`; `start_ma`, `end_ma`, million years ago, from the time chart v2026/06; `genera`; `finds`; `found_once` and `found_twice`, genera; `most_found`, the genus with most finds, and `most_found_finds`; `genera_in_1000` to `genera_in_40000`, the mean number of genera in equal samples of so many finds |
| `extract/stages.csv` | 98, the oldest first | `stage`; `start_ma`, `end_ma`, the dates of the database; `first_here`, genera found for the first time in this stage and again later; `last_here`, genera that came in from an earlier stage and are not found later; `only_here`, genera of this stage and no other; `range_through`, genera found before and after it; `found`; `finds` |

## How the equal samples are made

The number is the sum over all genera of 1 - (1 - k/N)^n. Here k is the number of finds of the genus, N all finds of the period, and n the size of the sample. This is the mean number of genera when a find is drawn n times with the same chance and put back. The chapter proves the formula. No random numbers are used, so a new run on the same extract gives the same values.

## Main result

`python3 -I fetch.py --summary` prints these numbers from the extract, with no network.

- The raw count of genera is 3,127 in the Cambrian and 6,515 in the Neogene, 2.1 times as many. In equal samples of 10,000 finds it is 1,862 and 2,422, 1.3 times as many.
- The highest share of genera lost in a stage since the start of the Ordovician is 49.4 percent, in the Changhsingian at the end of the Permian. The middle value of the 87 stages that at least 100 genera enter is 10.7 percent, without the last stage of the Pleistocene.

## Limits

- **A period is not a unit of time.** The Cretaceous lasts 77 million years and the Quaternary 2.6. A long period collects genera that did not live at the same time.
- **Finds follow people.** Europe and North America have many collections, and other parts of the world have few.
- **Equal numbers of finds are not equal pieces of the world.** Finds of one period may come from many seas and those of another from a few.
- **Equal samples miss more where the genera are uneven.** When a few genera take most of the finds, a sample of the same size shows fewer genera.
- **A stage is not an event.** The loss of a stage is spread over its whole length, and the last find lies before the last animal.
- **Edges.** Genera that end in the last stage cannot be told from genera that live on, so the table shows 100 percent for the Late Pleistocene. This is not a loss.
- **Names can be wrong.** We did not check a name.

## Get the data again

```sh
mkdir /tmp/marine-genera
python3 -I data/E4/marine-genera/fetch.py /tmp/marine-genera
```

The script makes 13 requests, one at a time, with a pause of 3 seconds before each. The answers together are about 6 MB.
