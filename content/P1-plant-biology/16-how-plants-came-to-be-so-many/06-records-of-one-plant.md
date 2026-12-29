---
title: The records of one plant
---

In June the ponds below the rocks of Ninh Bình are pink. People come from the city to have their picture taken among the lotus flowers. A few send a picture of the flower to an open archive.

On 29 December 2026 the archive GBIF had 483 records of the lotus, *Nelumbo nucifera*, from Viet Nam [@gbiflotus2026]. One record says: this plant, at this place, on this day. So you can ask: when in the year is there most lotus, and where?

It answers at once. June has 230 records, nearly half of all. No other month has more than 34. The province with the most is Ninh Bình, with 60. Of the 63 provinces, in their borders before July 2025, thirty have none.

Do you believe it?

## The month of June

@fig:p1-16-lotus-months shows the twelve months. Before you explain a peak by the plant, ask who made the records.

::: figure fig:p1-16-lotus-months {fig=p1-16-lotus-months width=1 alt="A bar chart of the twelve months. The bars of eleven months are between 12 and 34 records high. The bar of June reaches 230. In June a hatched part of 202 stands for DNA sequences, and a plain part of 28 for all other records. March has 2 sequences."}
Records of the lotus from Viet Nam in GBIF by month, all years together, counted on 29 December 2026 [@gbiflotus2026]. Three records without a month are left out. Hatched: DNA sequences. Plain: all others. Source: 483 records from 12 data sets.
:::

Of the 230 records of June, 202 are DNA sequences. All 202 carry one of two dates, 20 June 2017 or 20 June 2018. They have the names of only 44 samples, and every name begins with "Hue". So a few researchers worked on the lotus of Huế, and each sample gave up to seven sequences.

Take them out, and June has 28, no more than May. The peak is gone. It was made of tubes and not of ponds.

::: example ex:p1-16-june (What is left of June?)
*With the sequences:* $230 / 480 = 0.48$, nearly half of the records that have a month.

*Without them:* 204 sequences have a month, 202 in June and 2 in March. $480 - 204 = 276$ records are left, and $28 / 276 = 0.10$. One month in twelve is $1 / 12 = 0.08$. June is a little above the average.

*Records for each sample:* $202 / 44 = 4.6$.
:::

The lotus does flower in summer in the north. But this table does not show it. A photograph of a leaf in January is a record too.

## The provinces with no lotus

Among the thirty provinces with no record are Nam Định, Thái Bình and Hà Nam. They lie in the wet plain of the Red River, next to Ninh Bình. Does the lotus stop at the border of the province?

Look at the people. In Ninh Bình the project iNaturalist has 57 records, from 46 people. No person sent more than four. They come for the rocks, the temples and the boats. The next province has ponds too, and few visitors.

This is [[sampling-bias>]]: the way in which a sample was taken favours some answers. An empty row can mean four things.

1. *The plant cannot live there.*
2. *It lives there, and nobody looked.*
3. *Somebody looked and saw it, but sent no record.* A grower of lotus does not photograph the crop for an archive.
4. *Somebody looked with care and did not find it.*

The archive does not say which of the four it is. And the lotus is a crop. Many watchers leave out plants that were planted.

::: lab lab:p1-16-records-of-a-plant (Records of a plant) {kind=data data=lotus-records minutes=60}
*Question.* Which part of the table tells about the lotus in Viet Nam, and which part about the people who record it?

*Your prediction.* Write down three answers before you open the files. Which month has the fewest records? In which year do the records of iNaturalist first pass 20? Which province has the most records of *all* plants?

*Work.* You need the folder `data/P1/lotus-records/extract/` of this handbook and a table program, or paper and a calculator. No account and no network are needed.

1. Open `months.csv`. Draw the bars twice, once with all records and once without the column `insdc_sequences`. Write one sentence under each picture.
2. Open `sequences.csv`. How many records and how many samples do the sequences have? Which of the two would you use as the number of plants?
3. Open `years.csv`. Add up the records before 2000. Then draw the column `inaturalist` from 2015 to 2026. What grew: the lotus or the project?
4. Open `provinces.csv`. For each of the first ten rows divide `lotus` by `all_plants`. Does the order stay the same?
5. Mark in the same file the provinces with 0 in the column `lotus`. How many are there, and what is their lowest and their highest number in `all_plants`? For three of them say which of the four meanings you think is right, and how you would find out.

*What you should see.*

| Province | Lotus | All plants | Lotus in 1,000 plant records |
| --- | --- | --- | --- |
| Ninh Bình | 60 | 5,639 | 11 |
| Hồ Chí Minh City | 52 | 4,404 | 12 |
| Thừa Thiên Huế | 20 | 6,301 | 3 |
| Tiền Giang | 11 | 439 | 25 |
| Đồng Tháp | 9 | 186 | 48 |
| Lào Cai | 0 | 6,839 | 0 |

*What could be wrong.* A record counts for a province only if it has a position on the map, and 210 of the 483 have none. A name can be wrong, for a pink water lily looks much like a lotus from the bank. And 9 records in Đồng Tháp are few: three more would change the last column by a third.

*Next.* Choose another plant that you know, one that nobody sells or photographs for beauty. Which month and which province do you expect at the top?
:::

In step 4 the order turns round. Đồng Tháp, in the wet land of the Mekong, has 9 records and stands far down in the list. But of all plant records there, 48 in 1,000 are lotus, more than four times the share in Ninh Bình. Dividing by the records of all plants takes a part of the crowd out of the number.

## Saying where a number comes from

Each data set in the archive has a licence. Here 246 records allow use without profit only (CC BY-NC), 232 ask for the name of the source (CC BY), and 5 are free of conditions (CC0). And whoever uses the counts says what was asked and when, like this: GBIF.org (29 December 2026), occurrence search with the API, `country=VN`, `taxonKey=2882449`, counts of 483 records from 12 data sets.

::: check chk:p1-16-seven-from-one
A table has 98 records of a plant from one city and 20 from another. You learn that the 98 come from 33 samples. What would you compare instead?
:::

::: check chk:p1-16-empty-province
Hưng Yên has no record of a lotus and 38 records of all plants. Lào Cai has none and 6,839. In which of the two provinces does "no record" tell you more about the lotus? Why?
:::

Records show where people look. They also show, by their silence, when something has not been seen for a long time. When may you say that a plant is gone?
