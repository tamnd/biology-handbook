---
title: A shuttle for the electrons outside
---

A runner sprints for a bus, and glycolysis in the leg muscles fills NADH by the billion. All of it lies in the cytosol. The chain that could empty it is a short way off, behind the inner membrane. And that membrane has no door for NADH.

So you send the electrons without the carrier. Put them on a molecule that has a door, take them off on the other side, and send the empty molecule back.

An **electron shuttle** is a set of enzymes and carriers that moves the electrons of NADH across the inner membrane, or into it, while NADH itself stays where it is. Animals have two of them (@fig:m2-07-shuttles).

::: figure fig:m2-07-shuttles {fig=m2-07-shuttles width=1 alt="Two panels with the inner membrane as a band, the matrix above it and the outside below. Left, malate with aspartate: outside, oxaloacetate takes the electrons of NADH and becomes malate; malate goes up through the membrane; in the matrix it becomes oxaloacetate and a new NADH; a dashed arrow, aspartate, goes back down. Right, glycerol 3-phosphate: outside, NADH turns dihydroxyacetone phosphate into glycerol 3-phosphate, and an enzyme in the membrane passes two electrons to ubiquinone."}
The matrix is above and the cytosol below, and red arrows are electrons. Left: malate carries them through the membrane, and a new NADH appears in the matrix. Right: glycerol 3-phosphate gives them to an enzyme on the outer face of the membrane, and they land on ubiquinone.
:::

## Malate goes in, aspartate comes out

Follow the left panel. In the cytosol, NADH gives its two electrons to oxaloacetate, and oxaloacetate becomes malate. This is the last step of the citric acid cycle, run the other way. Malate has a door in the membrane. In the matrix malate becomes oxaloacetate again, and a NAD of the matrix becomes NADH. The electrons enter the chain at complex I.

One problem is left. The carbon must go back, or the cytosol would soon run out of oxaloacetate. But oxaloacetate has no door. So it takes an amino group from glutamate and becomes [[amino-acid|aspartate]], which does have one. Outside, the amino group is taken off again. This is why the whole thing is called the malate-aspartate shuttle [@broeks2021].

## Glycerol 3-phosphate stops at the door

The right panel has fewer parts. In the cytosol, NADH gives its electrons to dihydroxyacetone phosphate, one of the two halves from the cut of Chapter 4. That makes glycerol 3-phosphate. It does not go in. A second enzyme sits on the outer face of the inner membrane and holds an FAD. It takes the electrons and passes them to ubiquinone in the membrane [@broeks2021].

The electrons have missed complex I, and with it four protons. That is the price: $4/4 = 1$ ATP for each NADH, and two for each glucose. It is the difference between 32 and 30.

## Why does the cheap way cost more?

Why does any cell use the way that loses an ATP? Look at what the malate way has to do. In the cytosol NAD is mostly empty, and in the matrix far more of it is full. So the shuttle must push electrons from a place with few to a place with many.

::: example ex:m2-07-uphill-shuttle (How steep is the climb?)
A review gives the potential of the pair NAD⁺/NADH in a cell as −229 millivolts in the cytosol and −320 millivolts in the matrix [@glancy2021].

*The climb.* The difference is $320 - 229 = 91$ millivolts, or 0.091 volts. Electrons run by themselves towards the higher potential, and that is out of the matrix. So the shuttle has to pay. For two electrons it is $2 \times 96.485 \times 0.091 \approx 17.6$ kilojoules per mole of NADH.

*The payment.* When aspartate goes out and glutamate comes in, one proton comes into the matrix with them, and one positive charge in all. The voltage across the membrane is about 180 millivolts [@glancy2021]. One mole of charges through 0.180 volts gives $96.485 \times 0.180 \approx 17.4$ kilojoules.

*Compare.* The two numbers are almost the same. The voltage of the membrane pays for the climb.
:::

So this way is not free either. It takes about one proton for each NADH, which makes a quarter of an ATP. The malate way then gives a little under 32.

The glycerol 3-phosphate way has a fall in place of a climb. From −229 millivolts to ubiquinone at about +45 it is downhill for the electrons by more than a quarter of a volt. So this way goes on even when NADH in the cytosol is low. You pay an ATP, and you get speed and a fixed direction.

## Which tissue uses which?

::: compare cmp:m2-07-two-shuttles (Two shuttles)
| | Malate with aspartate | Glycerol 3-phosphate |
| --- | --- | --- |
| What crosses the membrane | malate in, aspartate out | nothing |
| Where the electrons arrive | NADH in the matrix | ubiquinone |
| Protons moved for two electrons | 10 | 6 |
| ATP for one glucose | about 32 | 30 |
| Where it counts most in mammals | liver, heart, brain | brown fat, muscle, brain |
:::

The last row sums up many papers [@broeks2021; @call2026]. Most tissues have both, and in people few of the shares have been measured in living tissue. So a sentence such as "muscle gives 30 and liver gives 32" is a rule for the exam and not a law of the body.

In insects the flight muscles run on the glycerol 3-phosphate way [@mesquita2021]. There speed matters more than one ATP in sixteen.

::: check chk:m2-07-red-cell-shuttle
A red blood cell has no mitochondria. Does it need a shuttle? How does it empty its NADH? (Chapter 5, When oxygen is short.)
:::

Now all electrons are on the line. What happens if the line stops?
