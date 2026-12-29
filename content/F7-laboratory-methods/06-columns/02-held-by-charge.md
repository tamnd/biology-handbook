---
title: Held by charge
---

In the floor of a dishwasher there is a round lid, and under the lid a place for coarse salt. The salt is not for the plates. It cleans a small column of plastic beads. The beads hold positive ions, and they catch the calcium of hard water before it can leave white marks on a glass. When the beads are full, strong salt water runs through them. The crowd of sodium ions pushes the calcium off, and the beads can start again [@zoutman2026].

A calcium ion holds the bead more tightly than a sodium ion does. But a crowd of sodium ions wins by its number. A protein on a charged bead leaves in the same way.

## Which proteins stay

A protein is large, and its surface carries many charged side chains. Volume M1 adds them up: the [[net-charge>]] at a given pH, and the [[isoelectric-point>]], the pH at which this sum is zero. Below that pH a protein is positive on the whole, and above it negative.

Take three proteins whose sequences are known. Two are the coloured ones of the opening. The third is albumin from the blood of cattle, which has no colour. @fig:f7-06-charge-curves shows their net charge at each pH. We calculated it from the sequences [@uniprotalbumincattle; @uniprotgfp; @uniprotcytchorse], with the same values for the side chains as in Volume M1.

::: figure fig:f7-06-charge-curves {fig=f7-06-charge-curves width=1 alt="Net charge against pH from 4 to 11 for three proteins. All three curves fall. Albumin crosses zero near pH 5.7, green fluorescent protein near 6.0 and cytochrome c near 10. On a dashed line at pH 8 the charges are about minus 18, minus 9 and plus 8."}
The net charge of three proteins, calculated from their sequences. An open point marks the isoelectric point of each, and a full point marks its charge at pH 8. GFP is green fluorescent protein.
:::

Read the figure along the dashed line at pH 8. Cytochrome c has about +8, green fluorescent protein about −9, and albumin about −18. Now let the three run at pH 8 over beads that carry *positive* groups, with little salt in the liquid. Cytochrome c is pushed away and runs through. The other two stay at the top.

::: definition def:f7-06-ion-exchange (Ion exchange chromatography) {lean="none: a term of laboratory work"}
**Ion exchange chromatography** parts molecules on beads that carry fixed charges. A molecule with the opposite charge takes the place of small ions on the bead and stays. It leaves when the salt in the liquid rises, or when the pH changes its own charge.
:::

Why "exchange"? Small negative ions, such as chloride, sit beside the charges of a positive bead. A protein that settles puts several of them back into the liquid. It holds the bead at many points.

## Why salt sets them free

At low salt there are few small ions around, and a protein that lets go at one point is still held at the others. At high salt the liquid is crowded with chloride. Each time one of the points opens, a chloride ion takes the place. When enough points are covered, nothing holds the protein, and the stream takes it along.

So a protein held at many points needs more salt than a protein held at a few. In a run the salt therefore rises slowly, in a *gradient*. Each protein hardly moves until the salt reaches a certain height. Then it lets go and runs out with the liquid.

@fig:f7-06-three-moments shows such a run in three pictures, with the chromatogram as far as it has come. Find each colour in the column and then in the chart.

::: figure fig:f7-06-three-moments {fig=f7-06-three-moments width=1 alt="Three panels, each with a column above and a chromatogram below it. Panel 1, early: a grey and a green band stand at the top of the column, and a red brown band has reached the outlet. The chart shows half a peak. Panel 2, after about 15 millilitres: the green band has reached the outlet, and a dashed line in the chart rises. Panel 3, after 27 millilitres: the column is empty. The chart shows three peaks, red brown, green and grey, at 2.5, 15.5 and 20.5 millilitres."}
A column with positive beads at pH 8 at three moments, an example with made-up numbers. Red brown is cytochrome c, green is green fluorescent protein, and grey is albumin. The black line is the detector and the dashed line is the salt that enters at the top. A program followed the three proteins through 50 plates and drew what came out.
:::

::: example ex:f7-06-salt-at-the-peak (How much salt freed the green protein? With made-up numbers)
In the run of @fig:f7-06-three-moments the salt that enters the column is 20 mmol/L until 6 mL. Then it rises evenly to 400 mmol/L at 26 mL.

*The slope.* The salt rises by $(400 - 20)/(26 - 6) = 19$ mmol/L with each millilitre.

*At the top of the column.* The green peak stands at 15.5 mL. At that moment the salt entering is $20 + 19 \times (15.5 - 6) = 200.5$ mmol/L.

*At the bottom.* The column holds 2 mL of liquid. So the liquid that leaves now came in 2 mL earlier, with $20 + 19 \times (13.5 - 6) = 162.5$ mmol/L.

*What to keep.* The salt that freed the protein is nearer to 160 than to 200 mmol/L. A reader who takes the dashed line at the place of the peak reads too much.
:::

::: check chk:f7-06-other-beads
The same three proteins run at pH 8 over beads with *negative* groups. Which one stays? And which stay at pH 5, where the calculated charges are +10 for albumin, +5 for green fluorescent protein and +13 for cytochrome c?
:::

## The charge you calculate and the bead you use

The calculation from a sequence is a first guess. It takes every side chain as if it stood in water with no neighbour. For albumin it gives an isoelectric point of 5.7, and a maker's table gives 4.7 from measurement [@bengio2010]. For many proteins such calculations miss by almost 0.9 of a pH unit on average [@kozlowski2016].

There is a second reason for care. The bead does not feel the sum of the charges. It feels the face that lies on it.

::: evidence ev:f7-06-held-at-zero (Does a protein with no net charge stay on a charged bead?)
*Question.* Net charge predicts that a protein is not held at its isoelectric point. Is this so?

*Method.* William Kopaciewicz and co-workers ran proteins over charged beads at one pH after another and noted the salt that set each protein free [@kopaciewicz1983].

*Control.* The same protein and the same column, with only the pH changed.

*Result.* Many proteins were held at a pH where their net charge is zero.

*Rules out.* That the sum of all charges decides by itself. A protein may have a plus side and a minus side, and each can find a bead.

*Open.* Which face of a protein lies on the bead.
:::

The full paper was not open to us. We take its result from the abstract and from a maker's guide that repeats it [@vydac1998].

So the isoelectric point helps to choose the first bead, and the run decides. A sound report shows the salt line together with the peaks, and names the pH. The control to look for is a run of the buffer with no protein, a [[blank]]. A detector also reacts to dirt in the salt, and this can draw a small hill where no protein is.

::: pitfall pit:f7-06-lost-on-the-bead (What does not come out is not on the chart)
A chromatogram shows only what left the column. A protein that stays on the beads makes no peak, and the picture looks clean. Ask how much protein went in and how much came out, all glasses together.
:::
