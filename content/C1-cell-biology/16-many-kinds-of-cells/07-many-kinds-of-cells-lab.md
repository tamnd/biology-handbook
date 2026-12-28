---
title: See it yourself
---

There are two pieces of work here. In the first you watch ordinary plant cells take a new job before your eyes. The second needs only the data set, a pencil and squared paper. Stem cells of the human body cannot be seen at home, so this chapter does its watching in a plant, where whole organs grow back from plain cells.

## Grow roots from a cutting

A piece cut from the stem of many plants will grow new roots if you stand it in water. Think about what that means. The cut end had no root cells. Within days, cells there divide and some of them differentiate into root cells, building a whole new organ. Plant cells keep a wide potency (@sec:potency) all their lives: a cell that was part of a stem can set off down a new path. This is the home version of the chapter's whole idea.

::: figure fig:c1-16-cutting-setup {fig=c1-16-cutting-setup width=0.9 alt="Left: a stem of a houseplant with leaves, and a cut made just below a node where a leaf joins. The lower leaves, drawn with dashed lines, are taken off. Right: the cutting standing in a clear glass of water, with the node under the water and the leaves above it. A second glass holds a cutting with no node for comparison."}
Left: cut just below a node, the small bump where a leaf joins the stem, and take off the lower leaves. Right: stand the node under water, out of direct sun. The second glass is the control, a piece with no node.
:::

::: lab lab:cutting (Watch a plant make a new organ) {kind=home kit=kitchen hazard=1 minutes=30 days=21 replicates=5 people=none adult=true organisms="epipremnum-aureum, mentha-spicata" control="a cutting with no node, cut at the same time and kept in its own glass of water in the same place"}
*Question.* How many days does a cutting take to grow its first root? Does a piece with a node root sooner than a piece without one?

*Your prediction.* Write the day on which you expect to see the first root, and which piece you think will root first, with a reason.

::: safety
An adult makes the cuts with a sharp knife. Some houseplants are harmful if eaten or if their sap touches the eyes: wash your hands after you handle them, and never eat any part. Use a plant that an adult knows is safe to handle, such as mint or pothos. Do not drink the water. Pour it away and refill it every few days so that it does not go foul.
:::

*You need.* Kit 0, the kitchen: a healthy plant that roots easily, such as mint or pothos, clear glasses, water, a knife, a ruler with millimetres, and a window that is light but out of direct sun.

*Steps.*

1. Cut five pieces, each with two or three nodes and a few leaves. Cut each just below a node. Take off the leaves that would sit under the water.
2. For the control, cut five more pieces from the middle between two nodes, with no node at all, as like the others as you can make them.
3. Stand each piece in its own glass of water, node under the water, leaves above. Keep them all in one place.
4. Look each day. Write the day on which you first see a root on each piece, and from where it grows. Change the water every three days.
5. After three weeks, measure the longest root on each piece.

*Analysis.* For the pieces with a node, take the mean day of the first root and its spread. Do the same for the control. Compare the two means. If no control piece roots at all, say so: that is a clear result.

*What could be wrong.* Plants differ, and one cutting may simply be stronger than another: that is why you take five of each and not one. A warm, light room roots cuttings faster than a cold one, so keep both groups in the same place. A piece that rots is not a result; leave it out and say why.

*Cleaning.* Pour the water away, not onto other plants. A rooted cutting can be potted in soil and kept.

*Next.* Try a leaf by itself, with no stem, for a plant such as an African violet. Does a whole plant grow from one leaf? What does that say about the potency of its cells?
:::

As a rough guide, an easy cutting such as mint or pothos often shows its first root within one to two weeks, but your plant and your room decide, so treat this only as a hint and trust what you see. The point is not the day. It is that cells which were part of a stem became root cells, building an organ that was not there before. Plant cells do openly and often what the chapter says a cell can do: read a new set of genes and take a new job.

## How often does a blood stem cell divide?

The data set `blood-lineage` holds the mean time between two divisions of one blood stem cell, for four mammals, all estimated by one group with comparable methods [@catlin2011]. @fig:c1-16-division-rate draws them. Do the work before you look.

::: lab lab:division-rate (Slow roots, fast factories) {kind=data data=blood-lineage minutes=45}
*Question.* How many times does a blood stem cell divide in a year in each animal? Does a larger, longer-lived animal divide its blood stem cells faster or slower?

*Your prediction.* Before you open the table, guess whether a mouse or a human divides its blood stem cells more often, and why.

*Work.*

1. Open the table. For each animal, turn the time between divisions, in weeks, into divisions per year: divide 52 by the number of weeks.
2. Write the four animals in order, from the most divisions per year to the fewest. Beside each, write what you know of its body size and how long it lives.
3. The human blood stem cell divides about once in 40 weeks, yet the body makes about three million blood cells a second (@ex:red-cells-per-second). Suppose a committed daughter divides every day and doubles each time. After how many days does one such daughter become more than a thousand cells? This is the amplification of @fig:c1-16-amplify.
4. Mice live a few years and humans about eighty. Multiply the divisions per year by a rough lifespan for the mouse and for the human. Is the number of blood stem cell divisions in a whole life closer between the two than the yearly rate is?

*What could be wrong.* Every value in the table comes from a model, not from watching one cell, so each carries an uncertainty that the table shows for the human only. The four animals are too few to prove a law; they can only show a trend. The lifespans in step 4 are rough.

*Next.* The paper suggests that the number of blood stem cell divisions in a lifetime is about the same across mammals. Does your step 4 support that? What would you need to measure to test it properly?
:::

::: figure fig:c1-16-division-rate {fig=c1-16-division-rate width=0.8 alt="A bar chart. Across: four animals, mouse, cat, rhesus macaque, human. Up: weeks between two divisions of a blood stem cell, from 0 to 50. The bars rise from mouse at 2.5, cat at 8.3, macaque at 25, to human at 40, with an error bar on the human bar from 25 to 50."}
The time between two divisions of a blood stem cell in four mammals, from the data set `blood-lineage` [@catlin2011]. The larger, longer-lived animals divide their blood stem cells far less often. Only the human value carries a published range.
:::

::: check chk:c1-16-per-year
A mouse blood stem cell divides about once in 2.5 weeks. About how many times is that in a year? Do the same for the human at 40 weeks.
:::

::: check chk:c1-16-lifetime-divisions
Why might the number of blood stem cell divisions in a whole life be closer between a mouse and a human than their rates per year? Think about how long each animal lives.
:::
