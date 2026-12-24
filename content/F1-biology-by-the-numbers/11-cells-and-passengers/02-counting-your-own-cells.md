---
title: Counting your own cells
---

How many cells are in a human body? The honest first move, before you look up an answer, is to estimate one, in the way of @sec:counting-your-own-cells and the chapters before it. You know your mass, about 70 kilograms, and you know the rough size of a cell. A typical body cell is about 10 to 20 micrometres across, so its volume is around $10^{-15}$ cubic metres and, since the body is mostly water, its mass is around $10^{-12}$ kilograms, a picogram or so. Divide the body mass by the cell mass and you get a count.

::: estimate est:f1-11-cell-count (How many cells in a body, from mass only?)
Take a body mass of $m = \qty{70}{kg}$ and a typical cell mass of about $m_\mathrm{cell} = \qty{1e-12}{kg}$, a cell roughly 15 micrometres across made mostly of water. The number of cells is about
$$ N \approx \frac{m}{m_\mathrm{cell}} = \frac{\qty{70}{kg}}{\qty{1e-12}{kg}} \approx 7 \times 10^{13}. $$
So a body holds something like $10^{13}$ to $10^{14}$ cells, tens of trillions. This simple sum, body mass divided by cell mass, already lands within a factor of a few of the careful count, which is the mark of a good envelope estimate.
:::

The envelope gives tens of trillions, and it is right to about a factor of a few. The careful count, built by Sender, Fuchs and Milo cell type by cell type, comes out at about $3.0 \times 10^{13}$, thirty trillion, for a reference man of 70 kilograms [@senderfuchs2016]. The envelope read a little high because it treated every cell as a middling 15 micrometres, and, as the next section shows, most of your cells are far smaller than that. Still, the rough sum and the careful count agree on the scale: your body is built from tens of trillions of cells, a number with thirteen zeros, not billions and not quadrillions.

The careful count is worth looking at as a piece of method, because it shows how a number like this is built. You cannot count thirty trillion cells one by one. Instead you break the body into its tissues, each with a known mass, and for each tissue you find the mass or volume of one of its cells, then divide. The brain gives its neurons and its glia, the blood gives its red cells and white cells and platelets, the gut lining gives its cells, the muscle gives its fibres, and so on down the list. Add the tissues and you have the body. The count is only as good as its largest terms, so the tissues with the most cells matter most, and a small error in the biggest term swamps a careful figure for a small one.

That last point is the key to the whole count, and it leads straight to the surprise of the next section. When you sort the body's cells by how many there are, one type towers over all the others, and it is not the type you would guess. It is not muscle, which is most of your weight. It is not nerve, which feels like the seat of you. It is the red blood cell, small, simple and almost countless. @fig:f1-11-human-cells, which the next section reads in full, shows the sorted count, and the top bar dwarfs the rest.

::: lab lab:f1-11-count-yourself (How many cells are you?) {kind=home kit=extras hazard=0 minutes=20 replicates=2 control="estimate the count by two routes, from body mass and from the red cell share, and check that the two agree to within a factor of a few" people=none}
*Question.* From numbers you can look up or recall, about how many cells does your own body hold, and does a rough estimate land near the careful figure of about 30 trillion?

*Your prediction.* Before you work, guess the power of ten: do you hold about $10^{10}$, $10^{13}$, or $10^{16}$ cells? Write it down.

::: safety
There is no physical hazard in this lab. It uses only a pencil, paper and numbers you already know. The one caution is about yourself: this is a counting exercise about the body, not a judgement of it, so do not read any health meaning into the figure.
:::

*You need.* A pencil, paper, and your body mass. No equipment and nothing from the body.

*Steps.*

1. Write your body mass in kilograms, and a typical cell mass of about $10^{-12}$ kilograms. Divide the first by the second for a first estimate of your cell count.
2. Now take the second route. A red blood cell has a volume of about 90 cubic micrometres, so a mass of about $9 \times 10^{-14}$ kilograms. You hold about 5 litres of blood, and each litre holds about $5 \times 10^{12}$ red cells. Multiply to get your red cell count.
3. Red cells are about 84 per cent of all your cells, so divide your red cell count by 0.84 for a second estimate of the total.
4. Compare the two estimates and the careful figure of about $3.0 \times 10^{13}$.

*Analysis.* The mass route gives about $7 \times 10^{13}$, a little high because it treats every cell as middling in size. The red cell route gives about $5 \times 10^{12}$ red cells times $5$, about $2.5 \times 10^{13}$ red cells, and dividing by 0.84 gives about $3 \times 10^{13}$ total, right on the careful figure. Two routes from different numbers landing within a factor of a few is the sign of a sound estimate.

*What could be wrong.* The mass route reads high whenever the true mix of cells is smaller than 15 micrometres on average, which it is, because red cells are small and many. If your two routes disagree by much more than a factor of a few, check that you kept the units straight, litres and cubic micrometres and kilograms, through each step.

*Next.* Hold the red cell figure, about $2.5 \times 10^{13}$. @sec:the-red-cell-majority shows that this one type is most of your cell count, and @sec:the-ratio-is-about-one sets the total beside your count of bacteria.
:::

::: check chk:f1-11-estimate-count
Estimate the number of cells in a 60-kilogram body from its mass and a typical cell mass of about $10^{-12}$ kilograms. Does your answer land within a factor of a few of the careful figure of 30 trillion?
:::

::: check chk:f1-11-how-counted
You cannot count thirty trillion cells one by one. In one or two sentences, say how the careful count was built from the body's tissues.
:::
