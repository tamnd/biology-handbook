---
title: A lid that shuts
---

All drawings so far have shown proteins as if they were made of china. Here are two drawings of one and the same chain that do not agree. Both are correct. The protein is adenylate kinase of the bacterium *Escherichia coli*, and between the two drawings one part of it has moved by more than two nanometres.

The enzyme does a small job in each living cell. It moves a phosphate from [[atp>]] to AMP, a like molecule with one phosphate only, and out come two ADP:
$$ \mathrm{ATP} + \mathrm{AMP} \rightleftharpoons 2\,\mathrm{ADP} $$

It runs in both directions. When a muscle uses its ATP fast, the ADP piles up, and the enzyme makes some ATP from it again.

## Open and shut

The chain has 214 residues and folds into one large core with two flaps. One flap is called the lid. It closes over ATP. The other holds AMP. @fig:m1-05-lid-strip follows one round of work.

::: mechanism mech:m1-05-lid (One round of adenylate kinase)
1. The enzyme stands open. Between the core and the two flaps is a wide cleft, full of water.
2. ATP and AMP go in from the water and stick to their places, one on each side.
3. The lid and the other flap turn towards each other and shut. The water is pushed out. The end of ATP and the end of AMP touch, and one phosphate moves over.
4. The flaps open again, and two ADP leave. The enzyme is as it was in step 1.

::: figure fig:m1-05-lid-strip {fig=m1-05-lid-strip width=1 alt="Four numbered drawings of adenylate kinase as a ribbon in three shades. 1: open, with the lid standing up at the left and the second flap at the right, and a wide empty cleft between them. 2: the same, with ATP near the lid and the shorter AMP near the other flap. 3: closed, both flaps folded over the cleft, and the two small molecules end to end inside. 4: open again, with two ADP of equal size leaving."}
One round of adenylate kinase. The enzyme is drawn from the coordinates of entries 4AKE, open [@muller1996], and 1AKE, closed [@muller1992]. The small molecules are symbols, and each circle is a phosphate.
:::
:::

How large is the movement? Lay the two cores on each other, and measure the way of each alpha carbon. In the lid the mean is \qty{1.5}{nm}, and the tip moves \qty{2.4}{nm}. The other flap moves by \qty{1.0}{nm} in the mean. Yet the inside of the lid hardly changes. It turns as a stiff plate by about 50 degrees, as a door does. The bending takes place in a few residues at its edge, the hinges.

Here the idea of the domain comes back. The parts that move are stiff, compact pieces of the chain, joined by short soft ones. A protein made of one solid block could not do this.

Why does it help to shut the door? A phosphate on its way from ATP to AMP would also go to a water molecule, and then the ATP would be spent for nothing. In the closed cleft there is hardly any water to take it. Chapter 12, Inside the active site, looks at such places from near by.

## How do we know that it moves?

Two crystals are two still pictures. They do not prove that one molecule goes from one shape to the other. Perhaps the crystal pressed the molecule into its shape. Perhaps the lid shuts only when the small molecules pull it.

::: evidence ev:m1-05-lid-moves (Does the lid open and shut in water?)
*Question.* Does a single molecule of adenylate kinase in water go to and fro between open and shut? And does it need its substrate for that?

*Method.* Jeffrey Hanson and co-workers fixed two dyes to the enzyme, one on the lid and one on the core. The first dye passes its light energy to the second, and it does so more easily when the two are close. So the colour of the light tells the distance. They followed the light of single molecules, more than 400 without substrate and more than 340 with stand-ins for ATP and AMP [@hanson2007].

*Control.* They measured how fast the enzyme with the dyes works, and it was much like the enzyme without them. So the dyes had not spoiled it. And they found the moment when each dye burnt out and left out what came after.

*Result.* Each molecule went to and fro between two states that fit the two crystals. Without substrate it opened about 120 times and shut about 220 times for each second spent in the other state. With the stand-ins it opened about as often, 160 times, and shut about twice as often, 440 times.

*Rules out.* That the crystals made the two shapes. Also that the lid stays open until a substrate comes. It shuts without one too.

*Open.* How the energy of binding, the movement and the moving of the phosphate hang together is still being studied with this enzyme and others.
:::

::: example ex:m1-05-shut-for-how-long (Which part of the time is the lid shut?)
In the long run a molecule shuts as often as it opens. Call the part of the time that it is shut $s$. Then openings and closings balance when $120 \times s = 220 \times (1 - s)$. That gives
$$ s = \frac{220}{120 + 220} = 0.65 $$
without substrate. With the stand-ins it is
$$ s = \frac{440}{160 + 440} = 0.73 $$
So the lid is shut for more than half of the time in both cases. The rates have an uncertainty of about a third, so the second digit of these numbers means little.
:::

Now to your third prediction. An enzyme that stayed shut would be as useless as one that never shut. The two ADP could not get out, and no new ATP could get in. Studies of the enzyme from two species found that the opening of the lids is the slowest step of the whole round [@wolfwatz2004]. The chemistry waits for the door.

## Chains without a fixed shape

Some stretches of protein have no fixed fold at all. The first 80 residues of SRC in @fig:m1-05-domain-maps are such a stretch. They move about like the shoelace of Section 2. They are not broken, and many of them do a job: they are long leashes, or they fold only when they meet a partner. Such parts make up at least a third of the whole set of human proteins [@pritisanac2026]. So a fold is common, and it is not a condition for being a protein.

::: check chk:m1-05-domains-and-doors
Draw a door and a rubber mat. Which of the two is a better picture of the lid of adenylate kinase, and what in the measurements tells you so?
:::

::: check chk:m1-05-two-crystals
What do two crystals of one enzyme, one open and one shut, show? What do they leave open?
:::

::: check chk:m1-05-slower-door
A changed enzyme has a lid that opens ten times more slowly. All else is the same. What happens to the number of rounds in a second?
:::
