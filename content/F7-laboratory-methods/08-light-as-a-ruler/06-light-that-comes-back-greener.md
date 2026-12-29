---
title: Light that comes back greener
---

Hold a bottle of tonic water in the sun, in front of something black. A faint blue shimmer lies along the side where the sun comes in. The water has no blue dye in it. It holds a little quinine, and quinine takes in light that you cannot see and gives back light that you can.

In 1852 George Gabriel Stokes studied such a solution of quinine. Stokes spread sunlight out with a prism and moved a tube with the solution through the colours. In red, yellow and green the tube stayed dark. In violet and beyond it, where the eye sees nothing, the tube lit up blue [@stokes1852; @valeur2011]. So the light that came out was not the light that went in. Stokes named the effect after a mineral that shows it too, fluorspar.

::: definition def:f7-08-fluorescence (Fluorescence) {lean="none: the name of a physical process"}
**Fluorescence** is light that a molecule gives out within a few nanoseconds after it has absorbed a photon. Its wavelength is as a rule longer than that of the light that was absorbed.
:::

## Up, settle, down

Why longer, and not shorter? Think of a ball in a house with stairs. Somebody throws it up to the third floor in one move. It bounces down a few steps to the landing. Then it falls from the landing to the ground. The fall is shorter than the throw was high.

In a molecule the height is energy, as in @fig:f7-08-up-and-down. An electron cannot have any energy it likes: it has only certain levels, as a stair has only certain steps. There is a group of low levels and, far above it, a group of high ones. Within a group the steps are small, because they belong to the shaking of the atoms.

::: mechanism mech:f7-08-up-and-down (One round of fluorescence)
1. **Up.** The molecule takes up a photon. Its whole energy goes into one electron, which is now on a high level. Only a photon that fits the distance is taken, and this is why the molecule has a colour.
2. **Settle.** The atoms shake against their neighbours, and the electron goes down the small steps to the lowest of the high levels. The lost energy becomes heat. This takes far less than a nanosecond.
3. **Light back.** After some nanoseconds the electron falls to one of the low levels. The energy leaves as a new photon. It is smaller than the first one by the small steps, so the light is redder.
4. **Ready again.** The last small steps end in heat too. The molecule is as it was before, and it can take up the next photon.

::: figure fig:f7-08-up-and-down {fig=f7-08-up-and-down width=1 alt="Four panels with the same ladder: three close steps low down and four close steps high up. An arrow at the left is marked energy. Up: a blue wave comes in, and a dot jumps from the lowest step to the top. Settle: the dot goes down to the lowest of the high steps, with wavy marks for heat. Light back: the dot falls to a low step, and a longer green wave leaves. Ready again: the dot is on the lowest step."}
:::
:::

The drawing shows energies and not places: the electron does not climb anywhere. Redder means a longer wave and a smaller photon. The energy of a photon is inversely proportional to its wavelength. A green protein that takes up light of 488 nm and gives out light of 507 nm loses $1 - 488/507 = 0.037$ of the energy, less than 4 percent, as heat.

Not each photon comes back. In some rounds the electron gets down with heat only. The share of rounds that end with light is the **quantum yield**. For the green protein of many laboratories, EGFP, it is 0.60 [@fpbase2019].

## Why it finds so few molecules

A lamp in a sunlit field is hard to see, and the same lamp at night is seen from far away. That is the difference between the two methods. Absorbance asks how much *less* light arrives, and it compares two large numbers. Fluorescence asks for light where there was none.

It can do this because the light comes back in another colour. A filter in front of the detector stops the blue light of the lamp and lets the green through. The detector also stands to the side, where no beam goes. So the background is nearly dark.

::: estimate est:f7-08-one-bacterium (A thousand green proteins in one bacterium)
A cell of *Escherichia coli* has a volume of about \qty{1}{\micro m^3}, which is $10^{-15}$ litres [@milo2015]. Say that it holds 1,000 molecules of EGFP. Can absorbance see them?

*Concentration.* Divide 1,000 molecules by the Avogadro constant: they are $1.7 \times 10^{-21}$ moles. In $10^{-15}$ litres this makes $1.7 \times 10^{-6}$ moles per litre.

*Absorbance.* At 488 nm the coefficient of EGFP is 55,900 litres per mole and centimetre [@fpbase2019]. The way through the cell is about $10^{-4}$ centimetres. So the absorbance is
$$ 55900 \times 1.7 \times 10^{-6} \times 10^{-4} = 9.5 \times 10^{-6}. $$

*In photons.* Of a million blue photons that go through the cell, the proteins take about 22. The detector would have to tell 1,000,000 from 999,978.

*Fluorescence.* Of these 22, the share 0.60 comes back as green, about 13 photons. They come from a dark background, and a detector that counts single photons can see them.
:::

This is why many methods of the later chapters end in a coloured glow. In a microscope the same light shows *where* the molecules are [[fluorescence-microscopy>|(fluorescence microscopy)]].

## How it fails

*The cell glows by itself.* Some molecules of life fluoresce a little, among them vitamins and chlorophyll. The control is a cell with no label at all, treated in the same way.

*Too much is too dark.* In a strong solution the front layers take all the blue light, and the back stays dark. The signal then rises more slowly than the amount, and in the end it hardly rises. The control is the one of Section 3: dilute and measure again.

*The lamp goes out.* Each round has a small risk. Once in many thousand rounds the excited molecule reacts, often with oxygen, and never glows again. This is **photobleaching**. Ulrich Kubitscheck and co-workers followed single molecules of a green protein in a thick solution. None gave more than about 400,000 photons before it went dark [@kubitscheck2000].

So a film in which the green fades has two explanations. The protein may be broken down, or the light has bleached it. A control cell that is lit only at the start and at the end tells the two apart.

::: check chk:f7-08-shorter-wave
A friend says: "I send in green light of 540 nm and see blue light of 450 nm, so it is fluorescence." What is wrong with this by the four steps?
:::
