---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Write the numbers with their units, and ask of each result: can this be true of a living cell?

::: exercise exr:oil-and-soap {level=1 kind=context}
You shake oil and water in a jar and the oil gathers into drops. You add a drop of washing-up liquid and shake again, and the oil breaks into a cloud of tiny drops that does not settle. Use the words amphipathic, water-loving and water-fearing to explain, in three sentences, what the soap does to the oil.
:::

::: exercise exr:count-a-patch {level=1 kind=computation}
A lipid takes up an area of \qty{0.643}{nm^2} on a face of the bilayer [@kucerka2011].

1. How many lipids are in one face of a patch \qty{0.5}{\micro m} by \qty{0.5}{\micro m}?
2. How many in the whole bilayer of that patch?
3. A small animal cell has a surface near \qty{1000}{\micro m^2}. Roughly how many lipids are in its membrane?
:::

::: exercise exr:protein-crosses {level=1 kind=computation}
A membrane protein drifts with $D = \qty{0.01}{\micro m^2/s}$. Use the two-dimensional walk, $r^2 = 4Dt$.

1. How far does it drift in 10 minutes?
2. How long would it need to drift \qty{10}{\micro m}, across the surface of a cell?
3. A lipid has $D = \qty{1}{\micro m^2/s}$. How far does it drift in the same 10 minutes?
:::

::: exercise exr:read-the-strip {level=1 kind=data}
@fig:c1-05-exr-patch shows the share of fused cells with fully mixed colours against time, like the result of Frye and Edidin. The numbers are made up for this problem.

1. At what time has half of the cells fully mixed?
2. The curve is flat at the start, then climbs, then flattens near 0.95. Why does it not start to climb at once?
3. A second curve, measured in the cold, rises far more slowly. Mark where you would draw it, and say why the cold slows the mixing.
:::

::: figure fig:c1-05-exr-patch {fig=c1-05-exr-patch width=0.65 alt="A graph with time from 0 to 60 minutes across and the share of fully mixed cells from 0 to 1 up. An S-shaped curve starts near 0, stays low to about 10 minutes, climbs steeply between 15 and 35 minutes, and flattens near 0.95 by 50 minutes."}
The share of fused cells with fully mixed colours against time, in @exr:read-the-strip.
:::

::: exercise exr:why-no-edge {level=2 kind=derivation}
A flat round patch of bilayer has radius $R$. Its rim, where the tails are exposed to water, is a circle of length $2\pi R$. Its two faces have area $2\pi R^2$.

1. Show that the length of rim for each unit of area falls as $1/R$.
2. So does a patch want to be large or small? Does growing ever remove the rim?
3. Which shape has no rim at all? Use this to explain why a cell is a closed bag and why a torn membrane seals itself.
:::

::: exercise exr:lipid-beats-protein {level=2 kind=computation}
A lipid has $D = \qty{1}{\micro m^2/s}$ and a protein has $D = \qty{0.01}{\micro m^2/s}$.

1. In a fixed time, the distance drifted grows with the square root of $D$. By what factor does the lipid out-run the protein?
2. The protein is about ten times wider than the lipid. Say in words why a wider thing drifts more slowly in the same sheet.
3. The protein took about 40 minutes to spread over a cell. About how long would the lipid take over the same cell?
:::

::: exercise exr:plan-the-control {level=2 kind=context}
Frye and Edidin feared that the mixed colours might come from the cell building new proteins all over its surface, not from old proteins drifting. They blocked protein making with a drug and saw the colours mix all the same.

1. What result would have told them the mixing *was* from new protein?
2. They also cooled the cells, which slowed the mixing. Why does this point to drift and not to new protein?
3. Name one thing their experiment could not tell them, which later work found.
:::

::: exercise exr:alcohol-leak {level=2 kind=context}
In the lab you broke beetroot membranes with heat. A friend wants to test alcohol instead. Plan it with the kit of @lab:beet-leak. Say what you change, what you keep the same, how many tubes you need, and what your control is. Say what you would see if alcohol breaks the membrane, and what if it does not.
:::

::: exercise exr:flip-cost {level=3 kind=estimation}
A lipid makes a sideways step about ten million times a second but flips to the other face only about once an hour.

1. By what factor is a sideways step more frequent than a flip?
2. The rate of a rare move falls off sharply as its energy cost rises. In one or two sentences, say what the flip must do that the sideways step does not, and why that is so costly.
3. A cell can make a special protein, a flippase, that carries lipids across. Why would a cell spend energy on such a protein, when flip-flop happens on its own?
:::

::: exercise exr:design-a-liposome {level=3 kind=context}
A drug company wants to carry a water-loving medicine through the blood inside a tiny bag of bilayer, a liposome, and release it at a tumour.

1. Draw where the water-loving medicine sits in the bag, and why it stays there.
2. The bag must not leak or fall apart in the blood, which is warm. Using @sec:the-skin-of-the-cell-across-scales, name one way to make the bilayer hold together at body heat.
3. The membrane of a tumour is often more fluid than normal. Suggest, in two sentences, how the company might use heat at the tumour to make the bag release its medicine. Which experiment of this chapter is this idea built on?
:::
