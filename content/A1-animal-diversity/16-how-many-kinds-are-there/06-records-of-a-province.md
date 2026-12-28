---
title: The records of a province
---

Lâm Đồng lies in the south of the central highlands of Viet Nam. It has pine woods at 1,500 metres, rainforest, tea gardens, lakes and streams. An open archive, GBIF, joins the records that museums, projects and watchers of nature send in. One record says: this kind of animal, at this place, on this day. On 28 December 2026 the archive had 148,919 animal records from the province, with 1,820 species [@gbiflamdong2026].

What lives there most? Look at the pile and you would say: birds. They have 140,595 records, 94 of every 100. Mammals have 1,889. Molluscs have 75, roundworms have one, and sponges have none.

You know by now that this cannot be a picture of the animals. So what is it a picture of?

## Two bars

@fig:a1-16-province sets two shares side by side. The upper bar shares out the records, and the lower bar shares out the species that the records name.

::: figure fig:a1-16-province {fig=a1-16-province width=1 alt="Two horizontal bars, each 100 percent long. The upper bar, records: 148,919: birds 94.4, other chordates 3.2, arthropods 2.3 and all others 0.1 percent. The lower bar, species: 1,820: birds 26.4, other chordates 18.0, arthropods 53.0 and all others 2.7 percent. Lines join the end of the bird part in the upper bar with the end of the bird part in the lower bar. Each part has its own pattern."}
Animal records of Lâm Đồng in GBIF on 28 December 2026, by records and by species. The province has its border from before 2025. Birds hold nearly the whole upper bar and about a quarter of the lower one. Source: [@gbiflamdong2026], counts of 148,919 records from 154 data sets.
:::

Birds are 480 of the 1,820 species, about a quarter. Arthropods have 2.3 percent of the records and more than half of the species. Even this second bar leans towards birds, for among the named species of the world birds are fewer than one in a hundred.

::: example ex:a1-16-records-for-each (How often was each kind seen?)
*A bird species.* $140595 / 480 = 293$ records on average.

*An arthropod species.* $3491 / 964 = 3.6$ records on average.

*What it means.* With 293 records for each kind, few kinds of birds are missing from the list. With about four for each kind, many arthropods were seen once only. From the last section you know what that says about the kinds with no record.
:::

## Who holds the pen?

The archive names the data set behind each record. One of them, eBird, holds 131,780 of the 148,919 records, which is 88 percent. It is a project in which bird watchers enter their lists on a telephone. In all, 97 percent of the records are sightings by people, and 2 percent are specimens in collections.

Bird watchers go where birds are easy to see, on the days when they are free, and they write down birds. They do not lie. But nobody has asked them about roundworms. This is a [[sampling-bias>]]: the way in which a sample was taken favours some answers.

::: example ex:a1-16-more-birds-or-more-people (56 times as many birds?)
In 2003 the province had 637 bird records, and in 2025 it had 35,777.

*The ratio.* $35777 / 637 = 56$.

*Two readings.* Either there were 56 times as many birds, or there were more people with lists. A forest cannot feed 56 times as many birds after 22 years.

*A test.* Compare within the lists. In which share of all lists of a year does one species occur? This share does not grow when more people write lists. A real rise of the bird would show in it.
:::

## The empty rows

The archive has eight phyla with a record from the province. The Catalogue of Life knows 34 [@col2026]. What about the other 26? "No record" can mean four things.

1. *The animal cannot live there.* The province in its old borders has no coast. Starfish, comb jellies and lamp shells live in the sea only.
2. *It lives there, and nobody looked.* Wheel animals live in ponds, wet moss and gutters all over the world. Many a lake has freshwater sponges.
3. *Somebody looked and found it, but sent no record.* It may stand in a paper or in a drawer.
4. *Somebody looked with care and did not find it.* Only this tells about the animal, and the archive does not mark it.

Here is the lesson of the table: a missing record is not a record of a missing animal. Seven records of water bears are probably the work of a person who once looked into moss.

::: lab lab:a1-16-records-of-a-province (Records of a province) {kind=data data=province-records minutes=60}
*Question.* Which part of the table tells about the animals of Lâm Đồng, and which part about the people who watch them?

*Your prediction.* The table has a row for each phylum with a record. Write down before you open it: which phylum has the most records, which has the most species, and in which has each species been seen most often?

*Work.* You need the folder `data/A1/province-records/extract/` of this handbook and a table program, or paper and a calculator. No account and no network are needed.

1. Open `phyla.csv`. For each phylum divide the records by the species. Order the phyla by this number.
2. Work out the share of each phylum in the records and in the species. Draw two bars as in the figure above.
3. Open `chordate-classes.csv` and do the same for birds, mammals, amphibians, and the scaled reptiles, Squamata.
4. Open `years.csv`. Draw the records of birds and of insects from 2000 to 2025, with one dot for each year. Mark the years in which something other than the animals must have changed.
5. Open `kinds-of-record.csv` and `datasets.csv`. Which share comes from people who watch, and which from collections? Which share comes from the largest data set?
6. Take the table of the named species of the world in @sec:counting-the-names. It names nine phyla. Mark those with no record in the province. For each say which of the four meanings of "no record" you think is right, and how you would find out.

*What you should see.*

| Group | Records | Species | Records for each species |
| --- | --- | --- | --- |
| Birds | 140,595 | 480 | 293 |
| Mammals | 1,889 | 117 | 16 |
| Amphibians | 974 | 67 | 15 |
| Scaled reptiles | 1,041 | 102 | 10 |
| Arthropods | 3,491 | 964 | 3.6 |
| Molluscs | 75 | 31 | 2.4 |

*What could be wrong.* The province had other borders before 2025, and the data use the old ones. Records with no species name are in the first column and not in the second. One bird on a famous path may have a hundred records. Names can be wrong, and an animal in a cage can have a record. The records of 2026 are few because many had not arrived.

*Next.* You have ten free days and one friend. What would you do in the province so that the table tells more about its animals? Which group do you take, and where do you look?
:::

The archive changes each day. A search on its website today gives other numbers than these, so write the date beside each count. We say it like this: GBIF.org (28 December 2026), occurrence search with the API, region `VNM.37_1`, animals, counts of 148,919 records from 154 data sets.

::: check chk:a1-16-one-roundworm
The province has one record of a roundworm and 47 records of crocodiles. Which of the two groups has more animals there, and what do the two numbers tell?
:::

::: check chk:a1-16-better-watchers
Suppose the bird watchers send twice as many lists next year. What happens to the share of insects in the records? What has happened to the insects?
:::

One province is a small piece of land. How does the number of kinds change when the piece grows from a tree to the whole Earth?
