---
title: Four chains, one molecule
---

A small cut on a finger, and a red drop stands on the skin. In that drop swim millions of red cells, and each is packed with haemoglobin. Haemoglobin and myoglobin are both red, both hold a haem, and both bind oxygen. One stays in the muscle, and the other travels. Is the one in the blood the same molecule in another place?

Weigh them, and the difference is plain. One mole of myoglobin has a mass of about 17 kilograms, and one mole of haemoglobin 64.5 kilograms. That is nearly four times as much. Is it one chain four times as long, or four chains?

## Counting molecules with a bag

Before anybody saw a protein, this question was settled with bags, water and patience. Put a protein solution into a bag whose wall lets water and salt through and holds the protein back. Water moves in, as you know from [[osmosis>]] in Volume C1. The bag swells until the pressure inside stops the flow. That pressure does not ask how heavy the molecules are. It depends on how many there are in each litre.

So the pressure counts the molecules, and the balance gives their mass together. Divide one by the other, and you have the mass of one.

::: example ex:m1-05-osmotic-bag (From a pressure to a mass)
A bag holds \qty{10}{g} of haemoglobin in each litre, at \qty{277}{K}. Outside is the same salt water without the protein. The pressure that stops the flow is \qty{357}{Pa}, a water column of less than four centimetres. (The reading is made up, with the true mass in mind.) The law for a thin solution is $\Pi = c\,\const{R}\,T$. Here $c$ is the number of moles in each cubic metre and $\const{R}$ is the gas constant.

The number of moles in a cubic metre is
$$ c = \frac{\qty{357}{Pa}}{\const{R} \times \qty{277}{K}} = \qty{0.155}{mol/m^3} $$
and the mass in a cubic metre is \qty{10}{kg}. So one mole has the mass
$$ M = \frac{\qty{10}{kg/m^3}}{\qty{0.155}{mol/m^3}} = \qty{64.5}{kg/mol}. $$

Now the iron. Haemoglobin of \qty{1}{kg} holds \qty{3.47}{g} of iron, and one mole of iron is \qty{55.85}{g}. The mass of protein with one mole of iron is
$$ \frac{55.85}{3.47} = 16.1 $$
kilograms. One molecule therefore holds $64.5/16.1 = 4.0$ iron atoms.
:::

::: evidence ev:m1-05-four-haems (One haem or four?)
*Question.* Chemists knew how much iron haemoglobin contains. The smallest molecule that fits has one iron atom and a mass near 16 kilograms for a mole. Does the real molecule hold one iron atom, or several?

*Method.* Gilbert Adair measured the osmotic pressure of haemoglobin solutions [@adair1925b].

*Control.* Other methods that share nothing with a bag gave nearly the same mass. Theodor Svedberg let the molecules sink in a fast centrifuge. In 1929 John Northrop and Mortimer Anson measured how fast haemoglobin spreads through a porous plate and found 68.6 kilograms for a mole [@northrop1929].

*Result.* The mass was about four times that of the smallest formula. So the molecule holds four haems [@edsall1980].

*Rules out.* A molecule with one haem, which most people had believed in until then.

*Open.* The mass does not tell whether the four haems sit on one long chain or on four short ones. That answer came from chemistry and from the map.
:::

## Four times the same fold

In February 1960 the journal *Nature* printed the sharp map of myoglobin. In the same issue, a few pages before it, stood the first map of haemoglobin, by Max Perutz and co-workers [@perutz1960]. It showed four chains. Each of the four was folded like the myoglobin of the whale. @fig:m1-05-four-chains compares them, with today's coordinates.

::: figure fig:m1-05-four-chains {fig=m1-05-four-chains width=1 alt="Panel a: two ribbon drawings side by side, whale myoglobin on the left and one beta chain of human haemoglobin on the right, turned the same way. Both have the same helices in the same places round a dark haem. Panel b: the haemoglobin molecule with four chains round a small central gap. Two alpha chains in one colour and two beta chains in another colour lie crosswise. Each chain holds a dark haem. The letters alpha and beta stand beside the chains."}
(a) Myoglobin of the whale and one beta chain of human haemoglobin, turned the same way. (b) The whole haemoglobin molecule: two alpha chains and two beta chains, each with a haem. Drawn from the coordinates of entries 1MBN [@watson1969] and 2DN2 [@park2006].
:::

Lay the beta chain on the myoglobin. Of the 146 alpha carbons, 143 find a partner within \qty{0.4}{nm}. Then compare the letters of the two sequences at the matched places. Only about one in four is the same amino acid. The fold agrees, and most of the letters do not. A fold is kept far better than a sequence, and Chapter 16 shows what one can learn from that.

::: definition def:m1-05-protein-subunit (Protein subunit) {lean="none: a term of biochemistry, not a statement of mathematics"}
A **protein subunit** is one folded chain of a protein that is made of several chains held together, in most cases by weak forces.
:::

::: definition def:m1-05-quaternary-structure (Quaternary structure) {lean="none: a term of biochemistry, not a statement of mathematics"}
The **quaternary structure** of a protein is the number and the kinds of its subunits, and the way in which they are arranged.
:::

Haemoglobin has two subunits called alpha, with 141 residues each, and two called beta, with 146 each. One writes $\alpha_2\beta_2$. A molecule with four subunits is a tetramer, and one with two is a dimer. A protein of one chain, such as myoglobin, has no quaternary structure. So the four levels do not all exist in each protein.

Keep *subunit* and *domain* apart. A domain is a stretch of a chain. A subunit is a whole chain. Titin has about 280 domains and one chain. Haemoglobin has four chains, and each is one domain.

## Where chains touch

What holds four chains together? The same four forces that hold a fold: oily patches, close fit, hydrogen bonds, and a few pairs of charges. At the place where two subunits meet, the surface of one fits the surface of the other like a cast and its mould. In a study of 75 pairs of proteins, most pairs covered about \qty{16}{nm^2} of surface when they met [@loconte1999]. That is the area of a square with a side of \qty{4}{nm}.

The four contacts in haemoglobin are not alike. Count the residues that come within \qty{0.4}{nm} of the neighbour. Each alpha has one beta that it touches with a large patch, 34 residues on the two sides together. It touches the other beta with a smaller one, 27 residues. The two alphas hardly meet, and the two betas do not meet at all in this form. So one can see the molecule as two pairs. Between the two pairs lies the place that shifts when oxygen binds. Chapter 9 tells that story.

Turn the molecule by half a turn about an axis through its central gap, and it looks the same as before. Most proteins with equal subunits have such an axis or several. Any two equal parts that meet by the same patches end up in such a pattern [@goodsell2000]. It is common for a protein to join with copies of itself. Among those whose partners are known, 50 to 70% do so [@levy2008].

::: check chk:m1-05-subunit-or-domain
Say for each whether it is a domain, a subunit, both or neither: (a) one bead of titin, (b) one alpha chain of haemoglobin, (c) helix E of myoglobin, (d) the haem.
:::

::: check chk:m1-05-four-times-pressure
Suppose the four chains of haemoglobin came apart and stayed apart in the bag of @ex:m1-05-osmotic-bag. What would the pressure be?
:::

::: check chk:m1-05-iron-and-mass
A made-up protein holds \qty{1.6}{g} of copper in \qty{1}{kg}. One mole of copper is \qty{63.5}{g}. Its osmotic pressure gives a mass of \qty{159}{kg/mol}. How many copper atoms does a molecule hold?
:::
