---
title: Short pieces on one strand
---

Close the zip of a jacket and watch the slider. It opens or closes both sides at once, and it moves one way. Now look back at the photographs of Cairns. There too, both strands of the old helix are copied close behind the place where it opens, and this place moves along.

Yet the two old strands run in opposite directions, and a new strand grows at its 3' end only. On one arm this is easy. The new strand grows the same way as the zip opens. On the other arm it must grow *away* from the opening. How can it keep up?

## The place where the helix opens

::: definition def:g2-03-replication-fork (Replication fork) {lean="none: a place on a molecule, named by its shape"}
A **replication fork** is the place where a double helix is opened and its two strands are being copied. It has the shape of a Y and moves along the DNA.
:::

An enzyme called a *helicase* sits at the fork and drives the two strands apart. It pays for this with ATP. Small proteins cover the bare strands behind it, so that they do not close again.

@fig:g2-03-fork shows how the second arm is copied. It is done in pieces.

::: definition def:g2-03-leading-and-lagging (Leading and lagging strand) {lean="none: names for two new strands at a fork"}
The **leading strand** is the new strand that grows toward the fork, in one long piece. The **lagging strand** is the new strand that is made in short pieces. Each piece grows away from the fork.
:::

At a running fork five things go on, again and again:

1. **Open.** The helicase moves on and lays bare both old strands.
2. **Lead.** On one arm a polymerase follows close behind and adds letter after letter to the same 3' end.
3. **Start again.** On the other arm a stretch of template has come free. Primase writes a new primer on it, near the fork.
4. **Fill.** A polymerase takes over the primer and grows a piece away from the fork, until it meets the piece that was made before.
5. **Join.** The RNA of the older piece is replaced with DNA, and [[dna-ligase>|ligase]] closes the nick. By then the next piece has begun.

::: figure fig:g2-03-fork {fig=g2-03-fork width=1 alt="A replication fork at two moments. The fork opens the old double helix toward the right. On the lower arm one long new strand grows to the right, toward the fork. On the upper arm the new strand is made as pieces that grow to the left, away from the fork, each from a short piece of RNA. A moment later the fork is farther right, the lower strand is longer, one more piece has started near the fork, and the oldest pieces have been joined."}
The same fork at two moments. RNA is drawn in its own colour at the start of each piece.
:::

Follow one piece from the upper drawing to the lower one. It keeps its place on the DNA. The fork moves away from it.

::: definition def:g2-03-okazaki-fragment (Okazaki fragment) {lean="none: a piece of DNA named by how it is made"}
An **Okazaki fragment** is one of the short pieces of DNA in which the lagging strand is made. In bacteria it is 1,000 to 2,000 nucleotides long, in yeast and in animals about 100 to 200 [@smithwhitehouse2012].
:::

::: example ex:g2-03-count-fragments (How many pieces?)
Take \qty{1500}{nt} for one piece in *E. coli*. The two forks together make one lagging strand as long as the chromosome. So there are $4639221/1500 = 3090$ pieces in one round of copying.

A fork passes about 970 pairs in a second (you will work this out in @sec:where-copying-begins). So each fork begins a new piece every $1500/970 = 1.55$ seconds.
:::

## Catch them while they are short

How do you find something that lasts for a few seconds? Reiji Okazaki, Tsuneko Okazaki and co-workers in Nagoya marked the DNA for a short time and stopped the cells at once.

::: evidence ev:g2-03-pulse-and-direction (Is new DNA made in pieces, and at which end does a piece grow?)
*Question.* Does DNA first appear as long strands or as short pieces? And at which end does a new piece get longer?

*Method.* *E. coli* got radioactive thymidine for ten seconds, at 20 °C, where the cells work slowly. Then all work was stopped with ice and poison. The DNA was parted into single strands with alkali and sorted by length in a centrifuge [@okazaki1968]. For the second question cells with the virus T4 got one label for minutes and another, ³H, for the last six seconds, at 8 °C. An enzyme that eats a strand from its 3' end was then let loose on the short pieces [@okazaki1969].

*Control.* Other cells got the same ten seconds of label, then plain thymidine for two or for twenty minutes. If the short pieces are on their way to long DNA, their label must move into long DNA.

*Result.* After ten seconds the label sat in pieces of 1,000 to 2,000 nucleotides. After the plain food it sat in long strands [@okazaki2017]. In the second experiment the enzyme set the ³H free at once, before most of the older label. So the youngest letters are at the 3' end.

*Rules out.* A copy in two unbroken strands, with one of them growing at its 5' end. No enzyme for that is needed.

*Open.* All of the early label was in short pieces, and not half of it, as our drawing would lead you to expect. Part of the answer came later. Cells cut out some wrong building blocks soon after copying, and this breaks the leading strand here and there.
:::

The third test took the joining enzyme away. The virus T4 brings its own ligase into the cell. Kazunori Sugimoto, Tsuneko Okazaki and Reiji Okazaki used a mutant of the virus whose ligase fails in the warmth. At 30 °C the short pieces were joined. At 43 °C they piled up [@sugimoto1968]. So the pieces are real steps on the way, and ligase ends the step.

A mutant also showed the job of [[dna-polymerase|DNA polymerase]] I. Paula De Lucia and John Cairns found a mutant of *E. coli* with less than a hundredth of the usual activity of this enzyme, the one from Kornberg's tube [@delucia1969]. It lives and copies its DNA. But its short pieces stay apart for longer. So another enzyme, DNA polymerase III, copies the chromosome, and polymerase I takes out the primers and fills the gaps [@okazaki2017].

## The two arms work side by side

The name "lagging" suggests a strand that falls far behind. It does not. At any moment it is behind by about one piece, that is by a second or two. In the cell the polymerases of both arms are held together near the fork, and they move with it. The template of the lagging arm hangs out as a loop, which grows with each piece and is let go when the piece is done [@alberts2023]. Volume G9 takes this machine apart.

::: pitfall pit:g2-03-both-five-to-three (Both new strands grow from 5' to 3')
The most common mistake in an exam is an arrow at the wrong end of the lagging strand. *Each piece* has its arrow at its 3' end and points away from the fork. The *strand as a whole* gets longer toward the fork, because each new piece starts nearer to it. Draw the arrows on the pieces and not on the strand.
:::

::: check chk:g2-03-label-the-fork
Draw a fork that opens to the right. The upper old strand has its 5' end on the left. On which arm is the leading strand? Mark all ends of both new strands.
:::

::: check chk:g2-03-no-ligase
A cell has no working ligase for ten minutes. What do you find when you part its new DNA into single strands and sort them by length? Which strand is more affected?
:::

::: check chk:g2-03-longer-pulse
Why did the first pulse last ten seconds and not ten minutes? What would you see after ten minutes?
:::
