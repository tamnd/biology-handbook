---
title: Cut into pieces of twenty-two
---

A double strand has its letters turned inwards. So how does it find a message? The first answer came from plants, and it lay at the bottom of a gel, where the small things run and few had looked. Andrew Hamilton and David Baulcombe in Norwich used gels made for small things. In plants with a silent gene they found a band of RNA with about 25 letters. It paired with the message of the silent gene. In plants where the same gene was active there was no such band [@hamilton1999].

A piece of 25 letters is far too short to make a protein. But it is long enough to know a message.

::: example ex:g2-12-how-long-is-enough (How many letters pick out one message?)
A cell has perhaps 10,000 kinds of message with 2,000 letters each, together 20 million letters. (Round, made-up numbers.) *How long must a piece be to find one place among them?*

With four letters there are $4^{n}$ different pieces of length $n$. For a match by chance to be rare, $4^{n}$ must be much larger than 20 million. We have $4^{12} = 16777216$ and $4^{16} = 4294967296$. A piece of 12 letters would find about one chance match. A piece of 16 letters would find one in about 200 such cells. *Think about it.* Real messages are not random, so this is a rough guide. But 21 letters are plenty if all of them must pair.
:::

## From a long strand to short ones

The next step was taken in glass. Phillip Zamore, Thomas Tuschl, Phillip Sharp and David Bartel worked with an extract of fly embryos (*Drosophila melanogaster*), in which RNA interference goes on without living cells [@zamore2000]. They put in long double-stranded RNA with a radioactive mark. It came out in pieces of 21 to 23 letters. This happened with both strands, and no message was needed for it.

And the message? It was cut too. The cuts lay only in the part that had the same sequence as the double strand, and they were 21 to 23 letters apart.

@fig:g2-12-dicer-strip shows the four steps as we know them now.

::: mechanism mech:g2-12-interference (From a double strand to a cut message)
1. **Cut into pieces.** An enzyme called Dicer takes hold of the end of the double strand, measures, and cuts both strands. Then it does the same again.
2. **Load a piece.** A second protein, Argonaute, takes up one of the short double pieces.
3. **Keep one strand.** The other strand is thrown out. The strand that stays is the *guide*. Its letters now lie open.
4. **Find and cut.** A message that pairs with the guide is cut in the middle of the paired part. The two halves fall off and are broken down. Argonaute keeps its guide and can cut again.

::: figure fig:g2-12-dicer-strip {fig=g2-12-dicer-strip width=1 alt="Four panels. Panel a: a plum protein, Dicer, sits at the end of a long double strand of RNA; three short double pieces lie at the left. Panel b: a second plum protein, Argonaute, holds one short double piece. Panel c: one strand of the piece leaves Argonaute, and the other stays in it. Panel d: the strand in Argonaute is paired with a long message, and the message has a gap at this place."}
The four steps. The strand that pairs with the message is drawn paler. In (d) the dashed line is the place of the cut.
:::
:::

::: definition def:g2-12-sirna (Small interfering RNA) {lean="none: a term of biology"}
A **small interfering RNA**, or siRNA, is a piece of 21 to about 25 letters that is cut from a longer double-stranded RNA and that guides a protein to messages with the matching sequence.
:::

The one that cuts the double strand got its name from Emily Bernstein and co-workers in 2001. They called it **Dicer**, since it chops RNA into pieces of one size [@bernstein2001]. How can an enzyme measure? Later the shape of a small Dicer, from a gut parasite, gave the answer. One end of the protein holds the end of the RNA. The cutting place is \qty{6.5}{nm} away. On a double strand of RNA this is the length of 25 letter pairs, and 25 letters is the size of the pieces that this Dicer makes [@macrae2006]. The ruler is the body of the protein. A ruler that is \qty{1}{nm} shorter would make pieces that are about 4 letters shorter.

Sayda Elbashir, Winfried Lendeckel and Tuschl then read the letters of more than 200 short pieces from the fly extract, one by one [@elbashir2001a]. Most had 21 or 22 letters, and each strand stuck out by two letters at its 3' end.

## Made to order

If the pieces are the active thing, then pieces from a bottle must work too. Elbashir and co-workers made pairs of 21 letters by chemical synthesis, with two letters sticking out at each 3' end. In the extract they cut the matching message, at one place each (@fig:g2-12-cut-in-the-middle). No long double strand was needed.

::: figure fig:g2-12-cut-in-the-middle {fig=g2-12-cut-in-the-middle width=1 alt="Two duplexes of letters. In both the target runs from 5' at the left to 3' at the right, and the guide let-7 runs below it from 3' to 5'. Panel a: all 22 letters pair, and an arrow marks the cut between the target letters opposite guide letters 10 and 11. Panel b: the three target letters opposite guide letters 9, 10 and 11 do not pair and stand off, and there is no cut."}
(a) A guide of 22 letters on a target that fits at each place. Count the letters of the guide from its 5' end, which is at the right. The cut lies opposite the bond between letters 10 and 11. (b) The same guide on a target with three changed letters in the middle. The guide is the human RNA let-7, which you will meet in the next section, and the targets are ours.
:::

The place of the cut follows a rule. Count the letters of the guide from its 5' end. The message is cut opposite the bond between guide letters 10 and 11 [@elbashir2001a]. So the machine counts from the 5' end of the guide.

In the same year the same group put such pieces into cells of mammals [@elbashir2001b]. Long double-stranded RNA in most mammalian cells sets off an alarm against viruses, and the cell stops making nearly all proteins. The pieces of 21 letters slipped under this alarm. Only the one gene went quiet. From then on anybody with a sequence could ask what a human gene does by turning it down.

## The protein that cuts

Who holds the scissors? One guess was a separate enzyme that comes when the guide has found its message.

::: evidence ev:g2-12-slicer (Is Argonaute itself the slicer?)
*Question.* Does Argonaute cut the message, or does it only hold the guide?

*Method.* Mammals have four Argonaute proteins, and they are much alike. Jidong Liu and co-workers looked at which of them can cut in cells and in extracts. Then they changed single amino acids of Argonaute2, at places where enzymes that cut RNA hold a metal ion [@liu2004].

*Control.* The other three Argonautes, which also bind the short RNAs.

*Result.* Only complexes with Argonaute2 cut the message. Changes at the suspected places left Argonaute2 able to hold its guide, but it cut no more.

*Rules out.* That a second enzyme does the cutting and Argonaute only calls it.

*Open.* Why the other three do not cut, though they hold small RNAs too.
:::

@fig:g2-12-argonaute shows this protein from its measured coordinates. **Argonaute** holds the guide along its whole length. The 5' end sits in one pocket, the 3' end in another. The letters 2 to 5 of the guide are turned out and stacked, ready to pair [@schirle2014]. They meet a message first.

::: figure fig:g2-12-argonaute {fig=g2-12-argonaute width=1 alt="A cloud of pale grey dots, the protein, about 9 nanometres across. An orange thread, the guide, winds through the middle of it, and a blue thread, the target, winds around one end of the guide, and eight short bars join the two. Three dark dots near the middle mark the amino acids that make the cut. A bar shows 2 nanometres."}
Human Argonaute2 with a guide of 21 letters and a short target, drawn from its coordinates [@schirle2014]. Each grey dot is one amino acid. The black bars are pairs between the letters 2 to 9 of the guide and the target. The numbers count the letters of the guide. The three dark dots are the amino acids that hold the metal ions for the cut.
:::

Why is one strand kept and the other thrown out? The two ends of the short piece are not alike. Where the ends are held by A with U pairs, they open with less effort than at G with C pairs. The strand whose 5' end lies at the looser end becomes the guide [@schwarz2003].

The numbers of the worms now make sense. One long double strand gives dozens of guides. Each guide serves an Argonaute that cuts one message after another [@hutvagner2002]. In worms and in plants enzymes also copy RNA and make new short RNAs from the message itself [@fire2006lecture; @tang2003].

::: pitfall pit:g2-12-guide-sense (Which strand does the work?)
The *antisense* strand pairs with the message, so it is the guide that cuts it. A guide with the letters of the message itself finds nothing there. Write the message first, from 5' to 3'. Then write its partner strand, and count from the partner's 5' end.
:::

::: check chk:g2-12-count-the-cut
A message has the piece 5'-GGAUCACUCUCGGCAUGGACGAGC-3'. A guide of 21 letters pairs with the letters 3 to 23 of this piece. Between which two letters of the piece does Argonaute cut?
:::

::: check chk:g2-12-where-does-it-stop
You add to the fly extract (a) long double-stranded RNA but no Dicer, (b) pieces of 21 letters but no Dicer, (c) pieces of 21 letters and an Argonaute that cannot cut. Is the message cut in each case? Say at which step it stops.
:::
