---
title: An arm carries two carbons
---

Freeze mitochondria of a pig heart in a thin film of ice, and look with an electron microscope. Large round shapes stand out, each a ball with a shell of dots around it. They are 40 to 60 nanometres wide [@wang2025]. A ribosome, the machine that builds your proteins, is about half as wide [@milo2015].

Each ball has one job. It takes the acid group from pyruvate, saves two electrons, and hands the two carbons that are left to coenzyme A. The carbon of every slice of bread that you burn passes through such a ball.

## One reaction, three enzymes

[[glycolysis|Glycolysis]] ends in the cytosol with pyruvate. A carrier protein lets pyruvate pass through the inner membrane into the matrix. There this happens:

$$ \text{pyruvate} + \text{CoA} + \text{NAD}^+ \longrightarrow \text{acetyl-CoA} + \text{CO}_2 + \text{NADH} $$

The equation is balanced as it stands, with no free proton on either side [@bansal2022]. The acid group of pyruvate was carbon 3 or carbon 4 of the glucose, and this is where they leave. Carbons 1, 2, 5 and 6 go on as acetyl groups.

Three enzymes share the work. They are called E1, E2 and E3, and they are built together into one ball.

::: definition def:m2-06-pdh (Pyruvate dehydrogenase complex) {lean="none: a name of a machine of proteins"}
The **pyruvate dehydrogenase complex** is a large assembly of three kinds of enzyme. Together they turn pyruvate, coenzyme A and NAD⁺ into acetyl-CoA, carbon dioxide and NADH, and they pass the parts on without letting them go.
:::

How do you pass something without letting it go? You hold it on an arm. The arm is called lipoate. It is a small chain with two sulfur atoms near its end, bound to E2. When the two sulfur atoms are joined to each other, the arm is ready to load. @fig:m2-06-swinging-arm shows one round.

::: mechanism mech:m2-06-swinging-arm (One round of the arm)
1. *Load.* On E1, thiamine diphosphate holds pyruvate by its middle carbon. Carbon dioxide leaves, and thiamine keeps the electron pair. The arm swings over from E2. The two carbons that are left move to one of its sulfur atoms as an acetyl group. The bond between the two sulfurs breaks, and with it the arm has taken two electrons.
2. *Hand over.* The arm swings back to E2. Coenzyme A takes the acetyl group and leaves as acetyl-CoA. The arm now has two SH groups, so it still holds the two electrons, with two hydrogens.
3. *Reset.* The arm swings to E3. FAD in E3 takes the two electrons, and the two sulfurs join again. FAD passes the electrons to NAD⁺, and NADH leaves.

::: figure fig:m2-06-swinging-arm {fig=m2-06-swinging-arm width=1 alt="Three cards with the same three enzymes: E1 at the upper left, E2 below in the middle, E3 at the upper right. An arm is fixed on E2 and has two sulfur atoms at its end. Card 1: the arm reaches to E1. Pyruvate with one open and two full discs comes in, carbon dioxide with the open disc goes out, and the two full discs hang on one sulfur. Card 2: the arm is bent back to E2, and the two full discs pass to a hexagon, coenzyme A. Card 3: the arm reaches to E3, a diamond for FAD stands in E3, and an open square for NAD becomes a full one for NADH."}
One round of the pyruvate dehydrogenase complex. Discs are carbon atoms: open, the acid group of pyruvate; full, the two that go on. The hexagon is coenzyme A, the diamond FAD, the square NAD. A sketch, not to scale.
:::
:::

Volume M1 follows the electron pair through the first step (@sec:thiamine-takes-the-pair). Here look at the arm: the half-finished product never floats away, and no other enzyme can take it.

## Five helpers and their vitamins

Five [[coenzyme|coenzymes]] work in this one ball. You cannot make four of them from nothing. You eat a part of each as a vitamin.

::: compare cmp:m2-06-five-helpers (The five helpers of the complex)
| | What it does here | Behind it |
| --- | --- | --- |
| Thiamine diphosphate, in E1 | holds the electron pair when carbon dioxide leaves | thiamine, vitamin B1 |
| Lipoate, on E2 | the arm that carries two carbons and two electrons | no vitamin: the body makes it |
| Coenzyme A | takes the acetyl group away | pantothenate, vitamin B5 |
| FAD, in E3 | takes two electrons from the arm | riboflavin, vitamin B2 |
| NAD⁺ | takes the electrons away | niacin, vitamin B3 |
:::

So a lack of one vitamin can touch the burning of all sugar, and Volume M1 tells how this was found with hens (@sec:the-hens-of-batavia). A person who worries about their own vitamins should ask a doctor or a nurse.

## The arm sits on a moving piece

The core of the human complex has 60 chains, 48 of E2 and 12 of a close relative. Around it is room for up to 48 copies of E1 and 12 of E3. A full one would weigh 12 million daltons [@zdanowicz2024], nearly three times as much as a human ribosome with its 4.3 million [@gilles2020]. In the pig heart many places are empty. A ball there has 21 copies of E1 and 4 of E3 on average, and a mean mass of about 7.5 million [@wang2025].

An active site of E1 lies some \qty{95}{Å} from one of E2. The lipoate arm is far too short for that. So the arm is mounted on a small [[protein-domain|domain]] of its own, and this domain hangs on a loose stretch of protein chain [@zhou2001]. Think of a hand on an arm, and of the arm on a rope. Both swing [@perham2000].

::: example ex:m2-06-room-between (Is the ball solid?)
*The volume of the ball.* Take a ball \qty{50}{nm} wide. Its volume is $\tfrac{4}{3}\pi \times 25^3 \approx 65000$ cubic nanometres.

*The volume of the protein.* One million daltons of protein take about 1,200 cubic nanometres, so 7.5 million take about 9,100.

*The share.* $9100/65000 \approx 0.14$.

*Sense.* Only one part in seven is protein, and the rest is water. The ball is more like a bush than like a stone, with room for arms to swing.
:::

## A one-way door with a lock

In animals this reaction does not run backwards. Once pyruvate has lost its acid group, nothing in your cells makes pyruvate from acetyl-CoA again. Carbon that has passed can be burned or built into fat, but it adds nothing to the glucose of the body. Chapter 11 explains the consequence.

A one-way door needs a lock. The products of the reaction, NADH and acetyl-CoA, slow it down. They also turn on a kinase that puts a phosphate on E1, and E1 with this phosphate does not work. A phosphatase takes the phosphate off again [@nelson2021]. So a cell that has plenty of acetyl-CoA from fat closes the door for sugar. You know both kinds of switch from Volume M1, [[feedback-inhibition|feedback]] and [[protein-phosphorylation|phosphorylation]].

::: check chk:m2-06-carbon-three-again
A glucose is marked at carbon 1 only. Does the mark leave as carbon dioxide at the pyruvate dehydrogenase complex? And a mark at carbon 4?
:::

::: check chk:m2-06-arm-without-e3
A complex has E1 and E2 but no E3. You give it pyruvate, coenzyme A and NAD⁺. How much acetyl-CoA can it make, and why does it stop?
:::

Two carbon atoms now hang on coenzyme A. They have come to a ring, and the ring begins with a strange step: it makes them part of something larger.
