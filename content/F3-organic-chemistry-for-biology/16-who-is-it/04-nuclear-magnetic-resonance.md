---
title: Nuclear magnetic resonance
---

The third question is the deepest: what is the carbon skeleton? Mass and infrared light narrow the field, but they do not draw the frame. Nuclear magnetic resonance does. It looks at the hydrogen atoms one neighbourhood at a time, counts them, and reports who sits next to whom. From those reports you can draw the skeleton. In 1946 two groups, one at Harvard and one at Stanford, first saw nuclei answer a magnetic field in bulk matter [@purcell1946] [@bloch1946]. The method they opened is now the chemist's finest ruler of structure, and the same physics scans a human body.

## A nucleus answers the field it feels

The nucleus of a hydrogen atom, a single proton, behaves like a tiny magnet. Put the molecule in a strong magnetic field and each proton lines up with the field or against it. A pulse of radio waves flips the protons, and as they settle back they give off a signal at a frequency set by the field they feel. Here is the point that makes the method work: a proton does not feel the full outside field, because the electrons around it shield it a little. A proton near an electron-poor atom, such as an oxygen, is shielded less and answers at one place; a proton on a plain carbon chain is shielded more and answers at another. So the frequency reports the neighbourhood of each proton.

::: definition def:f3-16-nmr (Nuclear magnetic resonance) {lean="none: a term of chemistry, not a statement of mathematics"}
**Nuclear magnetic resonance**, written NMR, reads the hydrogens of a molecule in a strong magnetic field. Each nucleus acts as a small magnet and answers a radio pulse at a frequency set by the field it feels, which depends on the atoms around it. The spectrum plots the signal against that frequency. From the number, the position, the area and the splitting of the peaks, NMR counts the hydrogens and tells which ones sit next to which, so it draws the carbon skeleton.
:::

The spectrum carries four readings, and together they draw the frame. The number of separate signals, the position of each, the area under each, and the splitting of each. Take them in turn on ethanol, whose spectrum is @fig:f3-16-nmr-spectrum.

## Four readings draw the skeleton

The number of signals counts the kinds of hydrogen. Each signal is one set of hydrogens in the same neighbourhood. Ethanol, $\mathrm{CH_3CH_2OH}$, shows three signals, because it has three kinds of hydrogen: the three on the $\mathrm{CH_3}$, the two on the $\mathrm{CH_2}$, and the one on the $\mathrm{OH}$.

The position of each signal is its chemical shift. It is measured in parts per million, written ppm, from a reference set at zero, and it reports the neighbourhood.

::: definition def:f3-16-chemical-shift (Chemical shift) {lean="none: a term of chemistry, not a statement of mathematics"}
The **chemical shift** is the position of a signal on the NMR scale, in parts per million (ppm) from a reference at zero. A hydrogen near an electron-poor atom, such as an oxygen, is shielded less and sits at a higher shift, further to the left; a hydrogen on a plain carbon chain sits at a low shift, near 1 ppm. The chemical shift reads the neighbourhood of each kind of hydrogen.
:::

In ethanol the $\mathrm{CH_3}$ sits low, near 1.2 ppm, because it is a plain chain end. The $\mathrm{CH_2}$ sits higher, near 3.7 ppm, because it is next to the electron-poor oxygen. The $\mathrm{OH}$ gives a signal whose shift varies [@mcmurry2023]. So the shift already says which hydrogens are near the oxygen and which are not.

The area under each signal counts the hydrogens in that neighbourhood. The instrument reports the areas as a set of steps or numbers, and the areas sit in the ratio of the hydrogen counts. In ethanol the three signals have areas in the ratio 3 to 2 to 1, which matches three hydrogens on the $\mathrm{CH_3}$, two on the $\mathrm{CH_2}$ and one on the $\mathrm{OH}$. The count of hydrogens in each group is a direct reading.

## The splitting counts the neighbours

The fourth reading is the richest. A signal is often not one line but a close group of lines, and the number of lines counts the hydrogens on the neighbouring carbon. A set of hydrogens with $n$ hydrogens on the next carbon is split into $n+1$ lines. This is the $n+1$ rule, and it comes from the small magnetic fields of the neighbouring protons, which add to or take from the outside field in a few set ways. @fig:f3-16-nmr-splitting draws the rule for ethanol.

In ethanol the $\mathrm{CH_3}$ has the $\mathrm{CH_2}$ as its neighbour, with two hydrogens, so the $\mathrm{CH_3}$ is split into $2+1=3$ lines, a triplet. The $\mathrm{CH_2}$ has the $\mathrm{CH_3}$ as its neighbour, with three hydrogens, so the $\mathrm{CH_2}$ is split into $3+1=4$ lines, a quartet. A triplet next to a quartet is the sign of an ethyl group, $\mathrm{CH_3CH_2}$, joined to something else, and chemists read it at a glance.

::: figure fig:f3-16-nmr-spectrum {fig=f3-16-nmr-spectrum width=0.95 alt="A nuclear magnetic resonance spectrum on an axis marked parts per million, running from about 5 on the left down to 0 on the right, with a reference line at 0 labelled TMS. Three signals stand up from the baseline. A quartet of four lines near 3.7 is labelled CH2, next to oxygen, area 2. A single line near 2.5 is labelled OH, area 1. A triplet of three lines near 1.2 is labelled CH3, area 3. Under each signal a small step shows its area, in the ratio 2 to 1 to 3. A caption reads three signals: the CH2 is a quartet, the CH3 a triplet, and the areas count the hydrogens."}
The NMR spectrum of ethanol, a worked illustration with the shifts and the splitting from the standard spectrum [@mcmurry2023]. Three signals, so three kinds of hydrogen. The $\mathrm{CH_2}$ near 3.7 ppm is a quartet, split by the three hydrogens of the $\mathrm{CH_3}$; the $\mathrm{CH_3}$ near 1.2 ppm is a triplet, split by the two of the $\mathrm{CH_2}$. The areas are 2 to 1 to 3.
:::

::: figure fig:f3-16-nmr-splitting {fig=f3-16-nmr-splitting width=0.9 alt="A picture of the n plus 1 rule on the ethanol skeleton. On the left, the structure CH3-CH2-OH with an arrow from the CH2 group to the CH3 group and back. On the right, two outcomes. The CH3 looks at its neighbour the CH2, which has 2 hydrogens, so it is split into 2 plus 1 equals 3 lines, drawn as a triplet. The CH2 looks at its neighbour the CH3, which has 3 hydrogens, so it is split into 3 plus 1 equals 4 lines, drawn as a quartet. A caption reads a set of hydrogens is split into one more line than the hydrogens on the next carbon."}
The $n+1$ rule on ethanol. A set of hydrogens is split into one more line than the number of hydrogens on the neighbouring carbon. The $\mathrm{CH_3}$, next to two hydrogens, is a triplet; the $\mathrm{CH_2}$, next to three, is a quartet. The splitting counts the neighbours and so joins the carbons into a chain.
:::

Put the four readings together and the skeleton appears. Three kinds of hydrogen; one kind near oxygen; counts of 3, 2 and 1; and a triplet beside a quartet that marks an ethyl group. That is a $\mathrm{CH_3}$ joined to a $\mathrm{CH_2}$ joined to an oxygen with its own hydrogen: ethanol. NMR has drawn the frame that mass and infrared light only hinted at.

## Carbon also answers

Hydrogen is not the only nucleus that answers. The carbon-13 nucleus answers too, and a carbon-13 spectrum shows one signal for each kind of carbon, so it counts the carbons directly. The signals are weak, because only about 1.1 in 100 carbons is carbon-13, but a modern instrument gathers them. For a chemist the hydrogen spectrum and the carbon spectrum together are the strongest single tool for a structure, which is why NMR answers the deepest question.

::: check chk:f3-16-signals
An NMR spectrum of a molecule shows three signals. What does the number of signals count?
:::

::: check chk:f3-16-shift
One signal sits near 3.7 ppm and another near 1.2 ppm. Which set of hydrogens sits nearer an electron-poor oxygen, and how do you know?
:::

::: check chk:f3-16-splitting
A set of hydrogens shows as a triplet, three lines. How many hydrogens sit on the neighbouring carbon, and by which rule?
:::
