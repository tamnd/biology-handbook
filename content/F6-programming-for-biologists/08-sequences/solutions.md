---
title: Solutions
---

## Are you ready?

::: answer chk:f6-08-ready
1. `s[0]` is the letter P, stored as a number. `s[1:3]` is `"ET"`, the letters with the indices 1 and 2.
2. The number 0 in `n` and `false` in `ok`. The second value tells you that the 0 is not a count.
3. It looks whether the error is `nil`. If it is not, the other result has no meaning.
4. What the program gives for an input, and what it must give, worked out in another way.
5. How large the difference can be by chance, when the labels have nothing to do with the values.
:::

## Check yourself

::: answer chk:f6-08-join
Those that lie across a line end. If a line ends with `AT` and the next one begins with `G`, a line end stands between them.
:::

::: answer chk:f6-08-lower-case
Each of the four counts is 0, and `other signs` is the whole length. `strings.ToUpper` turns small letters into capitals.
:::

::: answer chk:f6-08-window-size
You see smaller details, such as the edge of a single gene. But a share taken from 50 letters jumps up and down by chance, as each small sample does.
:::

::: answer chk:f6-08-two-parts
About 0.56 times 5,000, which is 2,800. The exact count is 2,798.
:::

::: answer chk:f6-08-by-hand
`TGTAATC`. The partners are `CTAATGT`, and read from the other end they give `TGTAATC`.
:::

::: answer chk:f6-08-good-known-answer
It finds a program that only swaps, or one that only turns: both give `CTTAAG`. But it misses a program that gives back its input unchanged, since `GAATTC` is its own reverse complement. Take `GATTACA` or `ATGCA`, where each fault gives a different text.
:::

::: answer chk:f6-08-three-frames
Frame 2: TGG CTT GGT, and two letters are left. Frame 3: GGC TTG GTA, and one letter is left. Each has three whole codons.
:::

::: answer chk:f6-08-ways-to-write
Three. M has only ATG, W has only TGG, and there are three stops, so $1 \times 1 \times 3 = 3$.
:::

::: answer chk:f6-08-end-of-frame
Ten codons are 30 letters, from 16 to 45. The stop begins at letter 46 and ends at letter 48.
:::

::: answer chk:f6-08-least
Both. The lower limit lets in short genes, and it lets in many short frames that came by chance. With 50 codons the program finds 186 frames, and 61 of them end at the stop of a gene.
:::

::: answer chk:f6-08-expected-by-chance
Two things. Chance is not the only other explanation: some frames are the shadow of a gene on the other strand. And the 10 is a mean, so the number by chance could be 5 or 15 in one text.
:::

::: answer chk:f6-08-more-stops
Less common. The stops TAA, TAG and TGA have only two letters G among their nine. With less A and T they turn up less often, so open frames by chance are longer, and a limit that was good for lambda lets in more of them.
:::

::: answer chk:f6-08-scale-of-chance
Two hundred will not do. At 100 codons there are about 920. A hundred codons more multiply this by 0.0082, which gives 7 or 8. Fifty more multiply by 0.091, which gives about 0.7. So 250 codons is about right, if the letters were in random order.
:::

## Recall

::: answer chk:f6-08-recall
1. The program stops with a message, because there is no letter with the index 5. The last one has the index 4.
2. The first stops after the last letter. The second goes one step too far.
3. A 0 looks like an answer, and the next step would use it. An error value cannot be mistaken for one.
4. It can change too, because both look at the same boxes.
5. `true` when the map has an entry for ATG, and `false` when it has none.
6. It shows that the program gives the right answer for the inputs of the test. It says nothing about other inputs.
7. It closes the file when the function ends, by whatever way it ends.
8. One line for each row, with the reason.
9. The values and the sizes of the groups stay. The link between a label and its value is destroyed.
10. The longest run of many tries is long even by chance. Without the number of tries a reader cannot judge it.
:::

## Problems

::: answer exr:f6-08-fasta-by-hand
1. `end of a phage` and `GGGCGGCGACCT`. 2. 31 signs. 3. `CGG`, `GGC`, `ACC` and `CCT`.
:::

::: solution exr:f6-08-fasta-by-hand
The first line has 15 signs, with the `>` and three spaces. The next lines have 5, 5 and 2 letters, and four line ends come to that: 15 + 12 + 4 = 31. Two pieces lie across the first join, `CGG` and `GGC`, and two across the second, `ACC` and `CCT`.
:::

::: answer exr:f6-08-other-strand-by-hand
`TTACGGCAT`. The codons are TTA, CGG and CAT, and none of them is a start or a stop.
:::

::: solution exr:f6-08-other-strand-by-hand
The partners of `ATGCCGTAA` are `TACGGCATT`. Turned round they give `TTACGGCAT`. TTA is the partner of the stop TAA, and CAT the partner of the start ATG. So a gene on the other strand looks, on this one, like a piece that begins with TTA, CTA or TCA and ends with CAT.
:::

::: answer exr:f6-08-step-of-one
1. `ATG TGG GGC GCT CTT TTG TGG GGT GTA TAA`. 2. Write `i += 3` in place of `i++`. 3. Yes: it holds the codons of all three frames.
:::

::: solution exr:f6-08-step-of-one
The finger moves by one letter, so each piece shares two letters with the piece before it. The pieces 1, 4, 7 and 10 are the codons of frame 1: ATG, GCT, TGG and TAA.
:::

::: answer exr:f6-08-three-frames-by-hand
Frame 1: `MAW*`. Frame 2: `WLG`. Frame 3: `GLV`. Frame 1 could be the end of a gene, because it has a stop.
:::

::: solution exr:f6-08-three-frames-by-hand
Frame 1 has ATG GCT TGG TAA, frame 2 has TGG CTT GGT and frame 3 has GGC TTG GTA. The last two have no stop, so they could be the middle of a gene, but not its end.
:::

::: answer exr:f6-08-read-the-windows
1. The sixth, from letter 25,001, with 39.9 percent; about 3,005 letters are A or T. 2. There are 27, and `int` cuts off the rest of 27.98. 3. The last window is shorter than the others but counts as much in the plain mean. The mean is 49.7 and the share is 49.9 percent, so the difference is small here.
:::

::: solution exr:f6-08-read-the-windows
If 39.9 percent are G or C, then 60.1 percent are A or T, and 0.601 times 5,000 is 3,005. The 56.0 of the first line is a rounded 55.96, and half of that is 27.98. For the right mean each window needs a weight equal to its number of letters.
:::

::: answer exr:f6-08-four-replacements
`AACCA`. The second line turns the new letters T back into A, and the fourth does the same to G.
:::

::: solution exr:f6-08-four-replacements
Follow the text: `ATGCA`, then `TTGCT`, then `AAGCA`, then `AAGGA`, then `AACCA`. One repair uses small letters for the new ones: change A to `t`, T to `a`, C to `g`, G to `c`, and at the end call `strings.ToUpper`. A small letter is not found by the next step.
:::

::: answer exr:f6-08-how-many-texts
1. $3 \times c_1 \times c_2 \times \dots \times c_n$. 2. $3 \times 1 \times 4 \times 2 = 24$.
:::

::: solution exr:f6-08-how-many-texts
The codon for one place can be chosen without regard to the other places. Each choice for the first amino acid goes with each choice for the second, so the numbers multiply. The factor 3 is for the three stops.
:::

::: answer exr:f6-08-scissors
1. `GAATTC` is its own reverse complement, so a site on one strand is a site on the other at the same place. 2. Six pieces from five cuts, with 21,226, 4,878, 5,643, 7,421, 5,804 and 3,530 letters. 3. About 12.
:::

::: solution exr:f6-08-scissors
The program is `c08sol1`. The six pieces add up to 48,502, the length of the genome. For the third question, one place has the site with a chance of $(1/4)^6 = 1/4096$, and 48,497 places divided by 4,096 give 11.8. The phage has only 5.
:::

::: answer exr:f6-08-same-from-both-ends
In a sequence with an odd number of letters the middle letter would have to be its own partner, and no letter is. There are 64 such sequences with 6 letters.
:::

::: solution exr:f6-08-same-from-both-ends
Let the sequence have $L$ letters and be equal to its reverse complement. Then the letter at the place $i$ is the partner of the letter at the place $L + 1 - i$. If $L$ is odd, take the middle place $i = (L+1)/2$. There $L + 1 - i = i$, so the letter there is its own partner. No letter is, so $L$ is even. With $L = 6$ you may choose the first three letters freely, and the last three are then fixed as their partners in reverse order. This gives $4^3 = 64$ sequences.
:::

::: answer exr:f6-08-we-found-67-genes
For example: "Your program found 67 open frames with at least 100 codons, and that is not the same as 67 genes. Compared with the record, 46 of them end at the stop of a gene, 21 do not, and 19 known genes are missing from your list. Please give the rule of your search, and call the frames candidates."
:::

::: solution exr:f6-08-we-found-67-genes
Two numbers that are nearly equal, 67 and 66, can hide two lists that differ in many places. So never compare counts only, compare the lists.
:::

::: answer exr:f6-08-read-a-stranger
1. It gives 1. 2. The number of places where a C is followed at once by a G on the same strand. 3. A name such as `countCG`. The count for the other strand is the same.
:::

::: solution exr:f6-08-read-a-stranger
The finger `k` starts at 1, so that `s[k-1]` exists. For `ATGCGC` it compares the pairs AT, TG, GC, CG and GC, and one of them is CG. A comment could say: "countCG counts each C followed by G, from 5' to 3'." The reverse complement of `CG` is `CG`, so each such place is one on the other strand too.
:::

::: answer exr:f6-08-two-genes-one-piece
1. 26 letters, in different frames. 2. 606 letters, in the same frame. The protein of `nu3` is the same as the last 201 amino acids of the protein of `C`. 3. Both have the same stop, and our rule notes one frame for each stop, from the first ATG.
:::

::: solution exr:f6-08-two-genes-one-piece
`A` starts at 711 and `nu1` ends at 736, and 736 - 711 + 1 = 26. Their starts differ by 711 - 191 = 520 letters. This is not a multiple of 3, because 3 times 173 is 519, so the frames differ. For `C` and `nu3` the starts differ by 5,132 - 4,418 = 714 = 3 times 238, so the frame is the same. The 606 letters are 202 codons, the last one a stop. When a second ATG comes inside an open frame, our function goes on, so it never reports the inner start.
:::

::: answer exr:f6-08-another-start
With a limit of 50 codons the program goes from 186 to 237 frames, and the genes it finds from 62 to 65. With 100 codons it goes from 67 to 83 frames, and from 47 to 49 genes. So three genes cost 48 false frames, and two genes cost 14. The program is `c08sol3`.
:::

::: hint exr:f6-08-another-start
Write `case "ATG", "GTG":` and open the frame when `start` is -1. To compare with the record, use the place of the stop and not that of the start: the stop is certain, and the start is a guess. For the other strand, the last letter of the frame with the end index `end` is the letter `len(dna) - end + 1` of the file.
:::

::: answer exr:f6-08-two-in-one-file
Our `readFasta` joins all the letters into one text and keeps only the last name, without a message. The program `c08sol2` holds a version for many. From a file with `>one`, `ATG`, `CA`, `>two` and `GG` it prints `one 5` and `two 2`.
:::

::: hint exr:f6-08-two-in-one-file
Each line with `>` adds a new struct to the slice. Each other line adds its letters to the last struct, whose index is `len(all)-1`. When letters come and the slice is empty, give back an error.
:::

::: answer exr:f6-08-taste-of-a-gene
CTG 62 times, CTC and CTT 7 times each, TTA and TTG once each, and CTA not once. The codons TTA and CTA stand opposite the stops TAA and TAG. The third codon to count is TCA, for serine, opposite the stop TGA.
:::

::: hint exr:f6-08-taste-of-a-gene
Cut the gene out of the text with a slice, and mind the index of the first letter. Use a map from codon to count, as you did for species. Then write the reverse complement of each of the three stops.
:::
