---
title: Heavy DNA in a tube
---

Drop an egg into a glass of tap water, and it sinks. Stir in salt, spoon by spoon, and at some point the egg lifts off the bottom and hangs in the water. It has found a liquid as dense as itself. If you pour the glass with much salt below and little salt above, the egg stops halfway down, and it stays there.

Matthew Meselson and Franklin Stahl did this with DNA. Their glass was a small cell with windows in a spinning steel rotor, and their salt was caesium chloride.

## A salt solution that sorts by density

Caesium is a heavy atom. A strong solution of its chloride can be 1.7 times as dense as water, and so is DNA. Now spin the solution fast. The heavy ions are pulled outward, and they do not all pile up at the wall, because diffusion spreads them again. After many hours the two effects balance. The solution is then a little less dense near the axis and a little denser near the wall, with an even slope between.

::: definition def:g2-03-density-gradient (Density gradient) {lean="none: a state of a solution"}
A **density gradient** is a solution whose density rises evenly from one end of the vessel to the other. A molecule in it moves until the solution around it is as dense as the molecule, and there it stays.
:::

A piece of DNA that lies too far in is denser than the liquid, so it moves out. A piece that lies too far out moves in. The pieces gather in one narrow band (@fig:g2-03-gradient). Its place depends on their density and not on their length.

::: figure fig:g2-03-gradient {fig=g2-03-gradient width=1 alt="Three drawings. At the start, salt and pieces of DNA are spread evenly through the cell of a centrifuge. After 20 hours at 44,770 turns per minute the salt is denser at the outer end, light DNA has gathered in one narrow band and heavy DNA in another band farther out. Below, a scale of density has light DNA at 1.710, hybrid DNA at 1.717 and heavy DNA at 1.724 grams per cubic centimetre."}
Above: the cell of the centrifuge at the start and after 20 hours. Below: the three densities that DNA from *E. coli* can have when its nitrogen is heavy, light, or one strand of each.
:::

This was new. In a usual [[centrifugation>|run in a centrifuge]] you ask how fast something sinks. Here you wait until nothing moves any more, and you ask where it stands [@meselson1957].

## How to make DNA heavy

The bases of DNA hold much nitrogen. Nearly all nitrogen in nature is the [[isotope]] ¹⁴N. There is also ¹⁵N, with one neutron more. It is not radioactive, and in chemistry it behaves almost the same. A cell takes what it gets.

Bacteria that grow for 14 generations in food with ¹⁵N as the only nitrogen have heavy DNA. How much heavier is it? In the tube the two kinds differ by \qty{0.014}{g/cm^3} in density [@meselson1958]. With a density of 1.71 this is less than one part in a hundred. But the density of the salt rises so gently that a step of 0.014 parts the two bands by several times their own width.

## The switch

Now the plan is ready. Grow the bacteria in heavy food. Then add a tenfold excess of light nitrogen, all at once. From this moment each new piece of DNA is light. Take samples as the cells go on dividing, and ask of each: where are the bands?

::: evidence ev:g2-03-meselson-stahl (Which model survives the tube?)
*Question.* When DNA is copied, where does the old material go: into one of the two copies, into both by halves, or in small parts into every strand?

*Method.* Matthew Meselson and Franklin Stahl grew *E. coli*, strain B, for 14 generations with ¹⁵N and then switched to ¹⁴N. They took samples for about four generations. A detergent opened the cells. The DNA went into caesium chloride and spun at 44,770 turns in a minute for 20 hours. Photographs in ultraviolet light showed the bands, since DNA absorbs this light [@meselson1958].

*Control.* DNA of cells that had only heavy or only light nitrogen marked the two outer places. Two samples were also mixed after the cells had been opened, one from the start and one from later. The mixture showed the bands of both and no new one.

*Result.* After one generation all the DNA stood in one band halfway between heavy and light. After two generations there were two bands of about equal strength: one halfway, one light. The halfway band did not move toward the light one in later generations. It only got weaker. When the halfway DNA was heated, it gave two kinds of piece, one with the density of heated heavy DNA and one with that of heated light DNA, in equal amounts.

*Rules out.* The conservative model, which needs a heavy band after one generation. The dispersive model too: its band should drift toward light, and heating should give one kind of piece.

*Open.* The paper speaks of two "subunits" that stay whole, and not of two strands. The two authors did not claim more than they had seen. Later work showed that heat does part the strands, and that the subunits are single strands.
:::

@fig:g2-03-shares puts numbers to it. We measured how dark the bands are in the printed photographs of the paper, and drew the share of each kind as a circle. The lines are not fitted to the circles. They come from the count of strands in @prop:g2-03-two-old-strands.

::: figure fig:g2-03-shares {fig=g2-03-shares width=1 alt="A graph of the share of the DNA in each band against generations in light medium. The heavy curve falls from 1 to 0 at one generation. The hybrid curve rises from 0 to 1 at one generation, then falls to one half at two, one quarter at three and about one eighth at four. The light curve starts at one generation and rises to seven eighths. Measured points lie on or close to the curves."}
The share of heavy, hybrid and light DNA after the switch. Lines: the semiconservative model. Circles: our reading of the printed bands of Meselson and Stahl (1958). A photograph gets less dark than it should where a band is strong, and this may be why the late circles for hybrid DNA lie a little high.
:::

Where does the shape of the lines come from? After a whole number $n$ of rounds the hybrid share is

$$ \frac{2}{2^n}. $$

With $n = 1$ it is 1, with $n = 2$ it is $1/2$, with $n = 3$ it is $1/4$. Cells in a flask do not divide in step. Some are a little ahead and some behind, so the curve bends smoothly between the whole numbers. It falls by half in each generation, like the [[half-life]] of a radioactive atom.

::: simulation sim:g2-03-meselson (Three ways to copy, round by round) {sim=meselson}
The program `meselson` starts with one heavy double helix. It copies all DNA for two rounds in heavy food and four rounds in light food, once by each of the three models. After each round it prints the bands and draws the tube, with densities from the paper of Meselson and Stahl [@meselson1958]. It writes the table to `sims/G2/meselson/out/`. In the semiconservative model the share of hybrid DNA after 1, 2, 3 and 4 light rounds is 1, 0.5, 0.25 and 0.125. That is $2/2^n$ each time. The conservative model never makes a hybrid. The dispersive model has a single band in each round, and it moves slowly towards the light side. The mean density after the last round is 1.7109 g/cm³ in all three. So the mean cannot tell the models apart, and the bands can.

*What it leaves out.* All helices are copied at the same moment. In a real culture some cells are ahead of others, so a sample between two rounds has mixed bands. Real bands also have a width, since molecules move by diffusion and break. And the old nitrogen inside the cell is not used up at once.

*What to change.* In the folder `sims`, run `go run ./G2/meselson -start light -medium HL`. Light DNA now spends one round in heavy food and one in light food. Write down the bands of each model before you look. Then run it with `-medium LL -pieces 1`, so that no strand is ever cut. Which two models can you no longer tell apart, and why?
:::

## Read the bands yourself

::: lab lab:g2-03-read-the-bands {kind=data data=meselson-stahl-1958 minutes=40 alt="A table with six samples of the experiment of 1958, with the darkness of the heavy, the hybrid and the light band in each, from which the shares are worked out."}
You have the darkness of the bands as we read them from the figure in the paper. Darkness is the area under a peak, in units of its own. It is close to proportional to the amount of DNA.

| Generations after the switch | Heavy | Hybrid | Light |
| --- | --- | --- | --- |
| 0 | 98 | 0 | 0 |
| 0.3 | 99 | 60 | 0 |
| 0.7 | 25 | 81 | 0 |
| 1.0 | 0 | 143 | 0 |
| 1.9 | 0 | 54 | 56 |
| 3.0 | 0 | 54 | 127 |

1. Work out the share of the hybrid band in each row. For the second row: $60/(60 + 99) = 0.38$.
2. The semiconservative model predicts 0, 0.375, 0.77, 1, 0.54 and 0.25. Draw both sets against the generations.
3. Which of your points is farthest from its line? Think of a reason in the photograph and of one in the cells.
4. Now look for the row that rules out the conservative model, and for the row that rules out the dispersive one. Write one sentence for each.

The full table has 22 bands with their places in millimetres. In it you can test one more prediction: does the hybrid band stand halfway between the other two?
:::

::: pitfall pit:g2-03-one-generation (One generation is not enough)
Many people remember the experiment by its first result: one band in the middle. That result rules out the conservative model only. A dispersive copy would give the same band. The two bands of the second generation, and the heated DNA, decide between the other two.
:::

## Whole chromosomes do it too

A year before, Herbert Taylor, Philip Woods and Walter Hughes had looked at the root tips of broad beans. They fed the roots with radioactive thymidine while the DNA was copied, and then moved them to food without it. In the first division after that, both halves of each chromosome were marked. In the next division one half was marked and the other was not [@taylor1957]. That is the pattern of the hybrid band, seen on chromosomes through a microscope.

::: check chk:g2-03-heavy-again
Bacteria with light DNA go into heavy food for exactly one generation, and then back into light food for exactly one. Which bands do you see at the end, and in which shares?
:::

::: check chk:g2-03-smear
Somebody repeats the experiment and finds, after one generation, a broad smear from light to heavy with no clear band. Name a fault in the preparation that could give this.
:::
