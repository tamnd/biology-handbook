---
title: One enzyme, one substrate
---

Emil Fischer had two small sugars on his bench in Berlin in 1894. Each was a glucose with a small extra group, a carbon with three hydrogen atoms, tied on through an oxygen atom. They differed in one thing. In one of them the extra group pointed to one side of the sugar ring, and in the other to the other side. Chemists write α (alpha) and β (beta) for the two.

He also had two enzymes. One came from yeast. The other, called emulsin, came from almonds. Both can cut a sugar from its neighbour with water. He gave each sugar to each enzyme.

The enzyme of yeast cut the α form and left the β form as it was. The enzyme of almonds cut the β form and left the α form [@buchholz2005; @fischer1894]. @fig:m1-10-two-glucosides shows the four tests.

::: figure fig:m1-10-two-glucosides {fig=m1-10-two-glucosides width=0.95 alt="A table of four fields. The alpha form is a six-sided sugar ring with a group that points down, and in the beta form the group points up. The enzyme of yeast has a pocket with a notch below: the alpha form sits in it and is cut, the beta form is not. The enzyme of almonds has a notch above: the beta form is cut, the alpha form is not."}
Fischer's four tests. The two sugars differ in the direction of one small group. The enzyme of yeast cuts one of them, and the enzyme of almonds cuts the other. The shapes of the pockets are drawn to show the idea. Fischer never saw a pocket, and neither shape is to scale.
:::

<!-- bhb:allow W006 the key of a lock -->
Enzyme and sugar "have to fit together like lock and key", he wrote, or they cannot act on each other [@barnett2003]. It was a bold sentence. Nobody knew what an enzyme was made of, and nobody would see one for another seventy years.

::: definition def:m1-10-enzyme-specificity (Enzyme specificity) {lean="none: a term of biochemistry"}
**Enzyme specificity** is the degree to which an enzyme acts on one substrate, or on one kind of bond, and leaves similar molecules as they are.
:::

Suppose that Fischer had only tried the enzyme of yeast. Then you could say that the β form is a tough molecule that no enzyme can cut. The second enzyme takes this way out. What decides is the pair.

## What makes a pocket choosy

A pocket touches a molecule at several points at once, as you saw in Volume F3, Chapter 5, with the left and the right hand. The contacts are weak ones: hydrogen bonds, charges that attract, oily patches that lie together. One contact holds almost nothing. Five of them in the right places hold well, and a molecule that misses two of the five falls out again.

Specificity has degrees. Urease acts on urea and hardly on anything else. Hexokinase takes glucose, and also fructose and mannose, two sugars of the same size with small changes. The enzymes that cut proteins in your gut look at one side chain beside the cut and take whatever hangs on the rest of the chain. An enzyme is as choosy as its contacts.

## Where the lock fails

Now take a molecule that is *smaller* than the substrate. Hexokinase takes a phosphate from ATP and puts it on glucose, on the oxygen of an OH group. Water also has an OH group. Water is tiny, so it fits into every pocket where glucose fits. And there is a great deal of it.

::: example ex:m1-10-water-everywhere (Why does ATP not go to waste?)
*How much water is there?* A litre of water has a mass of about \qty{1000}{g}, and a mole of it is \qty{18.0}{g}. So there are $1000/18.0 = 55.6$ moles in a litre.

*How much glucose?* Take \qty{5}{mmol/L}, a round value. Then there are $55.6/0.005 = 11120$ water molecules for each glucose.

*What would a rigid lock do?* The phosphate would meet water eleven thousand times more often than glucose. The enzyme would throw away most of the ATP of the cell.

*What was measured?* With no sugar at all, hexokinase splits ATP with water about $2.5 \times 10^{-5}$ times as fast as it feeds glucose [@bennett1978]. That is once for every $1/(2.5 \times 10^{-5}) = 40000$ rounds with glucose.

So being able to fit in is not enough. Something about glucose *starts* the enzyme, and water does not have it.
:::

<!-- bhb:allow W006 the key of a lock -->
In 1958 Daniel Koshland gave an answer. The key turns the lock. When the right substrate binds, he wrote, it changes the shape of the active site, and this change brings the working groups of the enzyme into their places. A molecule that is too small, or wrong at one end, may bind and still leave the groups out of place [@koshland1958].

::: definition def:m1-10-induced-fit (Induced fit) {lean="none: a term of biochemistry"}
**Induced fit** is a change in the shape of an enzyme that the substrate brings about when it binds, and that puts the active site into its working form.
:::

If he was right, you can play a trick on the enzyme. Give it a sugar that touches the pocket like glucose but lacks the one group that takes the phosphate.

::: evidence ev:m1-10-sugar-without-a-hook (Does the sugar switch the enzyme on?)
*Question.* Does glucose only fill the pocket of hexokinase, or does it also change the enzyme so that the enzyme can split ATP?

*Method.* Gertrudis DelaFuente and co-workers gave yeast hexokinase ATP together with a sugar that has the ring of glucose but lacks its last carbon with the OH group. Such a sugar cannot take the phosphate. They measured how fast ATP was split with water [@delafuente1970].

*Control.* The same enzyme with ATP and with no sugar. It splits ATP too, at a slow pace.

*Result.* With the shortened sugar ATP was split *faster*, although nothing could take the phosphate but water.

*Rules out.* The rigid lock. In a rigid pocket the shortened sugar would stand in the way of water, and the splitting would slow down or stay as it was.

*Open.* The test shows that the enzyme changes and does not show how. It also cannot tell whether the sugar bends the enzyme, or whether the enzyme flickers between an open and a closed form and the sugar holds the closed one. Today both pictures are in use.
:::

Eight years later two crystallographers saw the change. William Bennett and Thomas Steitz compared hexokinase crystals with and without glucose. The enzyme has two halves, the lobes, with a cleft between them. With glucose in the cleft, one lobe has turned by 12 degrees. Parts of its chain have moved by up to 0.8 nanometres, and the cleft is shut round the sugar [@bennett1978]. (The two crystals held two sister forms of the enzyme, A and B. So a small part of the difference may lie between the sisters.) @fig:m1-10-hexokinase-strip follows one round.

::: mechanism mech:m1-10-one-round (One round of hexokinase)
1. The enzyme is open. Glucose drifts into the cleft between the two lobes and is held by weak contacts at the bottom.
2. The upper lobe turns and the cleft closes. Nearly all water is pushed out. Now ATP sits with its last phosphate beside the one OH group of glucose that can take it.
3. The phosphate moves from ATP to glucose. ATP has become ADP, and glucose has become glucose 6-phosphate.
4. The lobe turns back. Both products leave, and the enzyme is as it was in step 1.

::: figure fig:m1-10-hexokinase-strip {fig=m1-10-hexokinase-strip width=1 alt="Four panels show the enzyme in plum, with two lobes and a cleft. In a the cleft is open and glucose comes in. In b the upper lobe has turned down over the glucose, with ATP and its three phosphates beside it. In c the last phosphate sits on the glucose and ATP has become ADP. In d the cleft is open and both products leave."}
One round of hexokinase. The dark outline is the enzyme, the hexagon is glucose, and each small circle is a phosphate. This is a drawing and not to scale. The lobe turns by 12 degrees in the crystals; here it turns further, so that you can see it.
:::
:::

Step 2 shuts water out, brings two molecules side by side, and turns them the right way round. Two molecules that meet in water knock into each other at every angle, and nearly every knock is wasted.

<!-- bhb:allow W006 the key of a lock -->
Many enzymes close a lid, a loop or a lobe over the substrate. Lock and key remain a good first picture for *which* molecule is chosen. For *how* the work is done, think of a hand that closes round a ball.

::: check chk:m1-10-half-a-cross
Which of Fischer's four tests show that the β form can be cut by an enzyme, and which that the enzyme of yeast was working?
:::

::: check chk:m1-10-why-not-water
Water fits into the cleft of hexokinase. Why does the enzyme hardly ever put a phosphate on water?
:::
