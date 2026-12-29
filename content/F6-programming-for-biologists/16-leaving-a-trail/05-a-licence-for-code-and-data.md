---
title: A licence for code and data
---

A bird in the park belongs to nobody. A table of sightings has makers, who got up early, wrote things down and gave their work to a collection. Under which conditions may you use it?

The answer stands in a licence: a short text in which the maker of a work says what everybody else may do with it, without asking first. You usually find it on the page of the data or in a file named `LICENSE`.

This section explains what the makers of the licences say about them. It is no advice about the law of your country.

## What the common licences ask

| Licence | You may | You must |
| --- | --- | --- |
| CC0 | use it for everything | nothing by the licence; a citation is good practice |
| CC BY | copy, change and share it, also for money | give credit, link to the licence, say what you changed |
| CC BY-NC | the same, but not mainly for money | the same as CC BY |
| none is given | read it and learn from it | ask before you copy, change or share it |

The first three are licences of Creative Commons [@cclicences; @ccbydeed; @ccbync]. A work without a licence is not free for all. In general nobody else may copy it, change it or pass it on, and this holds for a program on a public page too [@nolicense2026].

## The licences of the sparrows

One collection can hold works under several licences. Each data set that came to GBIF with tree sparrows from Viet Nam brings its own, and in one of them each person chooses a licence for their own records [@inaturalistlicences]. So a program should count them. The file `datasets.csv` has one row for each data set and licence, with the number of records. A map does the counting, as in @sec:could-a-stranger-run-it, and this function makes a line of credit for each source:

```go file=examples/F6/c16licences/main.go region=credit
// credit writes the line that CC BY asks for.
func credit(s source) string {
    return fmt.Sprintf("https://doi.org/%s, %s, %d records",
        s.doi, s.licence, s.records)
}
```

```text file=examples/F6/c16licences/session.txt region=run
$ go run . datasets.csv
CC BY 4.0      1263
CC BY-NC 4.0     81
https://doi.org/10.15468/aomfnb, CC BY 4.0, 1241 records
https://doi.org/10.15468/ab3s5x, CC BY 4.0, 13 records
https://doi.org/10.15468/6kud7x, CC BY 4.0, 9 records
```

@fig:f6-16-licence-field shows the sum. We want a project that everybody may use, also for a book that is sold, so we kept the 1,263 records under CC BY and left out the 81 under CC BY-NC. We say so, because someone who counts again at GBIF will find 1,344.

::: figure fig:f6-16-licence-field {fig=f6-16-licence-field width=1 alt="A field of 1,344 small squares, one for each record of a tree sparrow. The first 1,263 are light and stand for CC BY. The last 81 are dark and stand for CC BY-NC. A tree sparrow stands on the field."}
Each square is one record of a tree sparrow in Viet Nam in 2023. The colour is the licence that the record came with [@gbifsparrow2026].
:::

The table holds sightings by real people, and we took their names and the exact places out of our copy. No licence asks for that. It is a question of care for people and for birds.

## A licence for your own work

A folder that you give away needs its own answer, or a stranger may not use it. Two files are enough.

- `LICENSE.txt` for the program. We chose the MIT licence: everybody may use, change and pass on the program, as long as the text of the licence and your name stay with it [@mitlicence2026]. Creative Commons itself advises against its licences for programs [@ccfaq2026].
- `CREDIT.txt` for the data. It names the sources with their addresses, the licence and what we changed. You cannot give the data a freer licence than the one they came with.

::: check chk:f6-16-may-i
A school sells a printed calendar with a drawing of the twelve bars of this chapter, and another page with a sound of a tree sparrow that came under CC BY-NC. What does each page need?
:::

::: lab lab:f6-16-sparrow-licences (Whose sparrows are these?) {kind=data data=sparrow-records hazard=0 minutes=60 people=none}
*Question.* How many records of the tree sparrow may you use for a poster that is sold, and whom must you thank?

*Your prediction.* The table `records.csv` has rows from three data sets. Write down which share you expect from the largest of them: a third, a half or nearly all.

::: safety
There is no hazard in this activity beyond a screen and a keyboard. Do not try to find out who made a record: the names were left out on purpose.
:::

*You need.* A computer with Go, the program `c16licences` of this chapter, the files `records.csv` and `datasets.csv` from the folder `data/F6/sparrow-records/extract` of this handbook, and paper.

*Steps.*

1. Run the program on `datasets.csv` and compare the output with the text above.
2. Write a function that counts the rows of `records.csv` by the column `licence`. Do the same with the column `dataset`.
3. Compare your counts with the column `records` of `datasets.csv`. They must agree.
4. Fill in the table, and give a verdict for each source: may its records go on a poster that is sold?
5. Write the credit for the poster: names and addresses of the data sets, the licence with its address, and what you changed.

| Data set | Licence | Records in `datasets.csv` | Rows in `records.csv` | On the poster? |
| --- | --- | --- | --- | --- |
| eBird | `CC BY 4.0` | | | |
| iNaturalist | `CC BY 4.0` | | | |
| iNaturalist | `CC BY-NC 4.0` | | | |
| Birda | `CC BY 4.0` | | | |
| Observation.org | `CC BY-NC 4.0` | | | |
| Xeno-canto | `CC BY-NC 4.0` | | | |

*Analysis.* Which share comes from the largest data set? What would happen to the picture of the months if this data set had a licence without commercial use?

*What could be wrong.* A licence can change later for new versions of a data set, and the search gives other numbers on another day. So the credit needs the date of the search.

*Cleaning.* Keep your program with its credit in one folder. Delete copies of the table that you do not need.

*Next.* Look for the licence of a data set that you used in another course.
:::
