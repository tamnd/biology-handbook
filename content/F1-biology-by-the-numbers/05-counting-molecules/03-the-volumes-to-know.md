---
title: The volumes to know
---

To turn a concentration into a count you need the volume of the cell, so a few cell volumes are worth carrying in the head, in the spirit of the benchmarks of Chapter 4. The [[cell-size>|size of a cell]] is taken up in Volume C1; here we want its volume, and in a unit that makes the counting easy. That unit is the femtolitre.

The femtolitre is tied to the micrometre by a clean identity worth learning once. A cube one micrometre on each side has a volume of one cubic micrometre, and that volume is exactly one femtolitre:
$$ \qty{1}{\micro m^3} = \qty{1e-15}{L} = \qty{1}{fL}. $$ {#eq:f1-05-femtolitre}
This is why the volume of a bacterium is so convenient. An *E. coli* is about a cubic micrometre, so it is about one femtolitre, and a femtolitre is $10^{-15}$ of a litre. Carry the identity of @eq:f1-05-femtolitre and you can slide between the size of a cell and a volume in litres without a second thought.

Three volumes cover most of cell biology, each good to about a factor of two. A bacterium such as *E. coli* is about one femtolitre. A budding yeast cell is larger, about forty femtolitres. A typical human cell is larger again, a few thousand femtolitres, which is a few picolitres. @fig:f1-05-cell-volumes draws the three to scale, and the table gathers them with their conditions and sources.

| Value | Organism | Condition | Source |
| --- | --- | --- | --- |
| \qty{1}{fL} | *E. coli* | one cell, growing in rich broth; the same as \qty{1}{\micro m^3} | [@milo2015] |
| \qty{40}{fL} | budding yeast | one cell; from about 20 to \qty{80}{fL} with the stage of growth | [@milo2015] |
| \qty{2000}{fL} | a human cell | a typical cell, about 2 to \qty{4}{pL}; it varies with the kind of cell | [@milo2015] |

::: figure fig:f1-05-cell-volumes {fig=f1-05-cell-volumes width=0.85 alt="Three cells drawn to scale against a volume axis marked in femtolitres by powers of ten, from one to ten thousand. A small rod on the left is Escherichia coli at one femtolitre, the same as one cubic micrometre. A middle round cell is budding yeast at about forty femtolitres. A large round cell on the right is a human cell at about two thousand femtolitres, which is two picolitres. A note on the axis reads one femtolitre is one cubic micrometre. The cells grow from left to right by thousands, so a human cell holds a few thousand times the volume of a bacterium."}
Three cell volumes to carry, drawn to scale on a volume axis by powers of ten. An *E. coli* is about \qty{1}{fL}, a yeast cell about \qty{40}{fL}, and a human cell about \qty{2000}{fL}, which is \qty{2}{pL}. A human cell holds a few thousand times the volume of a bacterium, so at the same concentration it holds a few thousand times the count.
:::

The spread of volumes is the reason a count and a concentration are not the same thing. A reagent held at one concentration is one count of molecules in an *E. coli* and a few thousand times that count in a human cell, because the human cell is a few thousand times larger. The concentration has not changed; the volume has. Hold the three volumes, and you can read any concentration as a count in whichever cell you mean, as the next section does.

The volumes are benchmarks, not exact figures. A cell has no single size, as Chapter 2 showed and Volume C1 takes up in full, and an *E. coli* grown fast is larger than the same strain grown slowly [@schaechter1958]. So carry each volume as an [[honest-range|honest range]]: a bacterium near \qty{1}{fL}, a yeast near \qty{40}{fL}, a human cell near a few \unit{pL}. A count built from such a volume is good to about a factor of two, which is all the nanomolar rule of the next section promises.

::: check chk:f1-05-litre-identity
Without a calculator, give the volume of an *E. coli* in litres, and say why \qty{1}{\micro m^3} and \qty{1}{fL} are the same volume.
:::

::: check chk:f1-05-human-vs-ecoli
A human cell is about \qty{2000}{fL} and an *E. coli* is about \qty{1}{fL}. At the same concentration of a protein, about how many times as many copies does the human cell hold?
:::

::: check chk:f1-05-range
Why are these volumes quoted as "about", with a range, rather than as exact numbers? Give one condition that changes the volume of a bacterium.
:::
