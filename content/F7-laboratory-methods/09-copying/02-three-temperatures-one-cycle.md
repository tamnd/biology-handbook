---
title: Three temperatures, one cycle
---

The machine is a dull box. It has a metal block with small pits for tubes, and the block gets hot, then cooler, then warm, and then hot again. The cleverness sits in the tube.

## One round, step by step

@fig:f7-09-first-cycles follows one piece of DNA through three rounds. The two strands it had at the start are blue, in all six panels. Every strand made in the tube is orange.

::: mechanism mech:f7-09-first-cycles (The first three rounds)
1. **Start.** One double-stranded piece. The stretch that you want lies in the middle, between the two dotted lines, and the piece goes on far to both sides.
2. **Hot: the strands part.** Near the boiling point of water the hydrogen bonds between the strands no longer hold. The strands themselves stay whole, for their letters hang on a chain of strong bonds.
3. **Cooler: the primers pair.** Two long strands would take a long time to find each other again. The short primers are there in huge numbers and are quicker. One sits down on each strand.
4. **Warm: the enzyme fills in.** At each primer it adds letters, always towards the 3' end. It runs through the stretch and on beyond it, until the round ends. Now there are two pieces. Each has one old and one new strand.
5. **After round 2.** All four strands were copied. Look at the copies of the *orange* ones. An orange strand begins with a primer, at the edge of the stretch. A copy of it has to stop where it begins. So this copy starts at one dotted line and ends at the other: it has the right length.
6. **After round 3.** Now two pieces of the eight have both strands of the right length. From here on they take over.

::: figure fig:f7-09-first-cycles {fig=f7-09-first-cycles width=1 alt="Six panels with two dotted lines that mark the stretch. 1, start: two long blue strands. 2, hot: the blue strands lie apart. 3, cooler: a short orange primer sits on each blue strand, at opposite ends of the stretch and pointing at each other. 4, warm: two pieces, each of one blue and one orange strand, and the orange strand begins at a dotted line and runs past the other. 5, after round 2: four pieces, and two orange strands reach from one dotted line to the other. 6, after round 3: eight pieces, and two of them are made of two such strands."}
:::
:::

Why three temperatures and not one? Because the three jobs ask for different things. Parting needs heat. Pairing needs coolness, for in hot water a primer falls off again. And an enzyme has a temperature at which it is quickest. The machine goes round between them, and one tour is a *round* or *cycle*.

::: definition def:f7-09-pcr (Polymerase chain reaction) {lean="none: the name of a method"}
The **polymerase chain reaction**, or PCR, makes many copies of the stretch of DNA between two primers. In each cycle heat parts the strands, the primers pair with them, and a DNA polymerase builds a new strand from each primer. The new strands serve as patterns in the next cycle.
:::

The last sentence holds the word *chain*. What one cycle makes, the next one copies. The strand that is copied is called the *template*.

## How many pieces are right?

Have all copies the right length from the first round on? Follow the strands, for each strand is copied once in each round when all goes well.

There are three kinds. The two *old* strands are long at both ends. A copy of an old strand begins at a primer and runs on past the stretch: it is right at one end, so call it *half right*. A copy of a half-right strand is right at both ends. And a copy of a right strand is right again.

The two old strands give two half-right ones in each round, no more. So after $n$ rounds there are $2n$ of them. All the others are right.

::: example ex:f7-09-right-pieces (Count the right pieces in rounds 1 to 5)
Start with one double piece, and let each strand be copied in each round. After $n$ rounds there are $2^n$ pieces.

Each piece has one strand that was a template in the last round, and one that is new. A piece is right in both strands when its template was a right strand. So count the right strands *before* the last round. At that time, after $n-1$ rounds, there were $2^n$ strands, of which 2 were old and $2(n-1)$ half right. That leaves $2^n - 2 - 2(n-1) = 2^n - 2n$ right ones.

After round 3: $2^3 - 2 \times 3 = 2$ right pieces of 8.

After round 5: $2^5 - 2 \times 5 = 22$ right pieces of 32.

After round 30: $2^{30} - 2 \times 30 = 1073741764$ of $2^{30} = 1073741824$. The wrong ones are 60.
:::

| After round | Pieces | Old strands | Half-right strands | Right strands | Right pieces |
| --- | --- | --- | --- | --- | --- |
| 1 | 2 | 2 | 2 | 0 | 0 |
| 2 | 4 | 2 | 4 | 2 | 0 |
| 3 | 8 | 2 | 6 | 8 | 2 |
| 4 | 16 | 2 | 8 | 22 | 8 |
| 5 | 32 | 2 | 10 | 52 | 22 |

@fig:f7-09-right-pieces shows the same count. The long pieces grow by two in a round, the right ones nearly double. That is why a gel at the end shows one sharp band.

::: figure fig:f7-09-right-pieces {fig=f7-09-right-pieces width=1 alt="Five groups of small lines, one for each round. Right pieces are full orange lines, all others are pale longer lines. Round 1: 0 of 2 pieces are right. Round 2: 0 of 4. Round 3: 2 of 8. Round 4: 8 of 16. Round 5: 22 of 32."}
Each line is one double piece. Orange pieces have the right length in both strands, and pale ones have at least one strand that is too long. In the beginning the wrong pieces lead. From round 5 on they are the smaller part.
:::

## Who had the idea, and who made it work

In 1971 Kjell Kleppe and co-workers, in the laboratory of Gobind Khorana, wrote about short pieces of DNA that a polymerase fills in [@kleppe1971]. Near the end they described a plan: two primers, one for each strand, then part, pair and fill in, and go round again, with fresh enzyme each time. It stayed on paper for years. Nobody could yet read the letters of a gene quickly, so nobody knew which primers to make, and each primer was a long labour.

In the 1980s both things had become easy. Kary Mullis and co-workers at the company Cetus came to the idea again and made it work. The paper of 1985, with Randall Saiki as first author, copied a stretch of human DNA about 220,000 times in 20 rounds [@saiki1985].

One trouble was left. The enzyme came from *E. coli*, which lives at the warmth of a body. The heat that parts the strands destroys it. So somebody had to open the tubes in each round and add fresh enzyme.

The help came from a quiet piece of work. In 1969 Thomas Brock and Hudson Freeze had described a bacterium from the hot springs of Yellowstone. It grows best at 70 °C and still grows at 79 °C. They named it *Thermus aquaticus* [@brock1969]. In 1976 its DNA polymerase was purified, and it worked best at 80 °C [@chien1976]. An enzyme from such a place can stand the hot step. In 1988 the group at Cetus used it for the copying [@saiki1988]. The tubes could stay shut. And the primers could now pair in hotter water, where only a good fit holds. So fewer wrong stretches were copied.

From the paper on the microbe to the paper that used its enzyme for copying it took 19 years.

::: check chk:f7-09-colours
Look at the tube after round 2, before anything new happens. There are eight strands. (a) How many are blue? (b) How many are orange and right at both ends? (c) In which round does the first piece appear that has the right length in both strands?
:::
