---
title: The journey and the clock
---

Proinsulin is folded and sealed inside the endoplasmic reticulum. Now it must move. It does not swim across the cytosol: it is still inside a membrane, and it must stay there. So the cell buds off a small bag of membrane, a transport vesicle, with the proinsulin inside, and the bag carries it to the next station. The road from here to the outside, through one station after another, is the **secretory pathway**, and insulin is its best studied traveller.

## A bag leaves the endoplasmic reticulum

At certain places on the endoplasmic reticulum a coat of proteins gathers on the outer face, bends the membrane into a bud, and pinches off a small vesicle. This coat is called COPII, and you meet it, with the other coats that shape vesicles, under [[vesicle-coat>]] in Volume C6. For now we need its size. A COPII vesicle is a small bag, between \qty{60}{nm} and \qty{80}{nm} across [@verissimo2013]. That is about one hundredth of the width of the whole cell. Into bags of this size the proinsulin is loaded, a little at a time, and carried forward.

## The Golgi apparatus, the central station

The bags fuse together just past the endoplasmic reticulum and deliver their load to the **Golgi apparatus**, a stack of flat sacs near the nucleus, drawn in @fig:c1-08-golgi-stack. The Golgi apparatus is the central station of the route. A protein enters on the side that faces the endoplasmic reticulum, the cis side, and leaves from the far side, the trans side. As it passes through the stack, enzymes trim and add sugar chains on it, step by step, so that the protein that leaves the trans side is marked and finished. The trans side is also where the roads part, as @sec:a-tag-for-the-lysosome will show.

::: figure fig:c1-08-golgi-stack {fig=c1-08-golgi-stack width=0.8 alt="A stack of five flat curved sacs. On the lower cis side, small bags arrive from the endoplasmic reticulum and fuse. A cargo dot moves up through the stack. On the upper trans side, larger bags bud off, one heading out and one turning aside. Sugar chains on the cargo grow longer from cis to trans."}
The Golgi apparatus. Cargo enters at the cis side from the endoplasmic reticulum, passes through the stack while its sugar chains are trimmed and added to, and leaves at the trans side. Not to scale.
:::

## How long does the trip take?

Here is the surprise. The whole trip, from the endoplasmic reticulum to a finished grain of insulin, takes about two hours. The cell is only about \qty{10}{\micro m} across, and a protein diffuses that far in a few seconds. So almost none of the two hours is spent travelling. The time goes into folding, into the slow passage through the Golgi apparatus, into packing, and into the cut that turns proinsulin into insulin. We can now measure these times in a living cell.

::: evidence ev:the-journey (How long does insulin take from the endoplasmic reticulum to a grain?)
*Question.* How long does a new proinsulin molecule need to travel from the endoplasmic reticulum, through the Golgi apparatus, to a storage grain, and to be cut into insulin?

*Method.* Researchers made a proinsulin that was held in the endoplasmic reticulum by a molecular hook. When they added a small molecule, the hook let go, and a whole batch of proinsulin set off along the route at the same moment. The proinsulin also carried a glowing tag, so a microscope could follow the batch from station to station and time it.

*Control.* The glowing proinsulin behaved like the cell's own: it was cut and stored in the same grains, and it was released when glucose rose. So the hook and the tag did not send it by a false route.

*Result.* The batch reached the Golgi region within about \qty{30}{min} of release, and it reached the storage grains within about \qty{2}{h}. The cut from proinsulin to insulin was complete after about \qty{3}{h} [@boyer2023]. The work was done in beta cells of mouse islets and in a rat beta-cell line.

*Rules out.* It rules out the idea that the trip is slow because the cargo travels slowly across the cell. The travel is quick; the time is spent being folded, carried through the Golgi apparatus, packed and cut.

*Open.* The times are from beta cells of rodents, and a hooked, tagged proinsulin is not exactly the cell's own. A human beta cell may differ in detail.
:::

::: example ex:travel-vs-wait (Where do the two hours go?)
Take the beta cell to be a ball \qty{10}{\micro m} across, so a cargo must move at most about \qty{10}{\micro m}. A protein in the cytosol has a diffusion coefficient near \qty{10}{\micro m^2/s} (Chapter 2). By the law of diffusion the time to cross is about
$$ t = \frac{L^2}{2D} = \frac{(\qty{10}{\micro m})^2}{2 \cdot \qty{10}{\micro m^2/s}} = \qty{5}{s}. $$
Even carried in a slow vesicle at, say, \qty{0.1}{\micro m/s}, the trip of \qty{10}{\micro m} would take \qty{100}{s}, under two minutes. The measured trip is about \qty{2}{h}, which is \qty{7200}{s}. So travel is at most a few percent of the time. The rest is the work done at each station. The road is not long; it is careful.
:::

So the clock of the secretory pathway runs on the work, not on the distance. This is a good place to recall Chapter 2: a cell this small never waits on diffusion to carry a protein across it. When a cell takes two hours over a trip of ten micrometres, it is doing something to the cargo, not merely moving it.

::: check chk:c1-08-why-vesicle
Proinsulin is carried from station to station inside small bags of membrane, not released into the cytosol and recaptured. Give one reason why the cell keeps it inside a membrane the whole way.
:::

::: check chk:c1-08-thirty-minutes
The batch of proinsulin reaches the Golgi region in about \qty{30}{min} but the grains only after about \qty{2}{h}. What does the long gap between these two times suggest about where most of the delay is?
:::

::: check chk:c1-08-recall-diffusion
A friend says the insulin trip is slow because the cell is too big for diffusion. Use the number from @ex:travel-vs-wait to say what is wrong with this, in one sentence.
:::
