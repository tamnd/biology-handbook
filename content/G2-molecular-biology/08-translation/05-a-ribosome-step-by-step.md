---
title: A ribosome, step by step
---

A [[ribosome]] is \qty{25}{nm} across. You have met it in Volume C1, Cell Biology, as a dot in an electron microscope. Shrink until it is as large as a house, stand on the message, and wait for the next amino acid.

## Where it starts

A ribosome comes in two parts, a small one and a large one, and between two chains they lie apart. The small part finds the message first. The start needs care, for a shift by one base would spoil the [[reading-frame>|reading frame]] of the whole chain.

In bacteria the place is marked by a few letters before the start codon, something like 5'-AGGAGG-3'. John Shine and Lynn Dalgarno read the 3' end of the RNA in the small part of the *E. coli* ribosome in 1974. It has 5'-ACCUCC-3' in it, and this can pair with the mark [@shine1974]. So the small part sits down with the start codon in the right place.

In your cells the small part comes to the 5' end of the message, moves along it toward the 3' end, and stops at the first AUG in suitable company, as a rule [@kozak2002]. In both cases the special tRNA with the first methionine sits on the AUG, and the large part closes over it.

## Three rooms and four steps

Between the two parts there is room for three tRNAs side by side, each with its anticodon down on the message and its other end up in the large part. The rooms are called A, P and E.

- The *A site* takes the tRNA that has newly come, with one *a*mino acid.
- The *P site* holds the tRNA with the growing *p*olypeptide chain.
- The *E site* is the *e*xit for a tRNA that has given its load away.

The message has its 5' end on the side of E and its 3' end on the side of A. Now go through one round on beta-globin (@fig:g2-08-cycle-strip). The ribosome has joined methionine, valine and histidine. The chain hangs on the tRNA for histidine in the P site. The next codon, CUG, lies open in the A site.

::: mechanism mech:g2-08-one-round (One round of the ribosome)
1. **Bring and test.** A helper protein with GTP bound to it carries a loaded tRNA into the A site. If codon and anticodon fit, the helper splits its GTP and lets go. If not, the tRNA falls off again, and the next one is tried.
2. **Join.** The nitrogen atom of the new amino acid attacks the carbon that holds the chain on the tRNA in the P site. The whole chain moves over to the new amino acid. It is one unit longer and now hangs on the tRNA in the A site.
3. **Move on.** A second helper splits a second GTP. The ribosome shifts by three bases toward the 3' end of the message. The tRNA with the chain is now in the P site, and the empty one is in the E site.
4. **Let go.** The empty tRNA leaves. The next codon, ACU, lies open in the A site, and the round begins again.

::: figure fig:g2-08-cycle-strip {fig=g2-08-cycle-strip width=1 alt="Four panels with the same ribosome, sites E, P and A, on the message CAU CUG ACU from 5 prime to 3 prime. 1: the tRNA for histidine with anticodon GUG holds the chain Met Val His in the P site, and the tRNA for leucine with anticodon CAG comes to the A site with a helper and GTP. 2: the chain has moved to leucine on the tRNA in the A site. 3: the ribosome has moved three bases to the right, the tRNA for leucine with the chain is in the P site and the empty one in the E site. 4: the empty tRNA has left and the codon ACU is free."}
:::
:::

Read step 2 again, for many people see it the wrong way round. The new amino acid is not hung on the end of the chain. The *chain* is moved onto the new amino acid. So the first amino acid keeps its free amino group from the beginning to the last round. That end is the N-terminus.

The rounds go on until UAA, UAG or UGA lies in the A site. No tRNA fits there. A protein comes in instead, a *release factor*, and it has about the shape of a tRNA. It lets in a molecule of water. The chain goes to the water in place of an amino acid, and it is free. Then the two parts of the ribosome come apart.

## Which end comes first?

You have now read that a chain grows from its N-terminus. In 1961 this was a guess. Howard Dintzis found a way to see it in rabbit cells that make haemoglobin.

::: evidence ev:g2-08-dintzis (From which end does a chain grow?)
*Question.* Is a chain built from one end to the other, and if so, from which end? Or are pieces made at many places and joined?

*Method.* Howard Dintzis gave young red cells of the rabbit a radioactive amino acid for a short time. He kept them cool, so that they worked slowly. He took only the *finished* chains, cut them into pieces with an enzyme, and measured the label in each piece [@dintzis1961]. Michael Naughton and Dintzis later put the pieces in their order [@naughton1962].

*Control.* Some pieces hold more of the amino acid than others. So the chains were mixed with chains that had been labelled evenly along their whole length with another isotope. The number that counts is the ratio of the two labels.

*Result.* The label was not even. It rose from piece to piece along the chain. The most label was at the C-terminus, and the least at the N-terminus.

*Rules out.* That pieces are made at many places at once: the label would be even. And growth from the C-terminus: the slope would go the other way.

*Open.* The experiment does not show in which direction the message is read.
:::

@fig:g2-08-dintzis shows why the last piece made has the most label. A chain that was almost ready when the label came has label only at its end.

::: figure fig:g2-08-dintzis {fig=g2-08-dintzis width=1 alt="Left: chains as bars, longer and longer from top to bottom, from the N-terminus on the left. The part that was made after the label came is coloured. In the chains that are finished first only the right end is coloured, in later ones more. Right: a graph of label against the place in the chain, from the N-terminus to the C-terminus, for a label time of half of the time for one chain. Growth from the N-terminus gives a line that rises at the right end, growth from the C-terminus the mirror image, and growth at many places a flat line."}
The label of Dintzis. Left: chains at the moment when the label comes, and what is added later. Right: what each of three ideas predicts, calculated and not measured.
:::

## How fast, and how well?

In fast-growing *E. coli* a ribosome adds about 17 amino acids in a second, and in slow growth about 12 [@young1976]. In stem cells of the mouse Nicholas Ingolia, Liana Lareau and Jonathan Weissman stopped new starts with a drug and watched the last ribosomes run off the messages: 5.6 codons in a second [@ingolia2011].

::: example ex:g2-08-time-for-globin (How long does one chain of beta-globin take?)
The message has 147 codons for amino acids. At the speed of a mouse cell the chain takes $147/5.6 = 26.25$ seconds. At the speed of a fast bacterium it would take $147/17 = 8.65$ seconds.

In one round of 1/17 second, or \qty{59}{ms}, the ribosome tries many tRNAs, most of them wrong ones. The peptide bond itself takes only a small part of the time.
:::

Now the mistakes. A tRNA with two good pairs and one poor one is almost right. It holds on a little less well, and that is all. The ribosome uses this small difference *twice*: once before the GTP is split and once after, when the helper has gone. Kirill Gromadski and Marina Rodnina measured both choices, and each had about the same share in the result [@gromadski2004]. John Hopfield had foreseen this in 1974. A choice can be made twice only if a step that does not run back lies between, and such a step costs energy [@hopfield1974].

Emily Kramer and Philip Farabaugh gave *E. coli* a test protein that works only when a certain codon is misread. One tRNA, for lysine, misread near codons at rates from below 2 in 10,000 to 36 in 10,000. Where the right tRNA was scarce, the wrong one had more time [@kramer2007]. For a whole protein, reviews give 6 to 50 mistakes in 10,000 amino acids [@zaher2009].

::: example ex:g2-08-perfect-chains (How many chains have no mistake?)
Take one mistake in 2,000 amino acids. Then each one is right with a chance of 0.9995. A chain is perfect when each of its amino acids is right. For $n$ amino acids the chance is $0.9995^n$.

- beta-globin, $n = 147$: $0.9995^{147} = 0.929$
- a protein with 1,000: $0.9995^{1000} = 0.606$
- titin in muscle, about 34,350: $0.9995^{34350} = 0.0000000346$

So nearly every chain of globin is perfect, four in ten long proteins have a mistake, and there is no perfect titin in your body. Most single mistakes do little harm.
:::

::: estimate est:g2-08-price (What does one chain cost?)
Loading a tRNA spends two energy-rich phosphate bonds (@sec:the-enzymes-that-know-the-code). Each round on the ribosome spends two GTP. That makes four for each amino acid, or $4 \times 147 = 588$ for one chain of beta-globin. A peptide bond needs far less. The rest pays for speed, for direction and for being right.
:::

::: lab lab:g2-08-rare-card (Does a scarce tRNA make a slow codon?) {kind=home kit=kitchen adult=false hazard=0 minutes=50 days=1 replicates=10 control="a bag in which the right card is as common as all others, and one bag without the right card" people=none organisms=""}
*Question.* The ribosome does not call the right tRNA. It tries what comes by. How much longer must it wait when the right tRNA is half as common?

*Your prediction.* In a bag of 20 cards, 2 are right. How many draws do you need on average until a right one comes? And if only 1 of 20 is right?

*You need.* Paper, scissors, a pen, a bag that you cannot see through.

*Steps.*

1. Cut 20 equal cards. On each of them write an anticodon from 5' to 3', two cards for each of ten: CAG, GAA, GUG, CAC, AGU, AGG, CUC, CUU, AGA, GCC.
2. The codon on the table is 5'-CUG-3'. Its right anticodon is 5'-CAG-3'. Put all cards into the bag.
3. Shake, draw one card without looking, and test it against the codon. A wrong card goes *back into the bag*. Count the draws until CAG comes. Stop at 100.
4. Do this ten times. Shake each time.
5. Take one CAG card out and put in a third GAA card. Do ten more runs. This is the scarce tRNA.
6. The control: take the last CAG card out and put in a GUG card. Do two runs. What should happen?

*What to do with the numbers.* Take the mean of each set of ten. If the share of right cards is $s$, you expect $1/s$ draws: 10 for two cards of 20, and 20 for one. Single runs differ much, so show all ten as dots on a line.

*What could be wrong.* A bent card is felt with the fingers. Too little shaking brings the same card back. Ten runs are few, so your two means may lie close together.

*What next.* Add the rule "one wrong card in 50 is accepted by mistake". In which bag do more mistakes happen, and why?

::: safety
Cut away from your fingers. The cards go into the waste paper.
:::
:::

::: check chk:g2-08-which-site
A drug blocks step 3 and nothing else. What sits in the A site and what in the P site when the ribosome stops?
:::
