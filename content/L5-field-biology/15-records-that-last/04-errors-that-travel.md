---
title: Errors that travel
---

At the end of December a person in England opens the archive to look for the orange-tip. This is a butterfly of April, May and June. In winter it is a pupa, a still, narrow thing on a stem [@naturespotorangetip]. The archive holds 1,139 records from December.

Is spring coming at Christmas?

## The wrong name

You name a thing, and the name goes into an archive, a map and a list. When somebody corrects it in one place, the other places may keep the old one. It happens to experts too. A team took 4,500 pressed sheets of African gingers from 40 collections in 21 countries. A new study of the family had looked at each sheet. Before it, at least 58 of 100 had a wrong name [@goodwin2015]. We know this only because the sheets were there and could be named again.

*What you can do.* Write the step from 0 to 3 beside the name. When you change your mind, change the record at its source and not only in your copy.

## The wrong place

An old label says "Peru", and a program needs a point. So it puts one in the middle of the country. In records of the plant group to which the cinchona trees belong, one point in the middle of Peru held 26 species [@maldonado2015]. Nobody saw 26 species there.

On a small scale somebody writes "Hải Phòng", and the point lands on a crossing in the centre. It looks exact and is not. A program that searched more than 90 million records of flowering plants marked 3.4 million as doubtful in place or date [@zizka2019].

*What you can do.* Put a radius beside each point. If you know the town only, the radius must reach its edge. And distrust a point that many kinds share.

## The wrong day

Now back to the butterflies of December. @fig:l5-15-year-end counts them day by day.

::: figure fig:l5-15-year-end {fig=l5-15-year-end width=1 alt="Two bar charts of records of the orange-tip in the United Kingdom. (a) By month: April 228,683, May 431,410 and June 70,811 are tall bars, the other months are too small to see well. (b) By day from 17 December to 14 January: 31 December has 1,097 records and 1 January 136, and no other day has more than 2."}
Records of the orange-tip in the United Kingdom, by month and for the days about New Year. Counts from GBIF on 28 December 2026 [@gbifnearhome2026].
:::

No butterfly keeps a calendar, but people and programs do. When a person knows only "1995", and the form wants a day, somebody or something fills in the last day or the first.

::: evidence ev:l5-15-last-day (What is behind the last day of the year?)
*Question.* Do the winter records of the orange-tip show butterflies, or a habit of filling in forms?

*Method.* We asked GBIF on 28 December 2026 for all its records in the United Kingdom, 783,504 in number, and counted them by month, by day and by data set [@gbifnearhome2026].

*Control.* Two controls. The days beside 31 December have the same weather, so real butterflies would be on them too. And iNaturalist takes many of its dates from pictures: it had 7,941 of the records.

*Result.* Of the 1,139 December records, 1,097 are from 31 December, and the other thirty days share 35. Seven have no day. iNaturalist has none in the whole month. One data set of a regional centre has 1,069 of the 1,097, and 7,634 records in all.

*Rules out.* That these are butterflies on the wing on the last day of the year.

*Open.* We did not ask the centre. That a year was turned into a full date is our reading of the pattern, and not something that the record says.
:::

In the square round Bristol 327,358 of 2,293,710 records of all living things carry the date 31 December.

::: example ex:l5-15-one-day (One day against the rest)
*Its share.* $327358 / 2293710 = 0.143$, so 14 of 100 records.

*What an ordinary day would have.* $2293710 / 365 = 6284$.

*How many times too many.* $327358 / 6284 = 52$.

*What it means.* A chart by month would show a feast of life in December. And nothing in the date itself says that the day is false.
:::

You take a picture on Saturday and send it on Tuesday, and a form may offer you today. *The date of the record is the day of the sighting, and never the day of the upload.* If you know only the month, write only the month.

::: check chk:l5-15-spot-it
Name the likely error. (1) Twelve species of forest frogs at one point beside the town hall. (2) A swallow in Hà Nội on 1 January 1978, and forty other species on the same day from the same person. (3) A picture of a snowdrop with the date 14 August, from a garden in Scotland.
:::

::: check chk:l5-15-delete
Would you delete the 1,097 records of 31 December from a study (a) of the months in which the butterfly flies, (b) of the places where it lived in the 1990s?
:::

## Look at the records near you

::: lab lab:l5-15-records-near-home (Records near home) {kind=data data=records-near-home minutes=60 control="two public places or two squares, asked the same questions on the same day"}
*Question.* How many records near you could a stranger check, and which errors travel with them?

*Your prediction.* Of 20 records from a park near you, how many have a picture or a sound? How many give a distance for the error of the place?

::: safety
This is work at a table. If you walk to the park afterwards, stay off the road and away from water, and go home at thunder and in great heat. Cover arms and legs against mosquitoes and ticks, and look out for snakes and dogs. Use a public park for the search and never your home or your school. Do not go after a rare animal because a record names its place.
:::

*You need.* The folder `data/L5/records-near-home/extract/` of this handbook, a calculator, and for part B a web browser. No account is needed.

*Part A, with the tables.*

1. Open `parts.csv` and choose the square that is more like your home.
2. Work out three shares: with a picture or a sound, with no stated error of the place, and dated 31 December.
3. Open `years.csv`. Which share of all is from 2016 on?
4. Open `orange-tip-days.csv`. Count the days of December with 0 records.

*Part B, with your own park.* Children under 13 do this with an adult.

5. Open the map of iNaturalist or the search of GBIF at a public park in your town. Take the 20 newest records.
6. Put a tick for each of the four parts, for a picture or sound, for a distance beside the place, and for a second person who named it.
7. Look for two errors: a point where many records lie on one another, and a day such as 1 January.

*What you should see in part A.*

| Share of the records | Ho Chi Minh City | Bristol |
| --- | --- | --- |
| with a picture or a sound | 28 of 100 | 4 of 100 |
| no error of the place given | 76 of 100 | 17 of 100 |
| dated 31 December | 0.2 of 100 | 14 of 100 |
| from 2016 on | 79 of 100 | 43 of 100 |

*From counts to an answer.* Write part B as counts, "13 of 20". Twenty records are few, so another twenty could give 9 or 17. Which part of a record is most often weak near you?

*What could be wrong.* One person may have sent all twenty. Write the date of your search, for the archive changes each day.

*Leave.* Write no comment about a person. If you find an error, tell the observer kindly, with the mark that decides.

*Next.* Make one record in that park with all four parts and a picture that decides. (We have done part A and not part B.)
:::

## Ten minutes: catch three

Take three dates and three places from your own notebook or from the pictures on your phone. Is each date the day of the sighting? Is each place wide enough? In a lane, on a bund or in a garden, stand where you took one of them, and compare the point on the map with the ground. Do it in fine weather, off the road and away from water, and leave no trace.
