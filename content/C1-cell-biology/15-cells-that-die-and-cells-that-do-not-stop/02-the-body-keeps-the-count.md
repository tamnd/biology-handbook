---
title: The body keeps the count
---

You are not the same cells that you were three months ago, and yet you are the same person. Most of the cells in your body are young, and the body makes new ones all day and all night. Yet the total number hardly changes for years. That is only possible if a cell dies for almost every cell that is born. Birth and death run at the same rate, and the rate is high.

::: definition def:cell-turnover (Cell turnover)
The **cell turnover** of a tissue is the rate at which it makes new cells and loses old ones. In a steady tissue the two rates are equal, so the number of cells stays the same while the cells themselves are replaced. The turnover rate times the mean lifespan of a cell gives the number of cells of that type.
:::

How large is the rate? Ron Sender and Ron Milo added up the number of cells of each type in the body and the lifespan of each, for a reference adult of \qty{70}{kg} with about 30 trillion cells. They found a turnover of about \qty{3.3e11}{} cells each day, which is 330 billion, give or take 20 billion [@sender2021]. That is about 4 million cells each second, as you read this line. By mass it is about \qty{80}{g} each day. At this rate the whole count of 30 trillion cells would be replaced in about 90 days, if every type turned over at the same speed. They do not, as the next paragraph shows, but the figure gives a sense of the flood.

::: example ex:deaths-per-day (How many cells die each day?)
The body holds a steady number of cells, so births and deaths must balance. The body makes about \qty{3.3e11}{} new cells each day [@sender2021]. So, to a good approximation, it must lose about \qty{3.3e11}{} cells each day as well, the same number. Divide by the seconds in a day:
$$ \frac{\qty{3.3e11}{}}{\qty{86400}{s}} = \qty{3.8e6}{s^{-1}}. $$
About 3.8 million of your cells die each second, and about the same number are born. Most of these deaths are ordered, not accidents.
:::

Where do all these cells come from, and where do they go? Not evenly from the whole body. @fig:turnover-bars shows the share of the daily turnover by type. Blood cells are the great majority. About 86 percent of the cells made and lost each day are blood cells, mostly from the bone marrow, and the largest single part is the red blood cells [@sender2021]. Almost all of the rest are the cells that line the gut, which wear out fast because they meet the food. The skin is a smaller share. Many of the cells that you might think of first, such as those of the muscle and the liver, turn over slowly and add little to the daily count.

::: figure fig:turnover-bars {fig=c1-15-turnover-bars width=0.85 alt="A set of nested rectangles whose areas show the share of the body's daily cell turnover by type. The largest area is red blood cells at 65 percent. Next are neutrophils at 18 percent and the lining of the gut at 12 percent. Smaller areas are lymphocytes, skin cells, and others, each labelled with its share."}
The share of the body's daily cell turnover, by cell type [@sender2021]. Blood cells make up about 86 percent, and the red blood cells by themselves about two thirds. Our own drawing from the published shares.
:::

Red blood cells and the lining of the gut show the pattern well. A red blood cell lives about four months, carries no nucleus, and cannot mend itself, so the marrow must replace it. The gut lining is reborn every few days: new cells are made at the base of each small pit, climb to the surface, and are shed at the tip, as in @fig:gut-renewal. In both cases a steady tissue is a river, not a pond. The water, the cells, flows through, while the shape stays.

::: figure fig:gut-renewal {fig=c1-15-gut-renewal width=0.8 alt="A cut through one finger-shaped fold of the gut lining. The lining is one layer of cells. New cells are born in the pits at the base, shown dividing. Arrows carry them up the two sides of the fold. At the tip, old cells round up, undergo apoptosis, and drop off into the gut. A caption notes the trip takes a few days."}
The lining of the gut as a river of cells. Cells are born at the base, travel up over a few days, and die by apoptosis and drop off at the tip. The fold keeps its shape while every cell in it is replaced.
:::

::: principle prin:births-balance-deaths (In a steady tissue, births balance deaths) {scope="adult tissues that renew, such as blood, gut and skin"}
A tissue that keeps a steady size makes new cells and removes old ones at the same rate. If birth beats death, the tissue grows; if death beats birth, it shrinks. Health in a renewing tissue is this balance held for years. Exceptions: tissues that grow or heal are out of balance on purpose, and tissues that do not renew, such as the brain and the lens, make few new cells at all.
:::

So a body is not a fixed object that slowly wears out. It is a pattern kept up by a fast flow of birth and death, held in balance. The next section asks how a single cell carries out its own death so neatly. The section after that asks what happens when the balance breaks the wrong way, and death loses to birth.

::: check chk:count-steady
A tissue makes 1,000 new cells each hour and the number of cells in it does not change. How many cells die in it each hour? What would you see over a month if the death rate fell to 900 each hour?
:::

::: check chk:river-pond
Why is a steady renewing tissue better thought of as a river than as a pond? Give one thing that the river picture explains that the pond picture does not.
:::

::: check chk:not-replaced
Most of your cells are young, but some are as old as you are. Name one kind, and say why the body does not simply replace it each day as it replaces a red blood cell.
:::
