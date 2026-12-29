---
title: Petunias that turned white
---

Pull a violet petunia apart and rub a petal on wet paper. The stain that it leaves is an anthocyanin, a pigment that lies dissolved in the cells of the petal. The plant builds it from colourless parts, and a chain of enzymes does the work. The first enzyme of the chain that belongs to this path is *chalcone synthase*. Without it no pigment is made, and the petal is white.

So the gene of chalcone synthase was a good gene to play with. The result of each trial can be seen from across the room, and a white petunia lives as well as a violet one.

## More gene, less colour

Napoli, Lemieux and Jorgensen gave petunias (*Petunia hybrida*) one more chalcone synthase gene, with a strong [[promoter]] in front of it [@napoli1990]. In a normal plant this gene is read in the flower at the right time. The added one was to be read hard and everywhere.

A strong promoter gives much [[messenger-rna]], and much message gives much protein (Chapter 5, Transcription). In the flowers the opposite came out.

::: evidence ev:g2-12-white-petunias (Is the extra gene to blame?)
*Question.* Do the white flowers come from the extra gene, or from the treatment that puts genes into plants?

*Method.* Plants grew from single cells that had received the extra gene. Their flowers were looked at, and the amount of message was measured in petals [@napoli1990].

*Control.* Hundreds of plants that had gone through the same treatment with other genes.

*Result.* Of the plants with the extra chalcone synthase gene, 42 percent had white or patterned flowers. Of the hundreds of control plants, none had. In white petals the message of the plant's *own* gene was down 50-fold. It still came at its usual time. When a branch turned back to violet, the messages of both genes went up together.

*Rules out.* That the treatment harms the colour. That the extra gene fell into the plant's own gene and broke it: a broken gene does not come back, and it does not come back in step with another.

*Open.* It does not say what passes from one gene to the other, nor why 58 percent of the plants stayed violet.
:::

A second group, around Alexander van der Krol and Joseph Mol in Amsterdam, had tried two genes of the same path. With either of them, up to a quarter of the plants had paler flowers [@vanderkrol1990]. So it was not a quirk of one gene. Napoli and her co-workers called it *co-suppression*: two genes that go down together. The word names the fact and claims no cause. That was wise, for each cause that came to mind had a hole.

- *The protein is too much, and the plant slows down.* But the plants never had too much. They had too little from the start.
- *The extra gene uses up something that the other gene needs.* Then other genes with strong promoters should do the same to chalcone synthase, and they do not.
- *The two genes touch each other in the nucleus.* This could be. But then why would the *message* be the thing that is missing, while the genes are whole?

What the two genes share is their sequence. The silence follows the letters. It hits the genes that look like the added one, and it leaves the others in peace.

::: example ex:g2-12-none-of-hundreds (What does "none of hundreds" tell us?)
Suppose the treatment by itself turned 1 plant in 100 white. Take 300 control plants. (The two numbers are made up. The paper says "hundreds".) *How likely is it that not one of the 300 is white?*

Each plant stays violet with a chance of 0.99, so all 300 do so with

$$ 0.99^{300} = 0.049 $$

So with 300 plants we would miss such a treatment effect only in 5 of 100 tries. For an effect of 42 percent the chance is $0.58^{300}$, which is less than $10^{-70}$. *Think about it.* "None" is a strong answer when many were asked. Out of ten plants it would mean little: $0.99^{10} = 0.90$.
:::

## A fifty-fold loss

Fifty times less message is a big step. There are two ways to get there. The gene may be read less, or the message may be lost faster. In Chapter 10, Gene control in bacteria, you met the steady level of a message, the ratio $s/k$ of the rate $s$ of its making and the constant $k$ of its loss. A level that is 50 times lower means that $s$ is 50 times smaller, or $k$ is 50 times larger, or a mix of both.

::: example ex:g2-12-fifty-fold (Where can a factor of 50 come from?)
A message has a half-life of \qty{100}{min} in a petal. (Made-up number.) The gene is read as before, and only the loss is faster. *Which half-life gives a level that is 50 times lower?*

The constant $k$ is $\ln 2$ divided by the half-life. So the level $s/k$ goes with the half-life, and the new half-life is $\qty{100}{min}/50 = \qty{2}{min}$. Such a message would be gone soon after it leaves the nucleus. *Think about it.* A thing that does this must be fast, and it must meet nearly each message.
:::

To tell the two cases apart, one can measure how often the gene is read, apart from how much message there is. In several plants with silenced genes the genes were read as usual, and the message was lost afterwards [@hamilton1999]. Then something in the cytoplasm must know which messages to destroy.

Plants gave a second clue. A virus whose RNA carried a piece of a silenced gene could not grow in the plants in which this gene was silent. The plant treated the virus as if it were the message [@hamilton1999]. We come back to this in @sec:what-small-rnas-do-in-nature. We look for something that carries letters, for only letters can pick out a sequence.

In a patterned flower all cells have the same genes, and yet one cell is violet and its neighbour white. So the silence is a *state* of a cell, passed on when it divides, and not a change of the letters of its DNA.

::: check chk:g2-12-coat-of-other-gene
A friend adds an extra gene for a leaf enzyme to a petunia, with the same strong promoter. The flowers stay violet in all plants. Which of the three explanations in the list does this speak against?
:::

::: check chk:g2-12-half-white
In a patterned flower the violet parts have as much chalcone synthase message as a normal flower, and the white parts have a fiftieth. White makes up half of the petal. You grind up the whole petal. How much message do you find, compared with a normal petal? What does this tell you about measuring in mixtures?
:::
