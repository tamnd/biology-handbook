---
title: Dots before means
---

On the evening of 17 May the notebook lies on the kitchen table, 32 pages richer. "Well?" asks Mai's brother. "Who won?"

Nobody knows yet. First the pages go into a table, one row for each visit to a stretch. Here are six of the 32 rows, with every trouble of the study in them. The columns for start, observer and sureness are left out. All numbers are made up.

| Page | Date | Pair | Stretch | Round | Kinds | Note |
| --- | --- | --- | --- | --- | --- | --- |
| 13 | 2026-05-09 | 5 | hedge | 1 | 6 | |
| 14 | 2026-05-09 | 5 | fence | 1 | 3 | |
| 27 | 2026-05-16 | 5 | hedge | 2 | 5 | |
| 28 | 2026-05-16 | 5 | fence | 2 | NA | a lorry stood in front of it |
| 35 | 2026-05-17 | 8 | fence | 2 | 0 | ten minutes, found none |
| 38 | 2026-05-17 | 6 | hedge | 2 | 1 | cut to the stumps the day before |

Zero and NA look like neighbours, and they are opposites. The zero says: we looked for ten minutes, and there was nothing. NA says: we did not look. A zero goes into the mean, and an NA does not.

## Eight pairs

Rule 6 of the plan now decides two cases. For pair 5 the second round had no fence, so only the first round counts. For pair 6 a stranger had cut the hedge before the second round. Five metres of stumps are not the hedge of the question, and so there too only the first round counts.

The table has all visits. Counts in brackets are not used, by rule 6. The difference is hedge minus fence.

| Pair | Hedge, rounds 1 and 2 | Fence, rounds 1 and 2 | Hedge, mean | Fence, mean | Difference |
| --- | --- | --- | --- | --- | --- |
| 1 | 7, 6 | 3, 3 | 6.5 | 3 | 3.5 |
| 2 | 5, 6 | 3, 3 | 5.5 | 3 | 2.5 |
| 3 | 9, 8 | 4, 3 | 8.5 | 3.5 | 5 |
| 4 | 3, 4 | 3, 2 | 3.5 | 2.5 | 1 |
| 5 | 6, (5) | 3, NA | 6 | 3 | 3 |
| 6 | 6, (1) | 2, (2) | 6 | 2 | 4 |
| 7 | 2, 3 | 4, 5 | 2.5 | 4.5 | -2 |
| 8 | 2, 1 | 2, 0 | 1.5 | 1 | 0.5 |

## Look before you reckon

Draw every pair before you work out anything else. In @fig:l5-14-paired-dots each line joins the hedge and the fence of one pair.

::: figure fig:l5-14-paired-dots {fig=l5-14-paired-dots width=0.8 alt="Kinds in ten minutes, from 0 to 10, for hedge on the left and fence on the right. Eight lines join the two stretches of each pair. Seven lines fall from hedge to fence, from 8.5 to 3.5, 6.5 to 3, 6 to 3, 6 to 2, 5.5 to 3, 3.5 to 2.5 and 1.5 to 1. One line, labelled pair 7, rises from 2.5 to 4.5."}
Eight pairs, an example with made-up numbers. A line that falls to the right is a pair in which the hedge had more kinds.
:::

What do you see? Seven lines fall and one rises. The hedges spread widely, from 1.5 to 8.5 kinds, and the fences less. Pair 7 goes against the rest. An looks up its page and finds the note "flowering climber all over the wire". It is a fence by the rule of @sec:from-i-wonder-to-a-count, and so it stays. A picture also catches slips of the pen: a 65 in place of a 6.5 would jump off the paper.

Only now comes the mean.

::: example ex:l5-14-mean-difference (The mean of eight differences)
*Add the differences.* $3.5 + 2.5 + 5 + 1 + 3 + 4 - 2 + 0.5 = 17.5$

*Divide by the pairs.* $17.5 / 8 = 2.1875$, about 2.2 kinds.

*Check it another way.* The hedges have $(6.5 + 5.5 + 8.5 + 3.5 + 6 + 6 + 2.5 + 1.5) / 8 = 5$ kinds in the mean and the fences $(3 + 3 + 3.5 + 2.5 + 3 + 2 + 4.5 + 1) / 8 = 2.8125$. The difference is the same.
:::

## A graph that misleads

Mai's brother makes a poster: two bars, one far above the other. @fig:l5-14-two-axes shows his bars and an honest version.

::: figure fig:l5-14-two-axes {fig=l5-14-two-axes width=1 alt="Two bar graphs of the same two means, 5 kinds for hedges and 2.8 for fences. Panel a: the axis starts at 2.5, and the bar of the hedge is eight times as tall as the bar of the fence. Panel b: the axis starts at 0, the bar of the hedge is less than twice as tall, and eight dots on each bar show the single stretches."}
The same means, twice. In (a) the axis begins at 2.5. In (b) it begins at 0, and each dot is one stretch.
:::

::: example ex:l5-14-eight-times (How tall do the bars look?)
*From zero.* The hedge bar is $5 / 2.8125 = 1.8$ times as tall as the fence bar.

*From 2.5.* The bars are $5 - 2.5 = 2.5$ and $2.8125 - 2.5 = 0.3125$ tall, and $2.5 / 0.3125 = 8$.
:::

The eye compares lengths, and a bar that starts at 2.5 has the wrong length. Does this fool people who know about it?

::: evidence ev:l5-14-cut-axis (The cut axis works on people who were warned)
*Question.* Does a bar graph with a cut axis make a difference look larger, even to viewers who know the trick?

*Method.* Brenda Yang and co-workers showed bar graphs in five studies and asked how large the differences were.

*Control.* Graphs with a cut axis were set against graphs whose axis began at zero.

*Result.* Of all participants 83.5 percent saw larger differences with the cut axis. The effect stayed after the viewers had been taught about it, and doctoral students showed it too [@yang2021].

*Rules out.* That a warning in the caption is enough.

*Open.* We read only the summary, so we cannot say how the size of the effect changes with the graph.
:::

So let bars begin at zero. A graph with dots need not, for it shows positions, but its axis must be easy to read. And show the single stretches. Bars without dots hide pair 7.

::: check chk:l5-14-forgotten-zero
Mai's brother types the table and leaves out the zero of pair 8, "because nothing was there". What does the difference of pair 8 become?
:::

## Ten minutes

Find a bar graph in a newspaper, on a food packet or on your telephone, and look where its axis begins. Redraw it on squared paper from zero. If it began at zero, draw the version that misleads. Write under both how many times as tall one bar is as the other.

Seven lines fall. Could that be luck?
