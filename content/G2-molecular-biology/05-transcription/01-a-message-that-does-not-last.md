---
title: A message that does not last
---

A small tube comes out of the centrifuge after 36 hours at 37,000 turns in a minute. It holds a clear solution of caesium chloride and, somewhere in it, two thin bands that nobody can see. Somebody pierces the bottom of the tube, and drop after drop falls into a row of small glasses. The first drops are heavy, the last are light. Each glass then goes under two instruments. One tells how much RNA there is in all. The other counts the rays of ³²P, and this label is only in the RNA that was made after a phage came in.

In this row of glasses lay the answer to a question about the [[ribosome]], a body of RNA and protein on which proteins are made.

## A fault in a good idea

In the 1950s an idea was common that sounds sensible: one gene, one kind of ribosome, one protein. The RNA of the ribosome would be the copy of the gene. A cell that makes a thousand proteins would hold a thousand kinds of ribosomes.

Three things did not fit. The RNA in all ribosomes of a cell has much the same size and nearly the same composition, though genes differ widely in both. It is stable: once made, it stays for generations. And after a phage enters, new proteins appear within minutes, while the cell makes hardly any new ribosomal RNA.

Yet some RNA is made then. Elliot Volkin and Lazarus Astrachan had seen it in 1956, a small part that is made and lost again. Its composition was like that of the DNA of the phage and not like that of the cell [@volkin1956]. The authors could not say what it was for.

## Three models and their predictions

Brenner, Jacob and Meselson wrote down three models before they told their result [@brenner1961].

1. *New machines.* The genes of the phage make new ribosomes, each kind for one protein.
2. *No machine between.* The phage proteins are made on the DNA itself. The new RNA has no part in it.
3. *A messenger.* A ribosome has no orders of its own. The gene makes an RNA that goes to a ribosome that is already there, gives its order, and is lost after a while.

The trick was to make *old* and *new* differ in weight. Chapter 3, Copying DNA, tells how Meselson and Franklin Stahl had done this with DNA two years earlier. The [[density-gradient|density gradient]] of the caesium chloride lets each body float at the height of its own density.

::: evidence ev:g2-05-old-ribosomes (Whose ribosomes carry the RNA of the phage?)
*Question.* Does the new RNA that a phage brings about lie in new ribosomes, or on old ones?

*Method.* *E. coli* grew on food with the heavy atoms ¹⁵N and ¹³C, so all its ribosomes were heavy. Phage T4 was let in, and the cells were moved to light food. From the second to the seventh minute there was ³²P in the food, which marks new RNA. The authors then opened the cells and spun the ribosomes in caesium chloride [@brenner1961].

*Control.* A fifty-fold excess of unlabelled light cells was mixed in before the cells were opened. Their ribosomes showed in the same tube where light ribosomes lie. In a test without phage, heavy and light cells were mixed and opened together, and gave two separate sets of bands. So ribosomes do not swap their parts in the tube.

*Result.* The new RNA lay with the *heavy* ribosomes. At the place of the light ones there was no peak of it (@fig:g2-05-old-ribosomes).

*Rules out.* Model 1: no new ribosomes were made for the phage. When ³⁵S was given in the first two minutes, the new protein was found on the old ribosomes as well. That rules out model 2.

*Open.* The labelled RNA is a mixture. The tube does not show that one certain RNA gives one certain protein.
:::

::: figure fig:g2-05-old-ribosomes {fig=g2-05-old-ribosomes width=1 alt="Two graphs side by side, with drops from the tube on the horizontal axis, heavy at the left and light at the right. A grey hill at the right in both is the light ribosomes. In graph a, what was expected if ribosomes were new, the orange line of the new RNA has its hill in the same place. In graph b, what was seen, the orange hill stands at the left, at the place of the old heavy ribosomes."}
What model 1 predicts (a) and what was seen (b). A sketch after the sixth figure of the paper of 1961 [@brenner1961]. The heights are not to scale.
:::

This answers your first prediction. The machines are old, and they take what they are given.

## How long is a short life?

The same paper has a second test. Infected cells got uracil with ¹⁴C from the third to the fifth minute. Uracil is the base that only RNA has. Then came a large excess of unlabelled material, so that new RNA carried hardly any label from then on. Sixteen minutes later the label in the RNA on the ribosomes had fallen fourfold.

::: example ex:g2-05-fourfold (How long does half of it last?)
A fourfold fall is two halvings, since $2 \times 2 = 4$. Two halvings in 16 minutes give a [[half-life]] of $16/2 = 8$ minutes.

This is an upper limit. The excess does not stop the label at once, and pieces of old RNA are used again. So the true life was shorter.
:::

François Gros and co-workers found the same kind of RNA at the same time in cells *without* any phage [@gros1961]. So it was no trick of a virus. In 2002 Jonathan Bernstein and co-workers measured thousands of genes of *E. coli* K-12 at once. About 80 percent of their messages had half-lives between 3 and 8 minutes [@bernstein2002]. Chapter 10, Gene control in bacteria, works with such numbers.

::: definition def:g2-05-messenger (Messenger RNA) {lean="none: a term of molecular biology"}
A **messenger RNA** is an RNA that is copied from a gene and gives the order of the amino acids in a protein to the ribosomes that make it.
:::

We also call it a *message*, for short. The word is a figure of speech. Nobody writes it and nobody reads it. An enzyme joins units in an order that the DNA sets, and a ribosome joins amino acids in an order that the RNA sets. The making of RNA along DNA is called [[transcription>]], and the making of protein along RNA is [[translation>]].

## Much made, little there

One number in the paper surprises. The authors reckoned that messenger RNA is at most 4 percent of all the RNA in a cell. The rest is mainly the RNA of the ribosomes, and transfer RNA, which brings the amino acids (Chapter 8, Translation).

Yet a label of ten seconds goes to messages in large part. How can a thing be made so much and be there so little? Because it does not stay. A shop that sells its bread within an hour can bake all day, and there are never many loaves on the shelf. For the same reason nobody had seen the messages before. Whoever asks what a cell *contains* finds ribosomes. Whoever asks what it *makes in this moment* finds messages.

::: misconception mis:g2-05-most-rna (Most of the RNA in a cell is messenger RNA)
Books talk mostly about messages, and so it sounds. But messages are a few percent of the RNA, as @sec:a-message-that-does-not-last shows. The bulk is the RNA of the ribosomes, which is made from its own genes and is never turned into protein.
:::

## The message fits the DNA of the phage

One link was still missing. An RNA with the *composition* of the phage DNA need not have its *sequence*. In 1961 Benjamin Hall and Sol Spiegelman tested it [@hall1961]. Warm DNA until its two strands part, and let it cool slowly with RNA beside it. Two strands join only where long stretches pair, base by base. This joining of two strands that were apart is *hybridisation*. The RNA made after an attack of phage T2 joined with DNA of T2. With DNA of other kinds it did not.

So the message is built along the DNA of the gene, letter by letter. DNA has two strands, though. Which one is copied?

::: check chk:g2-05-light-ribosomes
Suppose that the new RNA had been found with the *light* ribosomes only. Which model would have stood, and what would that say about the bread of the baker?
:::

::: check chk:g2-05-stable-and-short
A cell has 100 units of RNA. Of these, 96 are stable and 4 are messages. A student gives a label for ten seconds and finds a large part of it in the messages. Why is there no contradiction?
:::

::: check chk:g2-05-carrier
Why did the authors mix in light cells without label, although they wanted to study the heavy ones?
:::
