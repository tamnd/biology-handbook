---
title: Seeing the very small
---

The light microscope stops at about \qty{0.2}{\micro m} because the wave of visible light is a few hundred nanometres long. To see finer, you need a far shorter wave. In the 1920s physicists found a strange and useful fact: a moving electron behaves like a wave, and the faster it moves, the shorter its wave. An electron pushed through a large voltage has a wave thousands of times shorter than light. If you could build a microscope that used a beam of such electrons in place of light, its resolution could be thousands of times finer.

That is what Max Knoll and Ernst Ruska did. In 1931, in Berlin, they built the first microscope that made an image with a beam of electrons in place of a beam of light, bent not by glass lenses but by coils that make magnetic fields. By 1933 their instrument could show finer detail than any light microscope [@ruska1987]. Ruska lived to receive the Nobel Prize in Physics for it, in 1986. This is the **electron microscope**.

::: definition def:electron-microscope (The electron microscope)
An **electron microscope** makes its image with a beam of electrons in place of light. Because a fast electron has a far shorter wave than light, the limit of @law:abbe is far smaller, and the microscope resolves parts thousands of times finer than a light microscope can. Magnetic coils take the place of glass lenses, and the whole path must be under vacuum, because electrons are stopped by air.
:::

How short is the electron's wave? Short enough to be startling.

::: estimate est:electron-wave (The wave of a fast electron)
An electron pushed through a voltage $V$ gains the energy $eV$, all of it motion. For an everyday electron microscope $V$ is about \qty{100}{kV}. The momentum is then $p = \sqrt{2 m_\mathrm{e} e V}$, and the wave, by the rule of de Broglie, is $\lambda = h/p$:
$$ \lambda = \frac{\const{h}}{\sqrt{2\,\const{m_e}\,\const{e}\,V}} = \frac{\const{h}}{\sqrt{2 \cdot \const{m_e} \cdot \const{e} \cdot \qty{1e5}{V}}} \approx \qty{4}{pm}. $$
That is about \qty{0.004}{nm}, some 130,000 times shorter than green light. A full treatment, which allows for the electron moving near the speed of light, gives a slightly shorter \qty{3.7}{pm}, but the point stands: the wave is in picometres.
:::

A wave of \qty{4}{pm} is far shorter even than the space between atoms, which is about \qty{0.2}{nm}, or \qty{200}{pm}. So for an electron microscope the wavelength is no longer what holds it back. The limit now comes from the magnetic lenses, which bend the outer electrons a little too much and cannot be made perfect. In practice the best electron microscopes resolve points less than a nanometre apart, close to the spacing of single atoms, and the finest of them show the atoms themselves [@ruska1987]. @fig:c1-01-wavelength-ladder sets all these lengths on one ladder.

::: figure fig:c1-01-wavelength-ladder {fig=c1-01-wavelength-ladder width=0.9 alt="A ladder of lengths with powers of ten, from one millimetre down to one picometre. Marked on it: the wavelength of green light about 550 nanometres, the resolution of the light microscope about 200 nanometres, a ribosome 20 to 30 nanometres, a membrane about 4 nanometres, the spacing of atoms about 0.2 nanometres, and the wave of a 100 kilovolt electron about 4 picometres. The accent colour joins the electron wave to the atom spacing."}
The lengths of this chapter on one ladder. The wave of a fast electron (bottom) is far shorter than the wave of light (near the top) and shorter than the gap between atoms. That is why the electron microscope can reach the finest parts of a cell.
:::

The reward is detail that light can never give. A membrane, too thin for the light microscope to split, shows in an electron microscope as a sharp double line. The machines that build proteins show as separate grains. The folded layers inside a mitochondrion, the coat around a virus, the fine threads of the skeleton of a cell, all come into view. @fig:c1-01-light-vs-electron puts the two microscopes side by side on the same cell.

::: figure fig:c1-01-light-vs-electron {fig=c1-01-light-vs-electron width=0.95 alt="Two pictures of the same corner of a cell, side by side. On the left, as a light microscope shows it: the outline, the nucleus, and a few soft blurs, nothing sharp below a fifth of a micrometre. A scale bar of one micrometre. On the right, as an electron microscope shows it: the membrane as a sharp double line, separate grains that are the protein-building machines, and the layered inside of a mitochondrion. A scale bar of 200 nanometres."}
The same piece of a cell by light (left) and by electrons (right). The light microscope gives the whole cell and its nucleus; the electron microscope gives the membrane as a double line and the parts that light can only blur. The right-hand picture is a real electron micrograph, used under an open licence recorded in the image library.
:::

There is a price, and it is steep. An electron microscope works only in a vacuum, so no living thing can go in it. The specimen must be dried or frozen, cut into slices far thinner than a cell, and often stained with heavy metals so that the electrons scatter. Everything you see in it is dead and still. This is the great trade. The light microscope shows a living cell swimming, dividing, streaming, but blurs anything below \qty{0.2}{\micro m}. The electron microscope shows the finest parts in sharp detail, but only of a cell that has been killed and prepared. Neither by itself tells the whole story, and a biologist uses both.

So the chain of tools matches the chain of sizes. Your eye reaches down to about \qty{0.1}{mm}, the width of a thin hair, enough to see a frog egg as a dot. The light microscope reaches to \qty{0.2}{\micro m}, enough for cells and their larger parts. The electron microscope reaches to the size of atoms, enough for every part of a cell. @sec:see-a-cell-across-scales lays the chain out in full.

::: check chk:c1-01-why-vacuum
Why can you not put a drop of living pond water into an electron microscope and watch the little animals swim?
:::

::: check chk:c1-01-wave-not-limit
The wave of a 100 kV electron is about \qty{4}{pm}, far smaller than the \qty{0.1}{nm} that the best electron microscopes resolve. So what, and not the wavelength, sets the real limit?
:::

::: check chk:c1-01-which-tool
You want to watch a living cell divide, and a classmate wants to count the layers inside one mitochondrion. Which of you needs the light microscope, and which the electron microscope? Give your reason.
:::
