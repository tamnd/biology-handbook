# Genera of the old seas

This data set tells how many genera of marine animals the Paleobiology Database holds for each stage from the Cambrian to the Carboniferous, and how many of twelve groups it holds for each epoch from the Cambrian to the Devonian. The Paleobiology Database is an open archive of fossil finds, typed in by scientists from published papers. The data are for Volume E4, Chapter 8: its figures of the genera and of the loss rate, the table of Section 6 and two exercises.

Date of the query: 2026-12-28. The numbers change, because people add finds and correct names. A new run gives other numbers, so the text says the date.

## What was asked

- The diversity service, `https://paleobiodb.org/data1.2/occs/diversity.csv`, with `count=genera`, `pres=regular` (body fossils, no trace fossils), `envtype=marine`.
- By stage: `base_name=Metazoa`, `interval=Cambrian,Carboniferous`, `time_reso=stage`.
- By epoch: twelve groups, `interval=Cambrian,Devonian`, `time_reso=epoch`.

## Files

| File | Rows | Columns |
| --- | --- | --- |
| `extract/stages.csv` | 38, one for each stage, the oldest first | `stage`; `start_ma`, `end_ma`, million years ago; `first_here`, genera found for the first time in this stage and again later; `last_here`, genera that came in from an earlier stage and are not found later; `only_here`, genera of this stage and no other; `range_through`, genera found before and after it; `found`, genera with a find in the stage; `occurrences`, finds behind the counts |
| `extract/epochs.csv` | one for each group and epoch with a find | `group`, `epoch`, `start_ma`, `end_ma`, `found`, `occurrences` |

The four columns `first_here`, `last_here`, `only_here` and `range_through` are the columns X_Ft, X_bL, X_FL and X_bt of the service. They follow the scheme of Foote.

## How the chapter uses it

The genera that enter a stage are `last_here` plus `range_through`. The share lost is `last_here` divided by that sum. Divided by the length of the stage it gives percent per million years. Genera of one single stage (`only_here`) are left out, because their number grows with the length of the stage and with one rich place.

`python3 -I fetch.py --summary` prints these numbers, with no network.

## Limits

- **Finds are not animals.** An epoch with more limestone at the surface, or with more workers near it, gives more genera.
- **The last find is not the last animal.** Gaps in the finds move some losses to an earlier stage. Coarse dates of a find have the same effect.
- **The edges are empty by the way of asking.** Genera that enter the first stage or leave the last stage cannot be seen, so the last stage of the file shows a loss of 100 percent. It is not a loss.
- **The Pridoli has no stages,** so the table by stage goes from the Ludfordian to the Lochkovian and the Ludfordian looks too heavy.
- **The dates of the stages are those of the database** on the day of the query. They differ a little from the ages of a newer dating of the last stage of the Ordovician.
- **We did not check a name.** A genus that was split or joined later is counted as the database has it.

## Get the data again

```sh
mkdir /tmp/ordovician-genera
python3 -I data/E4/ordovician-genera/fetch.py /tmp/ordovician-genera
```

The script makes 13 requests, one at a time, with a pause of 2 seconds before each.
