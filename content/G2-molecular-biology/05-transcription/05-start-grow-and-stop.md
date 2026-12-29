---
title: Start, grow and stop
---

Take one molecule of RNA polymerase and hold it fast. Pull gently on the DNA that runs through it, and measure where it stands, to about the width of one atom. In 2005 Elio Abbondanzieri and co-workers did this with focused light as the hand that holds. The enzyme did not glide. It moved in jerks of \qty{0.37}{nm}, give or take 0.06 [@abbondanzieri2005]. Within the error that is the distance from one base pair to the next, \qty{0.34}{nm}.

So the enzyme walks from pair to pair, one unit of RNA for each step. @fig:g2-05-strip follows it from the promoter to the end of a gene.

## Six steps

::: mechanism mech:g2-05-six-steps (One gene is transcribed)
1. **Find.** The polymerase with sigma slides and jumps along the DNA and stays where the boxes fit. The DNA is still closed.
2. **Open.** The two strands come apart from the -10 box to a few letters after the start. The template strand slips into the active site. The fuel for this is no ATP. The many contacts of protein and DNA pay for it.
3. **False starts.** Two units pair with the template and are joined. The RNA grows, but the enzyme still holds the boxes. Mostly it lets a short RNA go and begins again.
4. **Leave.** One RNA grows long enough. The grip on the promoter breaks, and the enzyme moves on. Sigma falls off, now or a little later.
5. **Grow.** The opening moves along with the enzyme. In front the strands part, at the back they close, and the RNA comes out through a channel.
6. **Stop.** At a certain sequence the enzyme halts, the RNA slips out, and the DNA closes.

::: figure fig:g2-05-strip {fig=g2-05-strip width=1 alt="Six rows, one below the other, each with the same blue DNA. Row 1, find: a plum polymerase with dark sigma sits on two pale boxes, the DNA is closed. Row 2, open: the two strands part at the start. Row 3, false starts: two very short orange pieces fall out. Row 4, leave: the polymerase moves to the right with a longer RNA, and sigma stays behind. Row 5, grow: it is further to the right with a long RNA. Row 6, stop: the RNA has a small hairpin at its end and is free, and the DNA is closed."}
From the first contact to the last letter. A drawing, not to scale. A real gene is many times longer than the polymerase.
:::
:::

## The opening

::: definition def:g2-05-bubble (Transcription bubble) {lean="none: a term of molecular biology"}
The **transcription bubble** is the short stretch of DNA inside an RNA polymerase in which the two strands are apart.
:::

In a structure of the enzyme of *E. coli* at a promoter the bubble was 14 letters long [@zuo2015]. In the bubble the end of the RNA pairs with the template. This helix of RNA and DNA has only eight or nine pairs, and Evgeny Nudler and co-workers showed that it holds the whole machine together [@nudler1997]. When it is weak, the enzyme lets go easily.

## Why so many false starts?

In the third step the front of the enzyme goes on along the template, and its back does not leave the promoter. The DNA in between must go somewhere. Andrey Revyakin and co-workers watched single molecules and found that the enzyme stays in its place and *pulls the DNA in*, like a fisher with a rope [@revyakin2006]. The bubble grows, and the loose strands are crumpled inside. This stores a tension. Either the short RNA falls out and the DNA springs back, or the grip on the boxes breaks and the enzyme is free. Scott Goldman and co-workers found that the short RNAs, 2 to 15 units long, are made in living bacteria too, and not only in test tubes [@goldman2009].

## How fast does it go?

Manlu Zhu and co-workers measured the time from the call for a gene to its first finished message. For *lacZ* in cells of *E. coli* K-12 on glucose at \qty{37}{°C} they found 47.7 letters in a second [@zhu2019]. When the food was so poor that the cells grew at the slowest rate of the study, it was 25.8. A piece of RNA for the ribosome itself, which no ribosome reads, was made nearly twice as fast as two messages [@vogel1994].

::: example ex:g2-05-time-for-lacz (How long does one message take?)
The protein LacZ has 1,024 amino acids. The part of the gene that codes for them has $1024 \times 3 = 3072$ letters.

*On glucose.* $3072/47.7 = 64.4$ seconds.

*In the poorest food.* $3072/25.8 = 119$ seconds.

*The ribosome behind.* In the same cells on glucose a ribosome joined 16.0 amino acids in a second. It needs $1024/16.0 = 64$ seconds.
:::

The polymerase and the ribosome go through the gene at the same pace. Can this be chance?

## Ribosomes on the heels of the polymerase

In 1970 Oscar Miller, Barbara Hamkalo and Charles Thomas opened fragile cells of *E. coli* so gently that the DNA spilled out with all that hung on it. In the electron microscope they saw thin threads with side branches. The thread was DNA. The branches were messages, still tied to it and strung with ribosomes, and they grew longer along the gene [@miller1970].

A message grows from its 5' end, and a ribosome begins near the 5' end. So in a bacterium, where no wall stands between, the ribosome can begin while the rest of the message is not yet made. Sergey Proshkin and co-workers found that the first ribosome sets the pace [@proshkin2010]. The polymerase tends to halt and to slip back by a few letters. A ribosome close behind it leaves no room to slip back. When the ribosomes are slowed, the polymerase slows too.

In a cell with a nucleus this is not possible: messages are made in the nucleus and used outside it.

## How it knows where to stop

It does not know. Something in the RNA makes it halt. @fig:g2-05-terminator shows the end of the message of *lpp*. Read the letters from the 5' end. AUGGCGCAC is followed by three letters, and then comes GUGCGCCAU. The second word is the first one read backwards with each letter exchanged for its partner. So the RNA can fold back on itself and pair. This shape is called a *hairpin*, with a *stem* and a *loop*. After it stands a run of U.

::: figure fig:g2-05-terminator {fig=g2-05-terminator width=1 alt="Panel a: lettered bases of an RNA. From the 5' end the letters AAAA lead to a stem of nine pairs, AUGGCGCAC going up on the left and GUGCGCCAU going down on the right, with the loop AUU on top. After the stem come seven letters U to the 3' end. Panel b, two small drawings. Above, a plum polymerase on open DNA with an orange RNA whose last part pairs with the lower strand. Below, a hairpin has formed at the back of the polymerase, the DNA is closing, and an arrow shows the RNA leaving."}
(a) The last letters of the message of *lpp*, from the genome of K-12. How many U it ends with can differ from molecule to molecule. (b) What the hairpin does to the polymerase. A drawing, not to scale.
:::

::: definition def:g2-05-terminator (Terminator of transcription) {lean="none: a term of molecular biology"}
A **terminator of transcription** is a stretch of DNA at the end of a gene, or of a group of genes, at which RNA polymerase stops and lets the RNA go. It works through the RNA that has been made from it.
:::

Ivan Gusarov and Nudler took the last steps apart, one at a time [@gusarov1999].

1. The run of U makes the enzyme pause. A pair of U with the A of the template is the weakest of all pairs here.
2. The pause gives the hairpin time to close. It forms at the mouth of the RNA channel and reaches into it.
3. The closing hairpin tears away the first four or five of the eight or nine pairs that hold the RNA.
4. What is left is a few weak pairs of U with A. The RNA slips out.

Both parts are needed. Keith Wilson and Peter von Hippel found that a stable hairpin with too few U behind it does not end the RNA well, and neither does a run of U with a weak hairpin [@wilson1995].

*E. coli* has a second way. Jeffrey Roberts, in the same room in which sigma was found, met a protein that ends messages, and named it rho [@roberts1969]. Rho takes hold of an RNA on which no ribosome sits, runs after the polymerase with ATP as fuel, and takes the RNA away. So a message that nobody translates is often cut short.

::: misconception mis:g2-05-stop-codon-stops (The stop codon ends the message)
Both are ends, and so they are mixed up. A stop codon ends the *protein*, and the ribosome lets go there. The polymerase runs through it without notice (@sec:start-grow-and-stop). In *lpp* the last coding word ends at place 272, the stop codon follows, and the message goes on for nearly 50 letters to its terminator.
:::

::: check chk:g2-05-bubble-back
At what place of the gene are the two strands of DNA apart while the polymerase is in the middle of it? What has become of the opening at the promoter?
:::

::: check chk:g2-05-no-hairpin
A mutation changes four letters in the right half of the stem of the *lpp* terminator. What do you expect? Which second mutation could repair it?
:::

::: check chk:g2-05-ribosome-first
A drug stops ribosomes on the message at once. Name two things that may happen to the polymerase in front of them.
:::
