---
title: Conflict inside
---

A house mouse, *Mus musculus*, looks like one thing with one interest. It has one mouth and one tail, and it lives or dies as a whole. But it was built by some twenty thousand genes that came together in one egg, it consists of thousands of millions of cells, and it grew up among litter mates. Each of these can gain at a cost to the others. This section looks for conflict on three levels: genes in a genome, cells in a body, and young in a family.

## Genes that break the draw

In Volume G1, Chapter 13, you met the t haplotype, a long piece of chromosome 17 of the mouse. It is a [[selfish-genetic-element]]. A male with one normal copy and one t copy should give each to half of his young. In fact up to nine of ten young get the t [@manser2011]. The sperm with t do harm to the sperm without it.

Now add the price. A mouse with two t copies dies before birth. So t gains in the sperm of males, and it loses in every embryo with two copies. Where does that end? Follow the share of carriers, mice with one t, from one generation to the next.

::: example ex:e1-11-t-count (One generation of the t haplotype)
Let 20 of each hundred adults carry one t. All mate at random. A carrier father passes t to nine of ten young, and a carrier mother to one of two.

- A sperm carries t with the chance $0.20 \times 0.9 = 0.18$, and an egg with the chance $0.20 \times 0.5 = 0.10$.
- Embryos with two t: $0.18 \times 0.10 = 0.018$. They die.
- Embryos with one t: $0.18 \times 0.90 + 0.82 \times 0.10 = 0.244$.
- Living young: $1 - 0.018 = 0.982$. Carriers among them: $0.244/0.982 = 0.248$.

In one generation the carriers go from 20 to about 25 in each hundred, although t helps no mouse.
:::

Repeat the step, and the curve of @fig:e1-11-t-haplotype appears. It climbs until carriers are two thirds of all adults, and stays there. At that point the deaths of embryos cancel the gain in the sperm. A selfish element does not stop where the population would be best off. The best share for the mice is 0.

::: figure fig:e1-11-t-haplotype {fig=e1-11-t-haplotype width=0.95 alt="A graph of the share of mice that carry one t copy, from 0 to 1, against generation 0 to 30. A solid curve starts at 0.02, climbs in an S shape and bends into a level dashed line at two thirds. A thin dashed curve, marked fair draw, starts at 0.30 and falls. A dotted level line near 0.06 marks the share found in wild mice."}
The t haplotype in a calculation. The solid curve is a t that enters nine of ten young of a carrier father. The dashed curve is the same t with a fair draw, one in two: it falls. Wild populations lie far below the solid curve [@ardlie1998].
:::

And now the test. Kristin Ardlie and Lee Silver put many samples of wild mice together. About 6 of each hundred carried t, and more than half of the populations had none [@ardlie1998]. That is far from two thirds. So something holds t down, and the model has left it out. In a barn in Switzerland, Andri Manser and others followed mice for years. In 47 of each hundred litters they found more than one father. When the sperm of two males meet in one female, the sperm of a t male do badly. The likely reason is that many of them have been harmed. In that barn t became rarer [@manser2020]. Chance in small groups can also remove it. How much each cause adds is still being argued.

The fruit fly *Drosophila melanogaster* has a cheat with the same trick, found in other genes. In a male with one Segregation Distorter chromosome, almost all young carry it, because sperm with the normal partner fail to form [@larracuente2012]. Many flies in turn carry a form of the target that the distorter does not hit. Even inside the nucleus, one side cheats and the other side answers.

## Cells that stop cooperating

Your body is the largest cooperation that you know. Almost none of its cells leaves young in the next generation of people. A cell of the skin works for some weeks and dies. Why does it do so? Use the rule. All cells of a body come from one fertilised egg, so $r$ between them is 1, apart from new mutations. Then any act that helps the egg or sperm cells more than it costs spreads.

New mutations are the weak point. Your body has many millions of millions of cells, and some of them change. Now and then a change makes a cell divide when it should not. Its descendants have the change too, and they become more common among the cells around them. That is natural selection inside one body, and it ends with that body. When such cells grow into other tissue, we call it [[cancer>]]. Athena Aktipis and others list five rules that the cells of a body keep, and that cells of a tumour break [@aktipis2015].

| What healthy cells do | What the cells of a tumour do |
| --- | --- |
| divide only when they are told to | divide without the signal |
| die when they are damaged | stay alive |
| share food and oxygen | take more |
| keep to one task | lose the task |
| look after the space around them | damage it |

This view does not say that a cell is bad, and still less that a person who is ill did something wrong. Many of these mutations are copying errors that nobody could have stopped. What the view does is explain why large bodies need many guards: brakes on division, cell death, and immune cells that remove changed cells.

Do the guards of different animals differ? In records of zoos, Orsolya Vincze and others counted the causes of death of 110,148 adult mammals of 191 species. The risk of dying of cancer went from none in the sample for some species to more than one half in one small marsupial. Large species did not have a higher risk than small ones, although they have far more cells [@vincze2022]. So large animals must have better guards, or their cells break the rules less often. Volume S19 treats the disease. This page is not medical advice, and a person who worries about cancer should speak to a doctor.

## Young that ask for more

A nest of chicks looks like peace. In a mother's copies, each chick counts the same: $r = 1/2$ for each. But a chick is related to itself by 1 and to a full sibling by one half. So the two do not agree about the last worm. Robert Trivers put this into numbers in 1974 [@trivers1974]. Volume D4 meets the same [[parent-offspring-conflict>]] again in the placenta.

::: example ex:e1-11-last-worm (One worm, two opinions)
An extra worm raises the chance of chick A to live by $b$. It takes the chance $c$ from its full sibling.

- For the mother both are worth $\frac{1}{2}$. She does best when A gets the worm only if $b > c$.
- For A, its own gain counts 1 and the loss of the sibling counts $\frac{1}{2}$. It does best with the worm if $b > \frac{1}{2}c$.

Take a gain of 0.06 and a loss of 0.10. The gain is below the loss, so the mother does best to refuse. But half of the loss is 0.05, and the gain is above that. So a chick that gets the worm by loud begging spreads its alleles. The numbers are made up. The range between $\frac{1}{2}c$ and $c$ is the zone of conflict.
:::

If that is so, why do chicks not shout without end? Because shouting has a price as well.

::: evidence ev:e1-11-begging (Does begging cost a chick something?)
*Question.* Does a chick that begs longer grow less, when the food is the same?

*Method.* Rebecca Kilner took pairs of canary chicks, *Serinus canaria*, from the same nest and of about the same mass. For six hours both got the same meals. Before each meal one chick had to beg for 10 seconds and the other for 60 seconds [@kilner2001].

*Control.* The partner in the pair is the control. It had the same parents, the same start and the same food. Only the time of begging differed.

*Result.* The chick that begged longer gained less mass over the next day. Chicks that gain less in a day also survive less well.

*Rules out.* It rules out that long begging is free. The food was equal, so the difference came from the begging or from what goes with it.

*Open.* The effect became weaker with age. The test shows a price; it does not show that the price is what stops chicks from asking for more in the nest.
:::

Three levels, one pattern. Wherever a whole consists of parts that can be copied, a part can gain at a cost to the whole. The whole lasts as long as something makes that hard: a fair draw of chromosomes, guards in the cells, a price on begging.

::: check chk:e1-11-t-next
In a population 60 of each hundred adults carry one t. Do one step as in @ex:e1-11-t-count. Does the share rise or fall?
:::

::: check chk:e1-11-half-siblings
In a nest each chick has a different father. Between which two values does the zone of conflict now lie? Do you expect louder or quieter chicks?
:::
