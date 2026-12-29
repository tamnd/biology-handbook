---
title: Four letters and their room
---

Two hundred megabytes of files, thirty-five of them, lay in a laboratory near Seattle in 2018. They were not on a disk but at the bottom of a small tube, as DNA: more than thirteen million short pieces with letters in an order that a computer had chosen. A machine read the letters back, and every file came back without a mistake [@organick2018]. So DNA can hold a text of our own. How much can it hold at most?

## Count the sequences

Start small. One base can be A, C, G or T: four sequences of length one. For length two, each of the four can be followed by each of the four. That makes sixteen, and panel (a) of @fig:g2-02-rooms shows them all. With each further base the number is multiplied by four.

::: figure fig:g2-02-rooms {fig=g2-02-rooms width=1 alt="Panel a: a square of four rows and four columns with the sixteen sequences of two bases, from AA to TT. Panel b: the number of sequences, on a scale with equal steps for equal factors, against the length from 0 to 20 bases. The dots lie on a straight line from 1 to about a million million. A dashed line marks the length of the human genome. The dot at 16 is the first one above it."}
(a) All sequences of two bases. (b) How many sequences there are of each length. The dashed line is the number of pairs in one human genome, $3.055 \times 10^9$ [@nurk2022]. From a length of 16 on, there are more sequences than places in the genome.
:::

To compare DNA with a disk we need a common measure. The *bit* is the amount that one answer to a yes-or-no question gives. One bit tells apart two messages, two bits four, and $k$ bits $2^k$. Eight bits are a byte.

::: proposition prop:g2-02-two-bits (Room for two bits in a base)
Suppose that a strand is built from four kinds of base and that each order is allowed. Then there are $4^n$ different sequences of $n$ bases, and such a sequence can hold at most $2n$ bits.
:::

::: proof
*The count.* We go up in length. For $n = 1$ there are 4 sequences. Suppose that there are $4^n$ sequences of length $n$. Each sequence of length $n + 1$ is one of these with one of four bases added at its end, and two such sequences are the same only if both parts are the same. So there are $4^n \times 4 = 4^{n+1}$ of them. This holds for each step, and so for each length.

*The bits.* To hold $k$ bits, the sequences must stand for $2^k$ different messages. Two messages must not have the same sequence, or else nobody could tell them apart. So there must be at least as many sequences as messages:
$$ 2^k \le 4^n = 2^{2n}. $$
Therefore $k \le 2n$. The bound can be reached: let A, C, G and T stand for 00, 01, 10 and 11, and each base holds exactly two bits.
:::

The proof is about counting, and a computer program can check it to the last step. It cannot check the two assumptions in the first sentence, for they belong to chemistry. Are there four kinds of base? Some carry a small group more, and cells use that. Is each order allowed? We saw a reason to think so: all pairs have the same shape.

## What the second strand is good for

A piece of double helix with $n$ pairs has $2n$ bases. Can it hold $4n$ bits?

No. When the first strand is written, the second is fixed. It adds no new message. But the second strand is a full copy of the message, in other letters. If a base on one strand is damaged, its partner still says what it was, and the cell can put it right. It follows from the pairs.

::: example ex:g2-02-human-genome-bytes (How many bytes fit in a human genome?)
One set of human chromosomes with an X has $3.055 \times 10^9$ pairs [@nurk2022].

*Bits.* At two bits for each pair, $3.055 \times 10^9 \times 2 = 6.11 \times 10^9$ bits.

*Bytes.* Divided by eight, $6.11 \times 10^9/8 = 7.64 \times 10^8$ bytes. That is 764 megabytes, a little more than an old compact disc holds.

*What the number means.* It is the size of the empty page, an upper limit for what this DNA can say. Long stretches of the genome repeat the same words, and for much of it nobody knows a use.
:::

The files of 2018 did not reach the limit. The writers stored 1.10 bits in each base, or 0.81 if you count the short labels at the ends of each piece that were needed to find it [@organick2018]. Part of the room was spent on repeating the message in a clever way, so that mistakes could be repaired.

## How long is an address?

Now you can answer the last question of your predictions. A protein, or a short strand made in a laboratory, looks for one place in the human genome. How long must the sequence be, so that it stands there only once?

If the letters came in random order, each of the $4^n$ sequences would be expected equally often. One strand of the genome has about $3.1 \times 10^9$ places. For $n = 10$ there are $4^{10} = 1048576$ sequences, so each one is expected about 3,000 times. For $n = 16$ there are $4^{16} = 4294967296$, more than there are places, and a given sequence is expected less than once.

::: check chk:g2-02-six-letters
How often do you expect the sequence GAATTC in the genome of *Escherichia coli* with 4,639,221 pairs, if the letters came in random order and all four were equally common?
:::

So an address of 16 letters is about the least, or 17 if both strands are searched. A real genome is not random, and some words stand in it a million times. So people check a short strand against the whole sequence.

::: check chk:g2-02-room-for-a-name
You want to give each of the 8,000 million people on Earth a DNA name of their own, all of the same length. How many bases does each name need at least?
:::
