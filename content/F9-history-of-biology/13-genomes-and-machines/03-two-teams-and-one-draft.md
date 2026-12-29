---
title: Two teams and one draft
---

On 26 June 2000, a little after ten in the morning, President Clinton spoke in the East Room of the White House. The British prime minister, Tony Blair, joined by satellite. Francis Collins spoke for the public project, and Craig Venter for the firm Celera. "We are here to celebrate the completion of the first survey of the entire human genome", said the president [@whitehouse2000]. Two teams stood there on one day, though each had tried for two years to be first. Historians have written how the tie was arranged [@maxsonjones2018].

The quarrel had a scientific core: how do you put a text of 3,000 million letters together from scraps of 500? @fig:f9-13-two-strategies shows the two answers. The public teams first cut the genome into large pieces, found their order on a map, and then read each large piece in scraps. A scrap can only belong to its own piece. In 1998 Venter announced a race and wanted to skip the map [@maxsonjones2018]. Cut the whole genome at random, read both ends of the cut pieces, and let a computer find the overlaps. This is the [whole-genome shotgun]{.idx}.

Was that reasonable? In 1995 a group with Venter and Hamilton Smith had read a whole bacterium in this way, 1,830,137 base pairs, with no map made before [@fleischmann1995]. But the human genome is more than a thousand times longer, and it is full of repeats. When two places hold the same thousand letters, a scrap of 500 cannot tell you which place it came from. This was the worry of the public teams [@waterston2002].

::: figure fig:f9-13-two-strategies {fig=f9-13-two-strategies width=1 alt="Two columns. The left column, clone by clone, shows a long bar cut into five large overlapping pieces that lie in order under it; one large piece is then cut into small scraps, and the scraps join into one line. The right column, whole-genome shotgun, shows the same long bar cut at once into many small scraps; the scraps join into two lines with a gap between them, and a grey block marks a repeat at the gap."}
Two ways to read a genome from scraps. The grey blocks are a repeat, the same letters at two places. With a map, the two copies lie in different large pieces. Without a map, the computer may stop at a repeat or join the wrong ends. Not to scale.
:::

Both drafts came out in February 2001, the public one in *Nature* and that of Celera in *Science*. Celera had read 14.8 thousand million letters in nine months, in 27,271,853 scraps, from the DNA of five persons. Its paper says that it also took the public sequence, which was free for all, and cut it by computer into scraps of 550 letters [@venter2001].

::: example ex:f9-13-coverage (How many times was each letter read?)
Celera read $u = 1.48 \times 10^{10}$ letters in $b = 27271853$ scraps. A scrap had $u/b = 543$ letters on average. The assembled part of the genome was $z = 2.91 \times 10^9$ letters long. So on average each letter was read $x = u/z = 5.09$ times. The paper gives 5.11. The scraps cut from the public sequence add 2.9 times, so all together make $5.1 + 2.9 = 8.0$, as the paper says. More than a third of the letters in that assembly came from the other team.
:::

So was the shotgun tested? In 2002 Robert Waterston, Eric Lander and John Sulston answered no: with the public scraps came the public order, hidden in the way they were cut. They did not say that the method could not work [@waterston2002]. Eugene Myers and his colleagues of Celera answered that their own data had fixed the shape of the assembly, and agreed that it was not a pure use of the method [@myers2002]. The later human genomes in this chapter, of 2022 and 2023, were put together by computer without such a map of large pieces, but from much longer scraps [@nurk2022; @liao2023].

## How do we know? Was the genome complete in 2003?

On 14 April 2003 the institute in the United States announced the completion of the project [@nhgri2003release]. A news release is near to the event. But it speaks for the people who did the work, on the day of their success. So read what it counts. @tbl:f9-13-complete puts it next to the papers.

| Year | What the source says | Source |
| --- | --- | --- |
| 2000 | draft, 90 percent of the genome, more than 150,000 gaps | fact sheet of the institute |
| 2003 | about 99 percent of the parts that hold genes, fewer than 400 gaps | news release |
| 2003 | 92 percent of the whole genome | fact sheet, written later |
| 2004 | 2.85 thousand million letters, 341 gaps, about 1 error in 100,000 letters | the paper of the public team |
| 2022 | 3.055 thousand million letters, no gaps, no Y chromosome | the paper of a new group |

: How complete was it, and by whose measure? {#tbl:f9-13-complete}

The release is honest: it names the parts with genes, and the gaps [@nhgri2003release; @nhgri2024hgp; @ihgsc2004]. The missing 8 percent lay mostly in long repeats that the methods of 2003 could not cross. A group of 2022 closed them with new machines that read long pieces, in a cell line and not in the DNA of a living person [@nurk2022]. So the sentence that stands is this one: in 2003 the project reached the goal that it had set, and 8 percent was still unread.

::: check chk:f9-13-gap-count
The draft of 2000 covered 90 percent of the genome, and the sequence of 2003 covered 92 percent. What did the work of three years improve, if the share grew so little?
:::

What did the firm change? In October 1998 a new public plan set the end at 2003 and not 2005 [@nhgri-timeline]. Celera also held some genes under contract for up to two years, until the public project had read them again. The economist Heidi Williams compared 1,682 such genes with the others. In later years there was 20 to 30 percent less research and fewer tests for them. She warns that this does not settle whether the firm did more good or harm on the whole [@williams2013].
