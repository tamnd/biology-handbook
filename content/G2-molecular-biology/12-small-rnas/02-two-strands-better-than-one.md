---
title: Two strands, better than one
---

In 1995 Su Guo and Kenneth Kemphues wanted to be sure that they had found the right gene. They worked with the roundworm *Caenorhabditis elegans*, an animal of a millimetre that eats bacteria and has clear skin. They made *antisense* RNA, the RNA that pairs with the message, and injected it into the mother. It should sit on the message and block the ribosomes. The young ones should look like mutants without the gene.

They did. So the gene was the right one. But Guo and Kemphues had also done the control. Into other mothers they injected *sense* RNA. It has the same letters as the message, so it cannot pair with it. The young ones of these mothers looked like mutants as well [@guo1995].

A control that gives the same result as the test is a nuisance. It says that your explanation of the test is wrong. Guo and Kemphues printed it all the same.

::: definition def:g2-12-sense (Sense and antisense RNA) {lean="none: a term of biology"}
A *sense strand* of RNA has the same letters as the message, in the same direction. An *antisense strand* has the letters that pair with the message, and it runs the other way.
:::

## What was in the tube?

Andrew Fire at the Carnegie Institution in Baltimore and Craig Mello at the University of Massachusetts had seen such effects too, and they talked about them at a meeting in 1997. How could sense RNA and antisense RNA do the same?

Fire asked a dull question. What was in the tubes? RNA for such tests is made in glass, by a polymerase that copies DNA. A polymerase makes mistakes: now and then it turns round and copies the wrong strand. On a gel Fire's preparations showed the main band, and beside it weak bands that did not belong there. Part of the RNA in each tube might be *double*, sense and antisense paired with each other.

It seemed a bad idea. A double strand has its letters turned inwards and in use. How could it find a message? Fire later called this a good argument against the test [@fire2006lecture]. They did it anyway.

SiQun Xu, who worked with Fire, cut the main bands out of the gel and left the rest behind. The pure single strands lost nearly all their effect. Then the two pure strands were put into one tube, where they paired. This RNA worked better than anything before (@fig:g2-12-three-injections).

::: figure fig:g2-12-three-injections {fig=g2-12-three-injections width=1 alt="Three rows with an arrow in each from what was injected to the offspring. Row 1: one orange strand of RNA from 5' to 3', the sense strand; the young worms move smoothly. Row 2: a paler strand from 3' to 5', the antisense strand; the young worms move smoothly. Row 3: both strands, paired; the young worms are drawn with jagged marks around them, because they twitch."}
The test of 1998 with the gene *unc-22*. The RNA goes into the mother, and her young are looked at. Worms without a working *unc-22* cannot hold their muscles still.
:::

::: evidence ev:g2-12-both-strands (Which RNA silences a gene?)
*Question.* Is it the sense strand, the antisense strand or the double strand that acts?

*Predictions.* If RNA works by sitting on the message, pure antisense RNA is best and the double strand is useless. If the double strand is what counts, each pure strand does little.

*Method.* Purified RNA of a piece of a gene was injected into adult worms, and the young were scored [@fire1998]. For *unc-22* the sign of a silent gene is that the worm twitches.

*Control.* Each strand by itself. Double strands of parts of the gene that do not appear in the finished message: the promoter and introns. Double strands of other genes.

*Result.* Sense RNA of 742 letters from *unc-22*: normal young. Antisense RNA: normal young. Both strands together: strong twitchers, all of them. The table below has more genes. Promoters and introns had no effect.

*Rules out.* That single antisense RNA in the tube was the active thing. That any double RNA makes worms ill: each RNA gave the defect of its own gene and no other.

*Open.* It does not show how a double strand can find a message. It does point to the finished message as the target, for pieces that are cut out of the RNA do not work.
:::

| Gene, and what its loss does | Sense | Antisense | Both |
| --- | --- | --- | --- |
| *unc-22*: the worm twitches | normal | normal | all twitch |
| *fem-1*: eggs but no sperm | 98 percent normal | over 98 percent normal | 72 percent without sperm |
| *unc-54*: the worm cannot move | normal | normal | all paralysed |
| *hlh-1*: short and lumpy body | under 2 percent changed | under 2 percent changed | over 90 percent changed |
| *fem-1*, an intron | not in the table | not in the table | over 98 percent normal |

The numbers come from the table of the patent of the same work [@firepatent2003].

Fire and Mello and their groups gave the thing a plain name.

::: definition def:g2-12-rna-interference (RNA interference) {lean="none: a term of biology"}
**RNA interference**, or RNAi, is the loss of a message that follows when double-stranded RNA with the same sequence is in the cell.
:::

## Far too few molecules to sit on each message

The best hint at the machine was a number. The groups gave less and less RNA. With about 60,000 molecules of each strand in one mother, on average 100 of her young still twitched [@fire1998]. Share these molecules out.

::: example ex:g2-12-molecules-per-cell (How many molecules for each cell?)
An embryo of the worm has about 500 cells. *How many molecules of double RNA are there for each cell of the 100 young?*

$$ \frac{60000}{100 \times 500} = 1.2 $$

This counts as if each molecule reached a young worm and none was lost. In truth it is fewer. *Compare it.* A striated muscle cell of the worm has several thousand molecules of the *unc-22* message [@fire1998]. One molecule cannot sit on several thousand. So the RNA does not block messages one by one. It must be used again and again, or it must be copied, or both.
:::

A blocker is used up: one blocker, one message. A thing that acts in such small amounts behaves like a [[catalyst]]. And it travels. The RNA works when it is injected into the gut. Later it turned out that it is enough to feed the worms with bacteria that make it.

::: principle prin:g2-12-controls {scope="tests of a named agent in a preparation" evidence=ev:g2-12-both-strands}
When a control works as well as the test, the active thing is in both tubes. Purify each part, test each part, and then put the parts together again.
:::

One more control closes the last gap. Take a tube with single-stranded RNA for one gene and double-stranded RNA for another gene. Only the second gene went silent [@fire2006lecture]. So the double strand does not merely wake up the cell for any RNA. The pair has to carry the sequence of the target.

::: remark
"Better than one" is not "only two works". At the highest dose, pure antisense RNA made about one in ten of the young twitch, and sense RNA one in a hundred. Traces of double strand may be the reason, or a weak effect of another kind.
:::

::: check chk:g2-12-intron-blank
Double-stranded RNA from an intron of *unc-54* has no effect, though the intron stands in the gene as DNA and is copied into RNA. Which explanation does this speak against: that the double strand acts on the DNA of the gene, or that it acts on the finished message?
:::

::: check chk:g2-12-dirty-tube
A tube of antisense RNA has 1 percent of double-stranded RNA in it. Injected at a high dose it silences a gene in nearly all of the young. What do you do to find out which part works? Name two tubes that you would inject beside it.
:::
