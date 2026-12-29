---
title: A squid with a giant nerve
---

A squid that takes fright shoots off backwards. Its body is a bag of muscle, the mantle, full of sea water. The whole mantle tightens at once, the water leaves through a narrow funnel in front, and the animal flies the other way.

The order comes through nerve fibres of a giant size. John Zachary Young found in the 1930s that clear threads in the mantle, which one could take for blood vessels, are single nerve fibres that set off the jet [@keynes2005]. The fibre of a nerve cell, or [[neuron>]], is called an *axon*. The axons that Hodgkin and Bernard Katz used at Plymouth were 0.5 mm to 0.7 mm thick [@hodgkin1949]. That is the lead of a mechanical pencil. You can push a wire into it.

@fig:f5-11-squid-axon shows where the nerve lies.

::: figure fig:f5-11-squid-axon {fig=f5-11-squid-axon width=1 alt="Panel a: a squid 60 centimetres long, seen from above, arms and tentacles on the left, fins on the right. In the mantle, nerves spread like a fan from two points, and the thickest runs to the rear. Panel b: a piece of the axon, 0.5 millimetres thick, beside a pencil lead of the same thickness. A glass tube 0.1 millimetres thick lies inside the axon and is joined to a meter, whose other end is in the sea water."}
The animal and its nerve. (a) In the mantle the giant nerves spread like a fan from two points. The rearmost one is the thickest. (b) A piece of the axon, drawn to scale beside the lead of a mechanical pencil, with the glass electrode of 1939 inside. The fans are simplified.
:::

::: organism org:f5-11-squid {organism=loligo-forbesii fig=fig:f5-11-squid-axon}
Size: about 60 cm long [@schwiening2012]. Home: the sea; the animals of this chapter came from the waters off Plymouth. Way of life: it flees backwards by a jet of water. Why biologists study it: its giant axon is thick enough for a wire inside.
:::

## A wire inside

In the summer of 1939 Hodgkin and Huxley pushed a thin glass tube with salt water down the inside of such an axon. The meter between the tube and the sea outside showed 45 mV, with the inside negative. This is the [[resting-potential>]]: a living cell keeps its inside at a lower voltage than its outside.

Then they gave the nerve a small shock and saw the spike, or [[action-potential>]]. For about a thousandth of a second the voltage leapt up and came back. The first published spike was 86 mV high [@hodgkin1964].

Do the sum, because the sum is the discovery. The inside started at -45 mV and rose by 86 mV. So it reached $-45 + 86 = +41$ mV. For a moment the inside was *positive*.

The old theory could not allow this. It said that a resting membrane lets only potassium through, and that in a spike the membrane breaks down and lets everything pass. A membrane with a hole in it has no voltage. So the spike should climb to zero and stop there. The short report in *Nature* came out in October 1939 [@hodgkin1939]. By then there was a war, and about seven years went by before they were back at the squid [@schwiening2012].

## Something pulls it up

What could pull the inside above zero? Look at the salt. The axon holds about 350 mM of potassium and 50 mM of sodium, and the sea around it 10 mM of potassium and 450 mM of sodium [@hodgkin1964]. Potassium ions tend to leave and sodium ions tend to enter. Each of them carries a positive charge.

Suppose that the membrane lets only potassium through. A few ions leave, the inside becomes negative, and this voltage holds the others back. With sodium it is the other way round: a few ions enter, and the flow stops at a positive voltage. For each ion there is one voltage at which its flow in equals its flow out. It is called the [[nernst-potential>]], and Volume F8 works it out from the concentrations.

This gave an idea that one can test. At rest the membrane is mostly open for potassium. In a spike it opens for sodium. If that is right, a nerve in water with less sodium must have a lower and slower spike.

::: evidence ev:f5-11-sodium (Does sodium from outside make the spike?)
*Question.* Does the height of the spike depend on the sodium in the water around the nerve?

*Method.* Hodgkin and Katz recorded the spike with an electrode inside the axon. They mixed the sea water with a sugar solution that has the same osmotic pressure, so the water held only a part of the normal sodium [@hodgkin1949].

*Control.* Each run stood between two runs in normal sea water, and the nerve came back to its first height.

*Result.* The table gives the means. With half of the sodium the top of the spike was 21 mV lower, and the voltage rose at about half of its normal speed. At three tenths of the sodium the inside hardly became positive. The voltage at rest changed by about 2 mV only.

*Rules out.* It rules out the breakdown of the whole membrane. It also rules out harm by the changed water, because the nerve recovered.

*Open.* The experiment does not show the sodium current itself, and it does not say how the membrane opens or what shuts it again.
:::

| Sodium outside, share of normal | 0.3 | 0.5 | 0.715 | 1 |
|---|---|---|---|---|
| Change of the top, measured | -44 mV | -21 mV | -9 mV | 0 |
| Change of the sodium voltage, computed | -30 mV | -17 mV | -8 mV | 0 |
| Greatest speed of the rise, share of normal | 0.22 | 0.53 | 0.75 | 1 |

The first two rows agree in direction and roughly in size. The top of a spike lies below the voltage of sodium, because other ions pull it down at the same time. To say how much, we need an equation.

::: check chk:f5-11-overshoot
In another axon the inside stands at -48 mV at rest and the spike is 90 mV high. How far above zero does the top lie? What would the old theory of the breakdown have predicted for the height of the spike?
:::
