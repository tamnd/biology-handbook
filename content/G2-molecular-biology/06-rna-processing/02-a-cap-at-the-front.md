---
title: A cap at the front
---

In the autumn of 1973 Yasuhiro Furuichi worked with a virus of the silkworm. The particles of this virus carry their own enzymes, and in a test tube with the four building blocks they make RNA. They made little of it. Then Furuichi added one more small molecule, S-adenosylmethionine, from which many enzymes take a methyl group. The amount of RNA rose almost a hundredfold [@furuichi2015].

A methyl group is one carbon with three hydrogens. Why should the making of a long RNA wait for so small a thing? The group had to be somewhere on the RNA, and it had to matter there. It turned out to sit at the front end, in a place that no template sets.

## A nucleotide put on the wrong way round

Think of how an RNA chain begins. The first nucleotide has three phosphates on its 5' carbon, and nothing has used them up. Each further nucleotide is joined to the 3' end before it, and it leaves two of its phosphates. So a new RNA has a 5' end with three phosphates and a 3' end with a free OH group.

At this 5' end three reactions follow one after the other. In mammals one protein does the first two, and a second enzyme does the third [@furuichi2015].

1. **Take one phosphate off.** Water cuts the outermost of the three phosphates from the 5' end of the new RNA. Two are left.
2. **Add a guanosine.** The same protein takes GTP, sets two of its phosphates free, and joins the rest, GMP, to the end of the RNA. Now there are three phosphates again, two from the RNA and one from the GMP. They run from the 5' carbon of the guanosine to the 5' carbon of the first nucleotide.
3. **Add a methyl group.** The second enzyme moves a methyl group from S-adenosylmethionine to nitrogen 7 of the new guanine. This nitrogen now has four bonds and a positive charge.

@fig:g2-06-cap shows the result.

::: figure fig:g2-06-cap {fig=g2-06-cap width=1 alt="A chemical drawing in one line. At the left a guanine with a red methyl group and a plus sign hangs on a sugar that is turned by half a turn. The 5' carbon of this sugar points to the right. From it runs a chain of three phosphate groups to the 5' carbon of the second sugar, which stands upright and carries the base A. From the 3' carbon of the second sugar an orange arrow leads down to the rest of the message."}
The cap and the first nucleotide of a message. Follow the chain from one sugar to the other: it leaves a 5' carbon and arrives at a 5' carbon. The left sugar is therefore drawn upside down. The methyl group in colour gives nitrogen 7 its charge. The first base is an A here, as in human beta-globin.
:::

Look at the two sugars. Inside a strand of RNA one phosphate joins the 3' carbon of a sugar to the 5' carbon of the next. This is the [[phosphodiester-bond]] of Volume F3. In the cap *three* phosphates join a *5'* carbon to a *5'* carbon. The guanosine stands on its head.

::: definition def:g2-06-cap (5' cap) {lean="none: a term of chemistry and biology"}
The **5' cap** of a message is a guanosine with a methyl group on nitrogen 7. It is joined to the first nucleotide by a chain of three phosphates from 5' carbon to 5' carbon.
:::

Many caps have more methyl groups, on the sugars of the first one or two nucleotides behind them.

## Early, and only here

The cap goes on early. The RNA is still growing, and about 20 to 40 nucleotides have been made [@furuichi2015]. At this length the front of the RNA has only now come out of the polymerase.

Which RNAs get a cap? The messages that polymerase II makes in cells with a nucleus. The messages of bacteria such as *Escherichia coli* begin with their three phosphates and have no such cap [@furuichi2015]. A ribosome of a bacterium finds the place to start in another way, which Chapter 8, Translation, tells.

## What the cap does

A chemist can take the cap off again. This gave a clean way to ask what it is good for.

::: evidence ev:g2-06-cap-matters (Does the cap matter for translation?)
*Question.* Is the methyl group of the cap needed when a message is translated?

*Predictions.* If the cap is a decoration, a message without it is translated as well as before. If ribosomes depend on it, the message fails, though its coding part is whole.

*Method.* Messages were treated so that the 7-methylguanosine came off and the rest of the RNA stayed whole. They went into an extract that makes protein [@muthukrishnan1975].

*Control.* The same messages with their caps, in the same extract.

*Result.* Without the 7-methylguanosine, the messages lost their power to direct the making of protein.

*Rules out.* That the sequence of the message is enough by itself in this extract.

*Open.* It does not say which part of the machine notices the cap. A few years later a protein of about 24,000 grams per mole was found that holds on to capped ends [@sonenberg1978]. Chapter 8, Translation, tells what it does. Some messages of viruses are translated without a cap, so the rule has exceptions.
:::

The second job is protection. Cells have enzymes that eat RNA from one end, nucleotide by nucleotide. The ones that start at the 5' end take hold of an end with one phosphate, and cut the ordinary link behind it. At a capped message they find a guanosine with its 3' side out, and three phosphates where they need one. In 1977 Furuichi and co-workers put messages with and without caps into egg cells of a frog, and the capped ones lasted longer [@furuichi1977]. The cap is like the plastic end of a shoelace.

::: pitfall pit:g2-06-cap-copied (The cap is not in the gene)
You will look in vain for the cap in the sequence of a gene. The guanosine is added to the RNA by an enzyme and is not copied. The first letter of a message in a database is the first *copied* nucleotide. In human beta-globin this is an A.
:::

::: check chk:g2-06-three-prime-ends
A capped RNA has no tail yet. How many free 3' OH groups on sugars does it have at its two ends, and how many free 5' ends?
:::

::: check chk:g2-06-label-phosphate
You give an extract GTP whose *outermost* phosphate (the third, or gamma) is radioactive. It makes a capped RNA that begins with A and has several G's inside. Is there radioactivity in the finished cap? Is there any in the rest of the chain?
:::
