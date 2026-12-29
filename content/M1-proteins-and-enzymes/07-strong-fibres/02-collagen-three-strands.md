---
title: Three strands and one odd rule
---

In Madras in 1954 G. N. Ramachandran and Gopinath Kartha proposed a shape for collagen from X-ray pictures of its fibres. A year later they had improved it, and Alexander Rich and Francis Crick worked it out in detail [@ramachandran1955; @rich1955]. The shape was not a helix like that of Chapter 4, and not a sheet. It was a rope of three strands.

They had one strange fact to explain. When you break collagen down and count its amino acids, about one in three is glycine, the smallest of all. Later the order became known too. Here are the first 39 residues of the rope part of a human collagen chain, in the letters of Chapter 2, cut into groups of three:

GPM GPS GPR GLP GPP GAP GPQ GFQ GPP GEP GEP GAS GPM

Each group begins with G, glycine. It goes on like that for the whole rope part: 338 groups, 1,014 residues, and a glycine at each third place without a gap. The two places after glycine are called X and Y. Proline, P, is common there. Chance does not make such a row. Something holds the glycine in place.

## Why glycine?

@fig:m1-07-triple-helix shows the answer. It is drawn from the atoms of a short collagen-like rope in a crystal. Look first at the long view, then at the view along the axis.

::: figure fig:m1-07-triple-helix {fig=m1-07-triple-helix width=1 alt="Two views drawn from the coordinates of entry 1CAG. Top: a long rope of three strands in three shades wound round each other, with the N ends at the left. On the front side the strands fall to the right, like the thread of an ordinary screw that lies on its side. A bracket marks the middle, where alanine stands in the place of glycine and the rope is a little looser. Bottom: the rope seen along its axis, three residues of each chain. The alpha carbons of three glycines, marked G, lie at the centre, close together. The rings of proline and hydroxyproline point outward."}
A short rope of the collagen kind, drawn from the coordinates of Protein Data Bank entry 1CAG [@bella1994]. (a) The three chains from the side. The bracket marks the three places where alanine stands instead of glycine. (b) A slice near one end, seen along the axis. The glycines, G, meet at the centre, and the rings of proline and hydroxyproline stand outside.
:::

Each strand is a stretched, left-handed helix with about three residues in a turn. So each third residue comes to the same side. The three strands wind round each other to the right, like the thread of an ordinary screw. The side that points inward is always the first place of the group.

There is no room in the middle. The three strands lie so close that only a hydrogen atom fits as a side chain. That is glycine. Every other amino acid has at least one carbon there, and it would push the strands apart.

The strands are also tied. The NH group of each glycine gives a [[hydrogen-bond]] to a C=O group of the neighbour strand. That is one for each group of three, and it lies across the rope [@shoulders2009]. In an alpha helix the hydrogen bonds stay inside one chain. Here they join chains, so the shape exists only as a team of three.

::: definition def:m1-07-collagen (Collagen) {lean="none: a term of biochemistry, not a statement of mathematics"}
**Collagen** is a family of proteins of animals with three chains that wind round each other to a rope, the triple helix, in which each third residue of each chain is glycine.
:::

People have 28 types of collagen, numbered with Roman figures, from 46 different chains. Type I makes tendon, bone and most of the skin [@shoulders2009]. Its molecule has two copies of one chain and one of a second. The molecule is a stiff rod about \qty{300}{nm} long and \qty{1.5}{nm} thick. Enlarge it a million times, and you hold a stick like dry spaghetti.

::: example ex:m1-07-rod-length (The length from the sequence)
In the triple helix each residue moves the chain on by \qty{0.286}{nm} [@shoulders2009]. The rope part of the human chain has 1,014 residues. That gives
$$ 1014 \times 0.286 = 290 $$
nanometres. Electron microscopes show rods of about \qty{300}{nm}. An alpha helix with as many residues would be about half as long, since it rises \qty{0.15}{nm} for each. The collagen chain is more stretched, so it has little left to give when you pull.
:::

## How do we know? One wrong residue

The rule of glycine can be tested. Change one, and look.

::: evidence ev:m1-07-one-alanine (What does one wrong residue do to the rope?)
*Question.* Glycine has a hydrogen as its side chain, and alanine a CH3 group. That is one carbon more. Does the rope swallow it, or does it break?

*Method.* Jordi Bella and co-workers used a made peptide of 30 residues: proline, hydroxyproline and glycine, ten times over. In the middle group the glycine was replaced by alanine. The peptides formed ropes of three and grew into crystals. X-rays gave the places of the atoms, sharp to \qty{0.185}{nm} [@bella1994].

*Control.* The rest of the same rope is the control. It has the regular glycines on both sides of the change, in the same crystal and the same water.

*Result.* The rope held. Of 25 glycines with a neighbour chain in reach, 23 were tied to it, with 0.25 to \qty{0.31}{nm} from nitrogen to oxygen. Of the other two, one lay beside the change and one at the end of the rope. At the three alanines the distance was more than \qty{0.43}{nm}, so the direct bond was gone. The strands were untwisted a little there, and water molecules sat in the gap.

*Rules out.* That the glycines are only a habit of the sequence with no effect on the shape. Also that one change must destroy the whole rope.

*Open.* This rope is \qty{9}{nm} long. A real molecule is over thirty times longer and has weaker stretches.
:::

Nature has made the same test. Some children are born with bones that break again and again, a condition called osteogenesis imperfecta. Joan Marini and co-workers collected 832 changes in the two genes of type I collagen from such families. In 682 of them one glycine of the rope is another amino acid [@marini2007]. So your first prediction has an answer: yes, the rope notices one residue in a thousand.

Why does the harm go so far? The three chains are added to the rope from one end to the other, like a zip. At a wrong residue the zip hangs. The chains wait longer for their partners, and other enzymes keep on changing them. Not all places are equal. Some changes led to death around birth, and others are mild [@marini2007]. Why one place is worse than its neighbour is not fully understood.

## Two opposite turns

The strands of collagen turn to the left, and the rope turns to the right. Rope makers know this trick. Take a piece of twisted string and look: the string turns one way and the threads in it the other. The two turns lock each other, so a pull along the rope presses the strands together. A maker of string puts the twist in by hand. In collagen nobody twists. The strand turns to the left because proline and its neighbours fit that way.

::: check chk:m1-07-find-the-frame
A made-up piece of chain reads PAGPKGERGMPGA. Is it fit for a triple helix?
:::

::: check chk:m1-07-why-not-two
Look at the slice in @fig:m1-07-triple-helix. Why would alanine at the X or the Y place do no harm, when it does at the glycine place?
:::
