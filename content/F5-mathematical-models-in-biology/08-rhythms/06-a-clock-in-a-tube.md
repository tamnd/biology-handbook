---
title: A clock in a tube
---

A pond is green with cyanobacteria. They live on light, so it pays to be ready for the morning, and many of them carry a clock. The best known is that of *Synechococcus elongatus*, a cell a few thousandths of a millimetre long. Through the night it goes on without the sun, with a period of about a day.

For years a clock in a cell was thought to need genes: a protein that brakes its own gene, with a delay through messenger and making. In 2005 two reports broke with this. In cells kept in the dark, the phosphate on the protein KaiC still rose and fell when the making of messenger or of protein was blocked [@tomita2005]. Then came the tube of the first page of this chapter, with KaiA, KaiB, KaiC and [[atp>|ATP]] [@nakajima2005].

## Four forms in a fixed order

KaiC is a ring of six equal parts. Each part can carry phosphate at two places, a threonine and a serine next to it, here called T and S. So there are four forms: none, T only, both, and S only. Michael Rust and co-workers measured the four forms through the day and found that they come in one order [@rust2007]. @fig:f5-08-kai-cycle has them as a loop.

One day of KaiC goes like this:

1. **No phosphate.** KaiA holds on to a part of KaiC and helps it to put phosphate from ATP on itself.
2. **T, then both.** The place T is filled first, and the place S after it.
3. **S only.** The phosphate on T leaves first. In this form KaiC takes hold of KaiB.
4. **The brake.** KaiB on KaiC binds KaiA and holds it back. Without free KaiA no KaiC takes up phosphate, so all go on to lose it.
5. **Free again.** When S has lost its phosphate too, KaiB lets go. KaiA is free, and the day begins again.

::: figure fig:f5-08-kai-cycle {fig=f5-08-kai-cycle width=1 alt="Four boxes in a ring joined by solid arrows. Each box has two places, T and S. In turn they carry no phosphate, one on T, one on both, and one on S. A box KaiA with a dashed arrow and a plus sign pushes the first two steps. A box KaiB beside the last form leads with a minus sign to KaiA."}
The four forms of KaiC and the late brake. A plus sign: helps. The minus sign: holds back. The form with S comes late in the round, and it stops the start of the round.
:::

Look for the two parts of the answer of this chapter. The negative feedback goes from the form S through KaiB to KaiA, the helper of the first step. The delay is the way from the first step to the form S. A molecule must pass three slow changes before it can put on the brake.

There is a use for this order that a single step would not have. In the middle of the rise and in the middle of the fall, half of the KaiC may carry phosphate. But the forms differ: on the way up it is T, on the way down S. So the tube holds two numbers and not one, and the state can go round a loop, as in @sec:a-loop-that-draws-itself.

## Keeping step

A tube holds a huge number of rings of KaiC. If each kept its own time, they would drift apart, and the share of phosphate would go flat in time, though each ring went on turning.

::: evidence ev:f5-08-tube (Does the tube keep its own time?)
*Question.* Can the swing in the tube go on without fading, and what holds the molecules together?

*Method.* The group of Takao Kondo mixed the proteins with ATP and sampled the tube for days. They also mixed samples that stood at different hours [@ito2007].

*Control.* Samples at one and the same hour, treated in the same way.

*Result.* The rhythm went on for ten days and more without fading. Rings of KaiC exchange parts with each other early in the fall, and this brings samples of different hours into step.

*Rules out.* Genes, messengers, light and the cell as the source of this rhythm.

*Open.* In the cell the same proteins also act on genes, and the tube cannot show what that adds.
:::

The brake helps with the keeping of step too. The KaiC that has reached the form S binds the KaiA of all, so those that run ahead make the others wait. A common brake pulls a crowd together.

## A clock that ignores warmth

Most reactions of life go two to three times faster in water that is 10 degrees warmer. A clock that did so would be a thermometer. The tube at 25 °C needs 22 hours for a turn, and at 35 °C it needs 20 hours [@vandervlist2025].

::: example ex:f5-08-warmth (How little the tube cares)
The speeds are as one over the periods, so 10 degrees more make the clock faster by
$$ \frac{22}{20} = 1.1, $$
which is 10 percent. A reaction that doubles its speed would go from 22 hours to 11. The ring of @sec:three-genes-in-a-ring would do so: there a larger rate $g$ shortens the period in the same measure.
:::

How the tube does this is still studied. One clue is that KaiC is slow in itself. Each part of the ring splits only about 15 molecules of ATP in a day, where many enzymes split that number in a second. KaiB helps to be late too: it must change its fold before it can bind [@fang2024]. And the period sits in the protein, since the exchange of one amino acid in KaiC gives periods from 15 to 158 hours [@sasai2022].

In one point the tube is like the cage of flies. The rhythm is in no single part. Take one of the three proteins out, and no swing is left.

## What it takes

A review of clocks in tubes names four conditions for a rhythm [@vandervlist2025]. You have met each one in this chapter.

| Condition | In the ring of genes | In the tube |
| --- | --- | --- |
| Negative feedback | an odd number of brakes | S form, KaiB, less free KaiA |
| Delay | three steps, each with a gathering | the row of forms, slow KaiC, slow KaiB |
| An answer that is not a straight line | $s > 2$, so $n > 2$ | few S forms do little, many stop all |
| Times that fit together | lifetimes that are alike | no step far faster than the rest |

The last line deserves a thought. If one of the three proteins of the ring lives a thousand times shorter than the others, it follows at once and adds no delay. Then two steps are left, and in this model a ring of two waiting steps settles.

What would show the story of the tube wrong? If the fall comes from a want of free KaiA, then fresh KaiA in the middle of the fall must turn it into a rise. And KaiB must do nothing as long as few parts of KaiC are in the form S. Rust and co-workers made both tests, and both came out so [@rust2007].

::: check chk:f5-08-which-part-is-late
Name the negative feedback and the delay in the tube, each in one sentence. Which protein would you leave out to stop the brake, and what should then happen to the share of phosphate?
:::

::: check chk:f5-08-no-fading
The average of a hundred clocks that each run well can go flat. How? And what does the exchange of parts between the rings do against it?
:::
