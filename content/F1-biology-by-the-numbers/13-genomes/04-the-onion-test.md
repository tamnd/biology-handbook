---
title: The onion test
---

Now set the three numbers loose across life. @fig:f1-13-genome-sizes lays genome size on a logarithmic axis, from a small bacterium at a few million base pairs to a plant at over a hundred billion. The eye looks for an order in it, smallest for the simplest and largest for the most involved, and does not find one. A bacterium is small, as expected. A human sits in the middle. But above the human, where the feeling says the most complex life should sit, are an onion, a newt, a lungfish and a woodland lily, none of which anyone would call more complex than a person.

::: figure fig:f1-13-genome-sizes {fig=f1-13-genome-sizes width=0.9 alt="A chart with a logarithmic axis of genome size in base pairs, from one million to about two hundred billion, marked at a million, a billion and a hundred billion. Points along it name living things. E. coli at about five million. Baker's yeast at about twelve million. A fruit fly at about one hundred forty million. A pufferfish at about four hundred million. A human at about three point two billion, drawn dark. An onion at about sixteen billion, about five times the human. A marbled lungfish at about one hundred thirty billion. The plant Paris japonica at about one hundred fifty billion, the largest shown. The points show that genome size ranges over more than a hundred thousandfold and that the largest genomes belong to a plant and a fish, not to the animals we call most complex."}
Genome size across life, on a logarithmic axis. The range is more than a hundred thousandfold, from a few million base pairs in a bacterium to over a hundred billion in a lungfish and in the plant *Paris japonica*. The human genome, drawn dark, sits in the middle, below an onion, a lungfish and a lily. The order on the axis is not an order of complexity. Sizes of the animals from [@gregory2005], of the onion from [@cho2025], of *Paris japonica* from [@fernandez2024].
:::

Here is the onion test in full, the sharpest form of the puzzle. An onion, *Allium cepa*, has a genome of about 16 billion base pairs, about five times the human genome of 3.2 billion [@cho2025] [@ihgsc2001]. The onion is a plant you grow in a garden. It has no brain, no immune memory, no spoken grammar, none of the involved machinery that the word complex brings to mind. Yet it carries five times more DNA in each cell than you do. If DNA were there to run the business of being complex, the onion would have no use for five times your share. The onion test asks the hard question in one line: why does an onion need five times more DNA than a human?

@fig:f1-13-onion-vs-human sets the two side by side on both numbers at once. The onion wins on DNA, about five to one. It wins on gene count too, about three to one: two readings of its genome, chromosome by chromosome, found about 62000 and about 66000 genes, against about 20000 for a human [@cho2025]. Are the extra genes the answer, then? They are not. Count each onion gene from its first letter to its last, and add them all up. Together they take up about 0.6 billion base pairs [@cho2025]. The onion has almost 13 billion base pairs more than you. So nearly all of the extra DNA is not the parts list, long as that list is. It is something else, filling the space between the genes, and @sec:what-fills-a-large-genome is about what that something is.

::: figure fig:f1-13-onion-vs-human {fig=f1-13-onion-vs-human width=0.85 alt="A chart with two measures for a human and for an onion, side by side. On the left, two bars for the amount of DNA: the human bar at about 3.2 billion base pairs and the onion bar about five times longer at about 16 billion. A thin slice at the foot of the onion bar is marked, with a label that reads all its genes, 0.6 billion. On the right, two bars for the gene count: the human at about 20000 and the onion at about 65000, about three times as many. The picture shows that the onion has more DNA and more genes than a human, but all its genes fill only a thin slice of its DNA, so the extra DNA is not extra genes."}
A human and an onion on two measures. On DNA, left, the onion carries about five times more. On gene count, right, it has about three times as many. But all its genes together fill only the thin slice at the foot of its DNA bar, about 0.6 billion base pairs. So the extra DNA is not extra genes, which is the whole of the onion test. Genome sizes from [@ihgsc2001] and [@cho2025]; human gene count from [@ensembl2024]; onion genes from [@cho2025].
:::

The onion is only the start. The marbled lungfish carries about forty times more DNA than a human, the newt about six times, and the woodland plant *Paris japonica* about fifty times [@gregory2005] [@fernandez2024]. *Paris japonica* held the record from 2010 to 2024. Then a fork fern of New Caledonia, *Tmesipteris oblanceolata*, was measured at about 160 billion base pairs, the largest genome yet known in any living thing [@fernandez2024]. Older tables list an amoeba at over two hundred times the human amount, though that figure was measured by a rough method long ago and has never been checked with a modern one, so it is best set aside as unproven. Even without it the range is plain: the largest reliable genomes belong to plants and a fish, not to the animals we rank as most complex.

The other end of the range makes the same point in reverse. The Japanese pufferfish, *Takifugu rubripes*, is a vertebrate with a brain, eyes, a backbone and a liver, all the involved organs of a fish, and it runs the whole of that on a genome of about 400 million base pairs, about one eighth of the human amount, with a gene count close to a human's [@aparicio2002]. A pufferfish is not one eighth as complex as a human. It does the same kind of job with far less DNA, because it carries far less of the filler that pads the human genome. The puzzle, named the C-value paradox by Thomas in 1971, is now stated plainly: genome size does not track complexity, neither at the large end with the onion and the lungfish, nor at the small end with the pufferfish.

::: lab lab:f1-13-onion-test (Test the onion claim with open data) {kind=home kit=extras hazard=0 minutes=40 replicates=1 control="include two or three bacteria and a yeast as low anchors, and check that your plot reproduces the known fact that they sit far below the animals and plants" people=none}
*Question.* Does genome size track gene count, or complexity, across twenty species you choose yourself?

*Your prediction.* Before you gather any data, rank five species you expect to have the largest genomes, largest first, and write down whether you expect genome size and gene count to rise together. Keep the paper.

::: safety
There is no physical hazard in this lab. It uses a web browser and a public database, so the only care is the ordinary one of checking that you read each number from the right species and in the right unit.
:::

*You need.* A computer with a web browser and the public Ensembl database at ensembl.org, which lists the genome size and the gene count of thousands of species, all free to read [@ensembl2024].

*Steps.*

1. Pick twenty species across the range of life: a few bacteria, a yeast, some insects, some fish, some mammals, a bird, and several plants. Make the onion one of the twenty. Ensembl does not list it, so take its size, about 16 billion base pairs, and its gene count, about 66000, from [@cho2025].
2. For each of the others, read the genome size in base pairs and the count of protein-coding genes from its Ensembl page. Write both into a table with the species name.
3. Plot gene count against genome size, with genome size on a logarithmic axis. Mark the human and the onion.
4. Rank your twenty species by genome size, largest first, and write beside each your own rough rank of how complex you think it is.

*Analysis.* Look for a line in the plot of gene count against genome size. You will find a weak rise at best and a wide scatter. Species with widely different genome sizes often share a similar gene count. The onion, with about three times the genes of a human, has five times the DNA. Then compare your genome-size ranking with your complexity ranking. They will not match, and a plant or an amphibian will likely top the genome-size list.

*What could be wrong.* Some Ensembl pages give the size of a particular assembly, which may be a little short of the true genome if parts are hard to sequence, so treat the sizes as good to about the first figure. Gene counts are revised as annotation improves, so use the current page and note the date. If you pick only mammals, the range is too narrow to show the effect; spread your twenty species as widely as you can.

*Next.* Add the largest genomes you can find, the lungfish or *Paris japonica*, by hand from a genome-size database, and see how far off the top of your plot they lie. Then group your species by kind, and ask whether genome size tracks anything at all: body size, lifespan, or the number of cell types. The honest answer, for this small sample as for the full tables, is that it tracks none of them cleanly.
:::

::: check chk:f1-13-onion-test
State the onion test in one or two sentences. What are the two numbers for an onion against a human, and which one is about five times larger?
:::

::: check chk:f1-13-paradox
What is the C-value paradox? Give one example from the large end of the range and one from the small end, and say in a line what each shows.
:::
