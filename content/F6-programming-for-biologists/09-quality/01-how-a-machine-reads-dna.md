---
title: How a machine reads DNA
---

Phage lambda has a head, a tail and no way to feed itself. It lands on a bacterium and sends in its DNA, and the bacterium builds new phages from it.

Here is what you need from Chapter 8, Sequences. [[dna>|DNA]] is a long, thin molecule with a row of small parts along it, the bases. There are four kinds, called A, C, G and T, and their order carries the information, as the order of letters does in a word. A second thread lies beside the first, and the bases touch in pairs: A stands opposite T, and C stands opposite G. So each thread holds the information for the other. On paper we write the order down as [[sequence-as-text]], one letter for each base.

A base is a few atoms wide. No light microscope shows it. So how does a machine read it?

## Pictures in rounds

The machine does not look at one long thread from end to end. First the DNA is cut into short pieces. Each piece is fixed to a plate of glass and copied where it stands, until up to 1,000 equal copies are crowded into one tiny spot [@schirmer2015]. A spot is about a thousandth of a millimetre wide [@bentley2008], and there are millions of them. The copies shine together, and one would be too faint.

Then the reading begins. The machine reads by building: it lets a new partner thread grow along each copy, one base in each round. @fig:f6-09-pictures-in-rounds shows the steps.

::: mechanism mech:f6-09-pictures-in-rounds (One round, one letter)
1. **Add.** The machine washes four coloured building parts over the glass, one colour for each of A, C, G and T. The part that fits the next letter binds, and a small block on it stops the thread, so that one part is added and no more.
2. **Take a picture.** A laser lights the glass. Each spot shines in the colour of the part that was added.
3. **Clean.** The dye and the block are taken off, and the next round can start.
4. **Many rounds later.** In some copies a round has failed, or two parts were added in one. These copies are now a step behind or ahead, and the spot shows a mixture of colours.

::: figure fig:f6-09-pictures-in-rounds {fig=f6-09-pictures-in-rounds width=1 alt="Four panels, each with three copies of one piece of DNA on a plate of glass, a new strand growing beside each, and the light of the spot below. Round 1: a coloured A sits beside the first letter, T, of each copy. Picture: the spot has the colour of A. Clean: the dyes are gone. Many rounds later: two copies are at the letter C, the third is one step behind at G, and the spot shows two colours."}
Reading by building. Three copies stand for the many hundreds in a real spot. In the last panel one copy has fallen a step behind, and it adds the wrong colour to the light.
:::
:::

## From light to letter to doubt

Now do the work of the machine by hand, on four rounds of one spot, an example with made-up numbers. Each number is the share of the light, in percent, that has the colour of the letter.

| Round | A | C | G | T | Your letter | Your doubt |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2 | 1 | 1 | 96 | T | almost none |
| 40 | 3 | 91 | 4 | 2 | C | small |
| 120 | 12 | 5 | 74 | 9 | G | some |
| 150 | 41 | 8 | 38 | 13 | A | large |

You write one letter in each row, but the four letters do not deserve the same trust. In round 150 the light is almost as much G as A. If you write a bare A, you throw this knowledge away. So the machine writes the letter and puts the doubt beside it, for each letter of each spot.

The row of letters from one spot is a **sequencing read**: the text that a machine gives for one piece of DNA, as far as it has read it. We say "read" for short.

A read is a measurement. Between the bases in the drop and the letters in the file lie the faults of the chemistry, of the light and of the copying.

Our data are the first 1,000 reads of a public file. The laboratory took DNA of phage lambda, grown in the bacterium *Escherichia coli*, as a control for a new method [@foley2023]: a sample whose answer you know. The machine read each piece from both ends. We have the reads of the second end, 154 letters each. In machines of that kind the second read tends to have more faults than the first [@schirmer2015], so there will be something to find.

::: check chk:f6-09-copies
Why does the machine make hundreds of copies of each piece, and which new kind of fault do the copies bring with them?
:::
