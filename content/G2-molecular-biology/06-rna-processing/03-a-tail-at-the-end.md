---
title: A tail at the end
---

Take a glass tube with cellulose powder on which short strands of T are fixed. Pour the whole RNA of a cell through it. Nearly everything runs out at the bottom, for most of the RNA of a cell belongs to ribosomes. A small part stays in the powder. Wash with a warm liquid that has little salt, and it comes off. You are holding the messages.

The powder fished them by their ends. At the 3' end of most messages of animals and plants stands a long row of A's, and T pairs with A.

## Look for the template

Where does this row come from? The first guess is the DNA: at the end of the gene there would be a row of T's in the template strand. Look and see. This is the end of the human beta-globin gene, and the DNA behind it [@ensembl2026]. The bar marks the place where the finished message ends.

`5'-AATAAAAAACATTTATTTTCATTGCAA | TGATGTATTTAAATTATTTC-3'`

There is no long row of A's behind the bar. The DNA goes on with other letters. So the tail has no template. It is put on by an enzyme, as the cap is.

::: definition def:g2-06-tail (Poly(A) tail) {lean="none: a term of chemistry and biology"}
The **poly(A) tail** is a row of adenosines at the 3' end of a message. An enzyme adds them one after another to the finished 3' end, with no template.
:::

## A signal, a cut, a row of A's

Something in the RNA must say where the tail goes. Nicholas Proudfoot and George Brownlee laid the ends of six messages under each other, from rabbit, human, mouse and chicken. All had the letters AAUAAA, about 20 bases before the tail [@proudfoot1976]. You can see them in the line above, as AATAAA in the DNA. @fig:g2-06-tail-strip shows what happens there.

::: mechanism mech:g2-06-tailing (How the end of a message is made)
1. **Copy too far.** The polymerase copies the signal and runs on. A group of proteins holds the signal AAUAAA and a second, less strict stretch further on.
2. **Cut, and add A's.** One of the proteins cuts the RNA, mostly 10 to 30 bases behind the signal [@beaudoing2000]. An enzyme, poly(A) polymerase, takes ATP and joins AMP to the new 3' OH group, again and again. Two phosphates leave each time.
3. **Cover.** Proteins that hold rows of A sit down on the tail. The message has both its ends.

::: figure fig:g2-06-tail-strip {fig=g2-06-tail-strip width=1 alt="Three panels. Panel a: a plum polymerase on double blue DNA at the right, and an orange RNA with a black cap that leaves it to the left. The RNA carries the letters A A U A A A, and behind them a dashed line marks the cut. Panel b: the RNA ends at the cut. A grey enzyme stands at its 3' end and has added four letters A; the polymerase runs on with the rest of the RNA. Panel c: the finished RNA has a cap at its 5' end, the signal, and a row of letters A at its 3' end."}
Three pictures of the end of a message. The distances are not to scale: between the signal and the cut there are 10 to 30 bases, and a tail has many more A's.
:::
:::

::: evidence ev:g2-06-signal-test (Does AAUAAA matter, or does it only happen to be there?)
*Question.* Six messages share AAUAAA. Does the cell need it, or have related genes kept it by chance?

*Predictions.* If the signal sets the place, then a loss of bases between the signal and the old end will move the end. If the signal itself is lost, no end will be made there.

*Method.* Molly Fitzgerald and Thomas Shenk made small deletions near the end of a gene of a monkey virus and looked at the RNA in infected cells [@fitzgerald1981].

*Control.* The virus with no deletion.

*Result.* With the signal present and bases behind it lost, tails still formed, 11 to 19 bases behind the signal. The end had moved along. With the signal lost, no tail formed at this place.

*Rules out.* That the cell measures from the start of the gene, or that it needs the exact old sequence at the cut.

*Open.* The signal is not all of it. In a count of human messages, a good part had a variant of the six letters [@beaudoing2000], and AAUAAA also stands in places where nothing is cut.
:::

## What the tail is good for

::: evidence ev:g2-06-tail-lasts (What happens to a message without a tail?)
*Question.* Does the tail help a ribosome, or does it help the message to last?

*Predictions.* If the tail is needed for each round of translation, a message without it works badly from the first hour. If it protects, both messages start equally well and one of them fades.

*Method.* Georges Huez and co-workers took globin messages, removed the tails of some, and injected both kinds into egg cells of a frog. They followed how much globin was made [@huez1974].

*Control.* The same message with its tail.

*Result.* At the start both gave globin at the same rate. After some time, the message without a tail made much less.

*Rules out.* That a tail is needed for every round of translation in these cells.

*Open.* What takes the message apart, and why a tail holds it off.
:::

So the tail gives a message time. It is worn away slowly in the cytoplasm, and Chapter 10, Gene control in bacteria, works with the half-life of messages. The two ends also work together. In a test tube with proteins of yeast, a third protein bridged the one on the cap and the one on the tail. The message closed to a ring that a microscope could see [@wells1998]. Whether most messages in a living cell are rings at any moment is still being studied.

::: example ex:g2-06-tail-length (How long is a tail?)
In two lines of cultured cells, one human and one of the mouse, the middle value of the tail length was between 50 and 100 A's [@chang2014]. *What share of a beta-globin message is tail, if it has 75 A's?*

The copied part has 628 bases. The share is $75/(628 + 75) = 0.107$, about a tenth.
:::

::: check chk:g2-06-tail-and-signal
A deletion takes away 8 of the 21 bases between the signal and the old end of beta-globin. What do you expect for the place of the cut and for the length of the message without its tail?
:::

::: check chk:g2-06-poly-t-column
You pour the RNA of *Escherichia coli* through the powder with the rows of T. Almost nothing stays. Give one reason, and say why this does not prove that bacteria have no messages.
:::
