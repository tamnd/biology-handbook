---
title: The frame that counts
---

Take the message of beta-globin and begin one letter too late. In place of AUG GUG CAU you read UGG UGC AUC UGA. That is Trp, Cys, Ile, stop. After three amino acids it is over. Begin two letters too late, and you read GGU GCA UCU GAC UCC UGA: five amino acids, and stop.

One and the same strand, three ways to cut it into words. Each way is called a [[reading-frame>]]. Three are possible and not more, for when you begin three letters later you are back in the first, one word further on.

| Frame | The first words, 5' to 3' | Chain |
| --- | --- | --- |
| begins at base 1 of the start codon | AUG GUG CAU CUG ACU CCU GAG GAG | Met Val His Leu Thr Pro Glu Glu, and 139 more |
| begins at base 2 | UGG UGC AUC UGA | Trp Cys Ile, stop |
| begins at base 3 | GGU GCA UCU GAC UCC UGA | Gly Ala Ser Asp Ser, stop |

The stop codons in the wrong frames come from chance. Inside the 147 words of beta-globin, the frame that begins at base 2 has 4 stop codons, and the one that begins at base 3 has 12. The right frame has none before its end.

Now you can see what the barriers of 1961 were. In the nine dead pairs the region between plus and minus was read in a wrong frame, and there a stop codon waited. When the words were known, the barriers in the rII gene turned out to be stop codons of all three kinds [@brenner1967].

## Reading the shifted words in a protein

The experiment with the phages had a weak place: no one had seen the letters go in and out. If the picture was right, the protein of a plus-minus pair should have the right amino acids at the front, then a few wrong ones, then the right ones again.

No one had the protein of the rII gene in hand. Another protein of phage T4 could, its lysozyme, with which it opens the bacterium at the end. E. Terzaghi, Y. Okada, George Streisinger and co-workers made mutants of the lysozyme gene with a dye of the same kind. They combined two that mended each other, purified the enzyme and found the changed stretch [@terzaghi1966]. @fig:g2-07-lysozyme shows it with the letters that you will now find.

| Enzyme | The stretch |
| --- | --- |
| normal | Lys Ser Pro Ser Leu Asn Ala |
| two faults | Lys Val His His Leu Met Ala |

::: example ex:g2-07-lysozyme-puzzle (Which letters went out and in?)
Find a message that spells the first row and that gives the second row after one lost letter and one added letter.

*Step 1. Write what you know.* From the wheel, with N for any base: Lys is AAA or AAG. Ser is UCN, AGU or AGC. Pro is CCN. Leu is CUN, UUA or UUG. Asn is AAU or AAC. Ala is GCN.

*Step 2. Shift by one.* Suppose that the first letter of the first Ser is lost. The new words take their last letter from the next word. The first new word must be Val, GUN. So what is left of Ser begins with GU. Then Ser was AGU, and A was lost.

*Step 3. Go on.* Val is GU and the C of Pro. The next word is made of the rest of Pro and the first letter of Ser: CNU, and it must be His, CAU. So Pro was CCA, and Ser begins with U: UCN.

*Step 4. And on.* The next word is CN and the first letter of Leu. His again: CAU or CAC. So Ser was UCA, and Leu begins with U or C.

*Step 5. The end.* The next word has the last two letters of Leu and the first of Asn, that is A. It must be Leu: UUA. So Leu was CUU. Then comes AU from Asn, and one *added* letter. It must be Met, AUG. So Asn was AAU and the added letter is G. From GCN on all is in step again.

The answer for the normal gene is 5'-AAA AGU CCA UCA CUU AAU GCU-3'. The third letter of Lys can be A or G, and the last letter of Ala can be any. A small program that goes through all messages finds no second answer.
:::

Years later the gene was read base by base. Its record has the stretch AAA AGT CCA TCA CTT AAT GCT [@enaphaget4]. The letters of the puzzle were right.

::: figure fig:g2-07-lysozyme {fig=g2-07-lysozyme width=1 alt="Two rows of codons with beads. Above, normal: AAA AGU CCA UCA CUU AAU GCU, with Lys Ser Pro Ser Leu Asn Ala. An arrow marks the first A of AGU, which is lost. Below, two faults: AAA GUC CAU CAC UUA AUG GCU, with Lys Val His His Leu Met Ala. The G at the end of AUG is red, for it was added. The five beads in the middle are red."}
A stretch of the lysozyme gene of phage T4. The letter A in the dashed box is lost, and the red letter G is added. Between the two places all words are shifted by one letter, and five amino acids are different.
:::

::: evidence ev:g2-07-lysozyme-frame (Is the region between two faults read in another frame?)
*Question.* Does a protein from a gene with a plus and a minus have a row of shifted words?

*Method.* The lysozyme of a phage with two mended faults was cut with enzymes. Its pieces were compared with those of the normal enzyme, and the order in the changed stretch was read [@terzaghi1966].

*Control.* The same stretch of the normal enzyme is the comparison. The other control is on paper: try the same puzzle with a message that is read from its 3' end. Then no message fits at all [@crick1967].

*Result.* Five amino acids in a row were different. A message with one letter lost and one added explains all five.

*Rules out.* Five separate exchanges of a base, and a ribosome that reads from the 3' end.

*Open.* A second pair, studied by the same group, needed two added letters in place of one [@okada1966]. So a dye does not always add one letter, and the number must be found for each fault.
:::

So a lost letter is worse than a wrong one. A wrong letter changes one word at most. A lost letter changes all words behind it, and after a while a stop codon comes. Most chains with such a wrong tail do not work. Such a mutation is a [[frameshift-mutation>]]. Chapter 9 shows a case in beta-globin.

::: check chk:g2-07-three-in-a-row
Three neighbouring letters are lost from the middle of a gene. What do you expect, if they make up one codon? What if they are the last letter of one codon and the first two of the next?
:::

## Draw a message by lot

::: lab lab:g2-07-cards-until-a-stop (How many words until a stop?) {kind=home kit=kitchen adult=false hazard=0 minutes=40 days=1 replicates=10 control="three other words with the same pattern of letters are counted in the same deals" people=none organisms=""}
*Question.* How many words of a random message do you read for each stop codon?

*You need* a pack of 52 playing cards, paper and a pencil. Spades are U, hearts are C, diamonds are A and clubs are G.

1. Write down your guess: how many stop codons will there be in 170 words?
2. Make a table with ten rows and two columns. The first column is for the stops UAA, UAG and UGA. The second is the control, for GCC, GCU and GUC.
3. Shuffle the pack well. Deal three cards in a row and read them as a word, the first card first. If it is one of the six words, make a mark in its column. Lay the three cards aside.
4. Go on to the end of the pack. This makes 17 words, and one card is left over.
5. Take all cards together, shuffle, and do it again until you have ten rows.
6. Add up both columns. Divide 170 by each sum.

*Look at the result.* The calculation gives 64/3, or 21.3 words for each stop. For the cards it is 20.6, a little less, because a dealt card cannot come again in the same round. How near did you come? The control words have the same pattern as the stops: one with a double letter, two with three different letters. So the two sums should differ by luck only.

::: safety
No danger. There is no waste: the cards go back into their box, and the paper goes with the paper.
:::
:::

Ten rows are not many here. You expect 8 stops, and a sum between 3 and 14 is nothing strange.
