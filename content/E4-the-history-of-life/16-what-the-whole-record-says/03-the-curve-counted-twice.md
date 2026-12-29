---
title: The curve counted twice
---

Pull out the lowest drawer, the Cambrian, and the drawer of the Neogene. From each take 10,000 finds with closed eyes. The Cambrian sample has 1,862 genera on average and the Neogene sample 2,422. In the full drawers the Neogene had 2.1 times as many. In equal samples it has 1.3 times as many. A large part of the rise was in our looking.

@fig:e4-16-marine-curve does this for all twelve. We took each genus with its number of finds, and put its share into the formula of @prop:e4-16-more-draws-more-kinds with $n = 10000$.

::: figure fig:e4-16-marine-curve {fig=e4-16-marine-curve width=1 alt="Two panels over one axis of time, from 539 million years ago to today, with a bar for each period. Panel a, all finds: from 2,876 genera in the Silurian to 6,761 in the Paleogene. Panel b, 10,000 finds from each period: from 1,498 in the Silurian to 2,422 in the Neogene, with a much smaller rise."}
Genera of sea animals in twelve periods. (a) All genera in the drawer. (b) The mean number of genera in 10,000 finds from each drawer. Counts from the Paleobiology Database on 28 December 2026 [@pbdbmarine2026].
:::

## Reading the second count

Some features stand in both panels. The Silurian is the lowest bar in both. The Cretaceous, the Paleogene and the Neogene are the three tallest in both. A feature that survives two ways of counting deserves more trust.

Others do not survive. In (a) the Permian has more genera than the Cambrian, in (b) fewer. The Devonian leads the Ordovician in (a), and in (b) the Ordovician leads. And between the Devonian and the Jurassic the equal count hardly moves: it stays between 1,734 and 2,030.

::: example ex:e4-16-size-of-sample (Does the size of the sample matter?)
Compare the Neogene with the Cambrian once more, now with samples of other sizes.

| Finds from each | Cambrian | Neogene | Ratio |
| --- | --- | --- | --- |
| 1,000 | 590 | 624 | 1.06 |
| 10,000 | 1,862 | 2,422 | 1.30 |
| 40,000 | 2,705 | 4,209 | 1.56 |
| all | 3,127 | 6,515 | 2.08 |

Small samples hold mostly common genera, and of these both seas have about as many. Larger samples reach the rare ones, and there the Neogene has more. So "1.3 times" belongs to one size of sample. In each row the Neogene is ahead, and that much is firm for these data.
:::

Our count is small and simple. A large team did it with more care.

::: evidence ev:e4-16-equal-samples (The steep rise that shrank)
*Question.* Did the variety of sea animals without a backbone rise steeply from the Cretaceous to today, as the older curves show?

*Method.* John Alroy and co-workers built a new data set of finds that stand for 3.5 million specimens. They counted genera in samples of equal size, and with counting rules that suffer less from slants [@alroy2008].

*Control.* They also counted the same data in the older way. If the old steep rise came back, the difference lay in the counting and not in the new data.

*Result.* The old rise came back with the old count. With equal samples there was a modest rise and no clear trend after the middle of the Cretaceous. The Neogene had less than twice the variety of the middle Paleozoic.

*Rules out.* That the steep rise can be read straight from the finds.

*Open.* How large the true rise was. Equal numbers of finds are not equal pieces of the world.
:::

Roger Close and co-workers took up that last point. When they compared regions of like size, the regions of one time differed about as much as the times did. Where there were many reefs there were many genera [@close2020]. So part of the curve may tell in which seas we were able to look.

::: principle prin:e4-16-count-with-effort (A count needs its effort) {scope="counts of kinds from samples, of fossils or of living things; not for a place where every single thing was found" evidence=ev:e4-16-equal-samples lean="none: a rule for reading data; the mathematics is in the proposition"}
How many kinds were found says something about a place or a time only together with how many finds were made.
:::

## The last drawer pulls

There is a second slant, and it works at one end only. For the living world we have the richest sample of all: the sea outside. How does that change the count of the past?

@fig:e4-16-pull-of-the-recent has two genera with the same few fossils. One died out. The other lives today, and someone dredged it up.

::: figure fig:e4-16-pull-of-the-recent {fig=e4-16-pull-of-the-recent width=1 alt="Two rows over a time axis that ends at today. Upper row: a genus that died out, with fossils at 50 and 40 million years ago and a short bar between them. Lower row: a genus that lives today, with the same two fossils and a long bar from 50 to today; its part from 40 on is dashed and marked no fossil."}
Two genera with the same two fossils; the ages are made up. The upper one counts for 10 million years, the lower one for 50. The difference comes from a sample of living animals.
:::

The living genus is counted in every stage up to today, though no fossil shows it there. The other is counted only between its two fossils, even if it lived on for 20 million years more. The nearer a stage lies to today, the more genera get such help.

::: definition def:e4-16-pull-of-the-recent (Pull of the Recent) {concept=pull-of-the-recent lean="none: a name for a slant in a count"}
The **pull of the Recent** is this: young stages seem richer than old ones, because genera that live today are counted in all stages back to their first fossil, with or without fossils in between.
:::

("The Recent" is an old name for the time of the living world.)

How strong is the pull? David Jablonski and co-workers tested it with clams and their relatives, the bivalves. Of 958 living genera and subgenera with a fossil record, 906 have a fossil in the Pliocene or the Pleistocene [@jablonski2003]. That is 94.6 percent. The pull made only 5 percent of the rise of the bivalves in the Cenozoic. For all sea animals people had thought of up to half. So here a fair doubt was tested and turned out small, for one group with hard shells.

Our own table of twelve drawers has no such pull. A genus lies in a drawer only if someone found it in rock of that period.

::: lab lab:e4-16-count-the-genera (Count the genera) {kind=data data=marine-genera minutes=60}
*Question.* Which features of the curve come from the sea, and which from the number of finds?

*Your prediction.* The Quaternary lasted 2.6 million years and the Cambrian 52. In which of the two do we have more finds for each million years, and how many times more? And will the ratio of the Neogene to the Cambrian grow or shrink when you take larger samples?

*Work.* You need the folder `data/E4/marine-genera/extract/` of this handbook and a table program, or paper and a calculator. No account and no network are needed.

1. Open `periods.csv`. It has a row for each period. Draw the genera as bars, the oldest on the left.
2. Divide the finds by the length of the period in million years. Which period has been searched most closely?
3. On the same paper draw the column `genera_in_10000`, with its own scale. Mark each period whose place in the order changes by two or more.
4. For the Neogene and the Cambrian, divide the numbers in each of the columns from `genera_in_1000` to `genera_in_40000`. Draw the ratio against the size of the sample.
5. Work out for each period the share of genera that were found once. What would you expect to happen to it if people went on searching?

*What you should see.*

| Period | Finds in a million years | Found once, percent |
| --- | --- | --- |
| Cambrian | 850 | 25.7 |
| Paleogene | 2,296 | 37.1 |
| Neogene | 5,790 | 31.2 |
| Quaternary | 21,132 | 30.4 |

In step 3 the Cambrian climbs from place 11 to 6, and the Permian and the Jurassic fall by three places.

*What could be wrong.* A long period collects genera that never met. Names may be wrong. Europe and North America have many collections, other parts of the world few. And one find is one genus in one collection, whether of one shell or of a thousand.

*Next.* The archive takes questions from anyone. Which question would you put to it to find out whether your own part of the world is well searched?
:::

::: check chk:e4-16-both-panels
Name one feature that both panels of @fig:e4-16-marine-curve show and one that only the first shows. Which of them would you put into a school book?
:::

::: check chk:e4-16-pull-where
Would the pull of the Recent make the loss at the end of the Cretaceous look larger, smaller, or neither? Think of a genus that lives today and has its only fossil in the Cretaceous.
:::

The curve has dents as well as rises. The next section looks at those.
