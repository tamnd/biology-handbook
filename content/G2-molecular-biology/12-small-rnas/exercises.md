---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Where a problem gives made-up numbers, it says so.

::: exercise exr:g2-12-which-strand {level=1 kind=context}
Say for each RNA whether you expect worms that twitch after an injection into the mother. The gene is *unc-22*.

1. Pure sense RNA.
2. Pure antisense RNA.
3. Both strands, paired.
4. Both strands, paired, but of an intron of *unc-22*.
5. Both strands, paired, of a gene of a jellyfish.
:::

::: exercise exr:g2-12-write-the-target {level=1 kind=computation}
A guide has the letters 5'-UUCACAUUGCCCAAGUCUCUU-3'. Write the message that pairs with it from end to end, from 5' to 3'. Mark the bond that Argonaute2 cuts. How many letters of the site are left on each half of the message?
:::

::: exercise exr:g2-12-how-many-pieces {level=1 kind=computation}
The double-stranded RNA for *unc-22* had 742 letter pairs.

1. How many pieces of 22 pairs can Dicer cut from it at most?
2. A worm cell gets one long molecule, and one strand of each piece is kept. How many different guides are there?
3. Why is it good for the test that the guides are different, and why can it be bad?
:::

::: exercise exr:g2-12-half-a-seed {level=1 kind=computation}
The microRNA miR-206 begins with 5'-UGGAAUGU-3'. Which of these pieces of messages, written from 5' to 3', has a place for it, and of which kind in the table of @sec:how-a-microrna-finds-its-message?

1. GGACAUUCCAGG
2. GGACAUUCCUGG
3. GGCCAUUCCAGG
4. GGACCUUACAGG
:::

::: exercise exr:g2-12-four-relatives {level=1 kind=data}
Four small RNAs of *C. elegans* [@kozomara2019], from 5' to 3':

- *let-7*: UGAGGUAGUAGGUUGUAUAGUU
- miR-48: UGAGGUAGGCUCAGUAGAUGCGA
- miR-84: UGAGGUAGUAUGUAAUAUUGUAGA
- miR-241: UGAGGUAGGUGCGAGAAAUGA

1. How many letters, counted from the 5' end, are the same in all four?
2. Which seed match do they look for?
3. Suppose that a worm without the gene of miR-48 looks nearly normal. Give a reason.
:::

::: exercise exr:g2-12-chance-of-a-site {level=2 kind=computation}
The end of the *lin-14* message has 1,604 letters: 420 A, 375 C, 201 G and 608 U.

1. How many UCAGG do you expect by chance if the four letters are equally common?
2. Now use the true shares of the letters. How many do you expect?
3. There are eight. Do you think that chance made them?
:::

::: exercise exr:g2-12-one-more-control-group {level=2 kind=estimation}
You treat plants with a gene that should do nothing, and none of 60 turns white.

1. Suppose that the treatment makes a share $p$ of plants white. For which $p$ is the chance of seeing none in 60 still 5 percent?
2. Show that this $p$ is about $3/n$ for $n$ plants. (Use $\ln 0.05 \approx -3$.)
3. How many plants do you need to say that the share is below 1 in 1,000?
:::

::: exercise exr:g2-12-a-few-molecules {level=2 kind=estimation}
A cell has 5,000 copies of a message and gets 10 loaded Argonautes. Each needs \qty{2}{min} to find a message, cut it and let go. (Made-up numbers.)

1. How long does it take until each message has been cut, if no new ones are made?
2. Now the cell makes 20 new messages in a minute. What happens? How many Argonautes does it need at least to stay ahead?
:::

::: exercise exr:g2-12-mixed-tube {level=2 kind=context}
You inject "pure antisense RNA", and the gene goes silent. You suspect some double strand in it. There is an enzyme that cuts only single-stranded RNA, and another that cuts only double-stranded RNA. Plan a test with four tubes, and say what you expect in each if you are right.
:::

::: exercise exr:g2-12-two-places {level=2 kind=computation}
A glowing protein has two places for a microRNA in the end of its message. (Made-up numbers.)

| Message | Light |
| --- | --- |
| no place left | 100 |
| the first place only | 60 |
| the second place only | 70 |
| both places | 25 |

1. Which light do you expect with both places, if each works by itself?
2. Do the two places help each other? By which factor?
3. The places lie 20 letters apart. Which test would tell you whether the short distance matters?
:::

::: exercise exr:g2-12-an-extra-loss {level=2 kind=derivation}
A message is made at the rate $s$ and lost with the constant $k$. Small RNAs add a second loss with the constant $c$.

1. Show that the level falls by the factor $k/(k + c)$.
2. Which $c$ gives a level that is 50 times lower?
3. Two messages have the same $c$. One is long-lived, and the other is lost fast without any small RNA. Which one loses the larger share?
:::

::: exercise exr:g2-12-which-end-is-kept {level=2 kind=context}
A short double piece has these two strands. Two letters stick out at each 3' end.

- Strand 1: 5'-AAUAUCGGCAUUGCACGGCUU-3'
- Strand 2: 5'-GCCGUGCAAUGCCGAUAUUUU-3'

1. Look at the four pairs at the 5' end of each strand. Which end opens with less effort?
2. Which strand does Argonaute keep more often?
3. You want strand 2 as a guide. You may change one letter of strand 1. What do you do?
:::

::: exercise exr:g2-12-rice-in-the-blood {level=2 kind=context}
A paper says: "We found a microRNA of rice in the blood of people who eat rice." You doubt that it came from the meal and that it does something in the body. Name three controls that you would like to see.
:::

::: exercise exr:g2-12-a-repair-in-two-steps {level=3 kind=context}
You think that letter 5 of a microRNA pairs with one letter of a message. If you change the letter in the message, control is lost. But the change could also have spoiled a place for some protein.

Plan a set of four worms or cells that decides. Say what you expect in each under both ideas, and which of the four matters most. What do you do about the other targets of the microRNA?
:::

::: exercise exr:g2-12-scan-two-messages {level=3 kind=data}
Use the data set `lin-4-and-lin-14`. It holds the ends of the *lin-14* messages of *C. elegans* (1,604 letters) and *C. briggsae* (1,400 letters).

1. Find all matches to the seed of *let-7*, UACCUC, in both, by hand or with a short program.
2. How many do you expect by chance in each?
3. Compare the places in the two worms. Look also at ten letters on each side. Which places seem to be kept?
4. Write half a page: is *lin-14* a target of *let-7* as well?
:::
