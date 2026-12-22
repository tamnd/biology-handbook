---
title: One signal, a big response
---

Here is the second part of your prediction. One adrenaline molecule binds one receptor for a moment and leaves. How large a response can that one touch cause? The answer is: large. A single signal molecule can lead to a hundred million molecules changed inside the cell. This growth is **signal amplification**, and it is the reason a faint call in the blood can shake a whole cell.

## Why the relay grows the signal

Look back at @mech:camp-relay. Two of its steps are the kind that can make many from one. They are the steps where an enzyme is switched on, because an enzyme does not act once. Once switched on, it works on molecule after molecule, as long as it stays on. @fig:c1-12-amplification-cascade draws the widening.

::: figure fig:c1-12-amplification-cascade {fig=c1-12-amplification-cascade width=1 alt="A funnel drawn as four rows that grow wider downward. Top row, one lit receptor. Second row, several G proteins switched on by that one receptor. Third row, one adenylyl cyclase making many dots of cyclic AMP. Fourth row, many kinase molecules, each adding phosphate tags to many target enzymes, which each change many sugar molecules. Numbers beside the rows grow from one to many to a hundred million."}
One signal becomes a flood. Each enzyme step, drawn as a widening of the funnel, makes many products from one input. The two widest steps are the enzymes: adenylyl cyclase making cyclic AMP, and the enzymes at the bottom that break the stored sugar.
:::

The first widening is at the receptor. While adrenaline is bound, the lit receptor does not switch on one G protein and stop. It switches on one after another, as the loop in @fig:c1-12-gpcr-cycle shows. The second and larger widening is at adenylyl cyclase. One switched-on enzyme makes many cyclic AMP molecules, one after another, for as long as it stays on. The same happens again lower down: the kinase tags many proteins, and each tagged enzyme changes many molecules of stored sugar. A chain of enzyme steps, each making many from one, is a cascade. Each step multiplies.

::: example ex:amplify (How large can the response be?)
Multiply the steps. Suppose the lit receptor switches on about ten G proteins while adrenaline is bound. Suppose each adenylyl cyclase, once on, makes about a thousand cyclic AMP molecules before it is switched off. Suppose the kinase and the enzymes below it each multiply by about a hundred. Then one adrenaline molecule leads to
$$ 10 \times 1000 \times 100 \times 100 = 10^{8} $$
molecules of sugar released. The classic textbook figure for this cascade, from the hormone to the released sugar, is about a hundred million to one [@alberts2023]. The exact factors are not fixed, and they change with the cell and the conditions, but the lesson holds: a few enzyme steps, each multiplying, turn one molecule into a flood.
:::

So the thousands of receptors of @sec:the-receptor are not even needed to get a large response. Even a few lit receptors, each driving a cascade, can change the whole chemistry of the cell. The many receptors are there so that the cell can hear a faint and short call, and answer it in full.

::: principle prin:amplification (A cascade of enzymes turns a small signal into a large response) {scope="relays that pass through switched-on enzymes" evidence=ev:cyclic-amp}
Each step at which a signal switches on an enzyme multiplies the signal, because one enzyme acts on many molecules. A chain of such steps multiplies the factors together. So one signal molecule outside can change a hundred million molecules inside, within seconds.
:::

## The signal must also stop

A signal that could not stop would be as bad as no signal. If the heart, once sped by one fright, stayed fast forever, the next fright would mean nothing, and the heart could not slow when the danger passed. So every step that can be switched on must also be switched off. @fig:c1-12-switching-off shows the three main off-switches of the cyclic AMP relay.

::: figure fig:c1-12-switching-off {fig=c1-12-switching-off width=0.9 alt="The cyclic AMP relay drawn once more, with three off-switches marked by scissors. First, the signal molecule leaves the receptor. Second, the G protein cuts its own GTP and switches off, rejoining into one piece. Third, an enzyme called a phosphodiesterase cuts the ring of cyclic AMP into a straight, dead form. A fourth small mark shows a phosphatase pulling the phosphate tags off the target proteins."}
How the signal stops. The molecule leaves the receptor. The G protein switches itself off with its timer. A phosphodiesterase breaks the cyclic AMP. And phosphatases pull off the phosphate tags. Every on-switch has a matching off-switch.
:::

The G protein is its own timer: it cuts its GTP and switches off, as in @fig:c1-12-gpcr-cycle. The second messenger is cleared too. An enzyme called a phosphodiesterase cuts the ring of cyclic AMP into a straight form that does nothing, so the messenger fades when it is no longer made. And the phosphate tags that the kinase added are pulled off by other enzymes, phosphatases. When the adrenaline is gone and these off-switches win, the cell returns to rest. This is why caffeine, which slows the enzyme that breaks cyclic AMP, keeps the signal up for longer and leaves you alert.

The same off-switches explain adaptation: a cell that is signalled to for a long time turns down its own receptors and relay, so that it stops shouting a message that no longer changes. The full story of how signals rise, fall and adapt in time belongs to a later volume. For this chapter the point is simple: on and off are both built in, and a working signal needs both.

What happens when an off-switch is jammed? One disease shows it.

::: case case:cholera (A toxin that will not let the signal stop)
The bacterium that causes cholera lives in the gut and makes a toxin. The toxin enters the gut cells and finds the same G protein that the adrenaline relay uses, the kind that switches on adenylyl cyclase. It locks that G protein in the on state, so it can no longer cut its GTP and switch off [@cassel1978]. Adenylyl cyclase then makes cyclic AMP without stop, the amplifying cascade of @prin:amplification runs flat out, and the gut cells pour salt and then water into the gut. The result is severe watery diarrhoea, and the danger is the loss of water. The treatment that saves most lives is simple: drink water with the right salts and some sugar, because the sugar-and-salt carriers of the gut, from Chapter 6, still work and pull water back in. This story explains a disease. It is not medical advice.
:::

::: example ex:spare-off (Fast on, fast off)
The nerve signal to the heart in @ev:heart-rate-timing turned off within seconds: the neurotransmitter was cleared with a time constant of about \qty{9}{s} [@mokrane1998]. Because the signal fades this fast, the heart can follow a changing call and settle at a new rate. An amplified signal that faded slowly would overshoot and swing. Fast off is as important as large on.
:::

With this, the four parts of @sec:a-fright-reaches-the-heart are complete. A signal molecule arrives and stays outside. A receptor catches it and changes shape. A relay, through a second messenger, carries and multiplies the news. A response follows, and then off-switches end it. The next section takes the same four parts and finds them everywhere, from a bacterium to your eye.

::: check chk:c1-12-where-amplify
In the cyclic AMP cascade, name the two steps that multiply the signal the most, and say why an enzyme step multiplies but a simple binding step does not.
:::

::: check chk:c1-12-no-off-switch
Suppose a poison stopped the G protein from cutting its GTP, so it could never switch off. What would happen to the heart cell's response to one brief puff of adrenaline? (A real toxin does close to this.)
:::
