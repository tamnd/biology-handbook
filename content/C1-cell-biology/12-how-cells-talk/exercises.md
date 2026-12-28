---
title: Exercises
---

One star means a short problem, and three stars mean a small project. For each answer, ask: which of the four parts of a signal does this touch, and could it be true of a real cell?

::: exercise exr:name-four-parts {level=1 kind=context}
You smell smoke and feel afraid. Name the four parts of this signal as far as a reader of this chapter can: the signal molecule, where the receptor is, the kind of relay you would guess, and the response. Say which part you are least sure of and why.
:::

::: exercise exr:why-outside {level=1 kind=context}
A friend draws adrenaline entering a heart cell and switching on a sugar-releasing enzyme directly. Give two separate reasons, one from Chapter 5 and one from Chapter 2, why the real cell does not work this way. Then say in one sentence what carries the news inward instead.
:::

::: exercise exr:match-receptor {level=1 kind=context}
Match each job to the kind of receptor that suits it, and give your reason in a few words.

1. A nerve tells a leg muscle to twitch at once.
2. A growth factor tells a cell to divide over the next day.
3. A hormone tells the heart to beat faster within a second.

The kinds are: ion channel receptor, G protein coupled receptor, enzyme linked receptor.
:::

::: exercise exr:second-messenger {level=1 kind=context}
In one or two sentences each, say: what is the first messenger in the adrenaline story, what is the second messenger, and why the names are in this order.
:::

::: exercise exr:caffeine {level=1 kind=context}
Caffeine slows the enzyme that breaks cyclic AMP. Using @fig:c1-12-switching-off, say what this does to the level of cyclic AMP in a cell that is getting a signal, and why this could leave you feeling alert.
:::

::: exercise exr:count-cascade {level=2 kind=computation}
Follow one lit receptor through a cascade. It switches on 8 G proteins. Each switched-on adenylyl cyclase makes 600 cyclic AMP molecules before it stops. Each step below multiplies by 50, and there are two such steps.

1. How many molecules of stored sugar are released because of this one lit receptor?
2. Write the answer as a power of ten, to the nearest power.
3. Which single step multiplied the most, and which the least?
:::

::: exercise exr:receptor-area {level=2 kind=computation}
A heart cell has about \num{beta-receptors-per-cell} beta-receptors on a surface of \qty{732}{\micro m^2} [@muntz1988].

1. How many receptors are there for each square micrometre of skin, on average?
2. A square micrometre is a square \qty{1}{\micro m} on a side. About how far apart are neighbouring receptors, if they are spread evenly? Give the answer in nanometres.
3. A receptor is a few nanometres wide. Is the skin crowded with receptors, or mostly bare between them?
:::

::: exercise exr:faint-signal {level=2 kind=estimation}
At a given moment, suppose only 50 of a cell's \num{beta-receptors-per-cell} receptors hold an adrenaline molecule, because the hormone is dilute.

1. If one lit receptor leads to about $10^{8}$ molecules changed inside (@ex:amplify), about how many molecules do 50 lit receptors change?
2. A cell holds roughly $10^{10}$ small molecules in total. Does the signal from 50 receptors change a small share of the cell, or a large one? What does this tell you about why amplification matters?
3. Why is it useful for the cell to have far more receptors than are ever lit at once?
:::

::: exercise exr:cholera-chain {level=2 kind=context}
Read @case:cholera again. The toxin locks the G protein on.

1. Follow the chain from the jammed G protein to the watery gut, naming each step.
2. The cells also have a normal off-switch that breaks cyclic AMP. Why does it not save the cell here?
3. The treatment uses sugar and salt in the drinking water. Which chapter explains why sugar helps the gut take in water, and in one sentence, how?
:::

::: exercise exr:read-timing {level=2 kind=data}
@fig:c1-12-exr-timing shows made-up heart-rate curves after a step signal, drawn in the shape found by @ev:heart-rate-timing. Curve A is a strong signal, curve B a weak one.

1. Read the delay before each curve begins to rise.
2. Read the time at which each curve reaches most of its new level.
3. The real study found a delay of \qty{0.7}{s} and a time constant of \qty{2.1}{s} for a strong signal [@mokrane1998]. Do your readings of curve A agree, roughly? Which curve settles first, and does that surprise you?
4. Why can the heart follow a changing signal only because the response both starts and stops within seconds?
:::

::: figure fig:c1-12-exr-timing {fig=c1-12-exr-timing width=0.7 alt="A graph of heart rate against time in seconds from 0 to 12. A step arrow at time zero marks the start of the signal. Curve A stays flat for about 0.7 seconds, then rises steeply and levels off by about 6 seconds. Curve B stays flat for about 0.4 seconds, then rises and levels off by about 4 seconds, at a lower rate."}
Two made-up heart-rate responses in the shape of @ev:heart-rate-timing, for @exr:read-timing.
:::

::: exercise exr:one-molecule-many-meanings {level=2 kind=context}
Adrenaline speeds the heart and widens the airways of the lung, two different answers to one molecule.

1. Using @prin:receptor-makes-meaning, explain how one molecule can give two answers.
2. A drug for asthma switches on the airway receptor but is made to avoid the heart receptor. Why is it useful that the two organs use different receptors for the same molecule?
3. Predict what a drug that blocks the heart receptor would do to a frightened person's heart rate.
:::

::: exercise exr:design-off-switch {level=3 kind=context}
You are told that a cell line answers a hormone far too strongly and for far too long. Three faults could cause this: the G protein cannot switch off, the phosphodiesterase is missing, or the receptor is never let go of. Design a set of simple tests, using the ideas of @fig:c1-12-switching-off, that would tell the three faults apart. For each test, say what you measure and what each fault predicts.
:::

::: exercise exr:bacterium-plan {level=3 kind=context}
A swimming bacterium finds food by the four-part plan of @sec:across-signals, but it has no nerves and no G protein coupled receptor. Read the first paragraph of @sec:across-signals again.

1. Name the four parts for the bacterium: signal molecule, receptor, relay, response.
2. The bacterium is only a few micrometres long. Use Chapter 2 to say why its relay can be fast even though it is only diffusion inside.
3. The bacterium must also stop answering, so that it can sense a new, higher level of food. Why would a relay with no off-switch make the bacterium blind to good news?
:::

::: exercise exr:amplify-vs-diffuse {level=3 kind=derivation}
A second messenger is made at the skin and must reach a target in the middle of a cell of radius \qty{10}{\micro m}. Take its diffusion coefficient as \qty{300}{\micro m^2/s}.

1. Use $t = r^2/(6D)$ from Chapter 2 to find the time for the messenger to reach the centre.
2. The receptor keeps making messenger while the signal lasts. Explain why making many copies of a small, fast messenger is a good way to fill a whole cell quickly, better than sending one large, slow molecule.
3. Why does the cell not simply let the signal molecule itself diffuse to the target? Give two reasons from this chapter.
:::
