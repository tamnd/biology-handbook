---
title: One molecule from last week
---

Somebody opens a tube from last week's run. It makes a small sound, and nothing is to be seen. But a mist has come out, finer than the breath on a cold window. It drifts over the bench, and one droplet settles on the rim of a bottle of clean water.

::: estimate est:f7-09-droplet (How many copies are in one invisible droplet?)
Suppose that the finished tube holds $10^{12}$ copies in 50 microlitres. A microlitre is $10^9$ cubic micrometres, so the tube has $5 \times 10^{10}$ of them.

A droplet that is 10 micrometres across, thinner than a hair, has a radius of 5 micrometres and a volume of $\frac{4}{3} \times 3.1416 \times 5^3 = 520$ cubic micrometres. So it carries $\frac{10^{12}}{5 \times 10^{10}} \times 520 = 10400$ copies.
:::

Ten thousand molecules, and one is enough. The method cannot know where this one came from. And copies from an old run are the worst dirt of all: they have the right length already, and both primers fit.

## The band in the lane of water

Chapter 2 introduced the [[no-template-control|control with no template]]: a tube with everything in it, and water in the place of the sample. Now you can say what it does. @fig:f7-09-water-lane shows two gels with the same samples.

::: figure fig:f7-09-water-lane {fig=f7-09-water-lane width=1 alt="Two drawn gels, a and b, each with six lanes: a ladder of known lengths, water, known yeast, and the samples 1, 2 and 3. The wells are at the top. In gel a the water lane is empty, the known yeast has a strong band at 200 base pairs, sample 1 and 3 have a band there and sample 2 has none. In gel b all lanes have a band at 200 base pairs, and the lane of water has one too, weaker than the others."}
Two gels after 35 rounds, with the same three samples. In (a) the lane of water is empty. In (b) it has a band of the right length. In the lane "yeast" is DNA from a pure culture. The gels are drawn by a program from made-up amounts.
:::

Read gel (a) first. The known yeast has a band, so the copying works. Water has none. Samples 1 and 3 have the band, and sample 2 has not. Now gel (b). The band of the water is weaker than those of the samples. May you say "the samples have more, so they are real"? No. After 35 rounds many tubes are near the plateau, and a stray molecule that was there from the first round has nearly caught up. In (b) no lane can be used, not even the one of sample 2, which was empty in (a).

How do laboratories keep the mist out? The idea is a one-way street. Clean work, before the copying, has its own room and tools. What has been copied never goes back there. Shirley Kwok and Russell Higuchi told this to everybody in 1989, when the method was young [@kwok1989]. Quantitative PCR helps too, since its tubes stay closed for good.

## What a clean lane does not say

The tube with water tests the bottles and the hands at the last step. But a sample has a history before that. Somebody cut it, opened its cells and washed its DNA. Dirt can come in at each step, and the water has seen none of them.

So there is a second blank, one that starts earlier. It is a tube with no sample at all that goes through the whole way: the opening of cells, the washing and the copying. It is called the *extraction blank*. A reader looks for both.

And there is dirt that no blank shows, because it sits in the sample itself. The next story turns on this.

## DNA of a dinosaur

In 1994 Scott Woodward and co-workers published something that many had dreamt of. They had taken bone fragments from the roof of a coal mine in Utah, in rock from the time of the dinosaurs, about 80 million years old. They copied a stretch of a gene and read its letters.

::: evidence ev:f7-09-old-bone (Does bone hold DNA after 80 million years?)
*Question.* Can short pieces of DNA last in bone for millions of years?

*Method.* DNA was drawn out of the bone fragments. PCR copied a part of the gene for cytochrome *b*, which in animals lies in the small ring of DNA of the mitochondria. The copies were sequenced [@woodward1994].

*Control.* The sequences were compared with all those that were known. None was the same. We could read only the summary of this paper, so we cannot say which blanks stood beside it.

*Result.* The authors took the new sequences for DNA of the old bone. Four letters came in the next year. Blair Hedges and Mary Schweitzer put the sequences into a family tree, and they pointed to a source that lives today, probably a human [@hedges1995]. Steven Henikoff, and Marc Allard and co-workers, wrote too [@henikoff1995; @allard1995]. Hans Zischler and co-workers did an experiment. They took human DNA from the nucleus, with the mitochondria removed, and copied it with the same primers. They got sequences much like those of the bone [@zischler1995].

*Rules out.* That a sequence which nobody has seen before must be an old one. Our nuclei hold old, changed copies of mitochondrial genes, and in 1994 few people had looked at them.

*Open.* Woodward answered in the same issue [@woodward1995]. No one can go back to that tube and see which molecule was the first. What can be said is that a few cells of a person would be enough to explain the result.
:::

Who asked what? The first group asked: *is this sequence known?* The tree asked: *who are its relatives?* A dinosaur should stand near birds and crocodiles, for they are its nearest relatives alive. And the experiment asked: *could it come from us?* The last question is the strongest, for it tried to make the same result without any bone. @fig:f7-09-whose-dna draws the three questions.

::: figure fig:f7-09-whose-dna {fig=f7-09-whose-dna width=1 alt="Left, a family tree with crocodiles, birds, mouse and human. A dashed branch between crocodiles and birds is marked: a dinosaur should stand here. An arrow beside the human branch is marked: the sequences stood here. Right, two rows of tubes. Bone plus primers gives a band. Human nuclear DNA plus the same primers gives a band too, of nearly the same letters."}
Drawing, with no measured distances. Left: where the DNA of a dinosaur should stand in the family tree, and where the letters found the sequences. Right: the test that asked whether the same primers bring up such a sequence with no bone at all.
:::

Which control would have told? Not the lane of water by itself. A tube with no bone that goes the whole way might have shown it, if the human DNA came from the bottles. If it came from hands that had held the bone, the blank would have stayed clean. Against that helps a second laboratory with another piece of the same bone, and the tree. And best is the question of the last letter, asked before the result is printed: *what do these primers find in the people of this room?*

## How old can DNA get?

Later work gave another reason for doubt. Morten Allentoft and co-workers measured the DNA in 158 old bones of the moa, a big bird of New Zealand that is no more. The share of whole stretches fell to half in 521 years, for stretches of 242 base pairs at about 13 °C [@allentoft2012].

::: example ex:f7-09-half-lives (Eighty million years in half-lives)
If the same [[half-life]] held for the bone in the mine, $80000000/521 = 154000$ half-lives would have passed.

After ten half-lives one stretch in a thousand is left, for $2^{10} = 1024$. After 154,000 of them nothing is left, from any bone of any size.

*Is this fair?* The cold makes DNA last longer. The authors calculated that at 5 °C below zero the last bond would break after about 6.8 million years. Even that is far less than 80 million.
:::

Old DNA is real all the same. From teeth of mammoths in the frozen ground of Siberia came DNA more than a million years old [@vandervalk2021]. People who do such work keep the bone away from all other DNA, carry blanks along the whole way, and look for the damage that time leaves in true old DNA.

::: check chk:f7-09-which-blank
For each case say which would show the fault: the lane of water, the extraction blank, both or neither. (a) A bottle of enzyme holds a trace of yeast DNA. (b) The liquid that opens the cells holds a trace of yeast DNA. (c) A bread crumb fell on the leaf before it came to the laboratory.
:::
