---
title: Food as fuel
---

A resting body runs at about 100 watts, and that energy has to come from somewhere. It comes from food. The link between the plate and the power is the subject of this section, and once you have it you can move freely between the two: from a day's food in kilocalories to an average power in watts, and back.

Start with the units, because food and physics use different ones. Physics measures energy in joules. Food is sold in kilocalories, often printed as Calories with a capital C, which is a source of much confusion: one food Calorie is one kilocalorie, a thousand of the small calories of old chemistry. The bridge is one fixed number: one kilocalorie is 4184 joules [@atwater1903]. Hold that, and any food label becomes a figure in joules you can reason with.

Now the day. A typical adult eats about 2000 kilocalories a day, give or take, and a resting body spends its energy at about 100 watts. These two facts are the same fact, seen from the two sides of the balance, and the arithmetic ties them together.

::: estimate est:f1-10-food-to-watts (Does a day's food match 100 watts?)
A day's food is about $E = \qty{2000}{kcal}$. In joules that is
$$ E = \qty{2000}{kcal} \times \qty{4184}{J/kcal} \approx \qty{8.4e6}{J}. $$
A day is $t = \qty{86400}{s}$. The average power is the energy divided by the time:
$$ P = \frac{E}{t} = \frac{\qty{8.4e6}{J}}{\qty{86400}{s}} \approx \qty{97}{W}. $$
So a 2000-kilocalorie day is an average power of about 97 watts, which rounds to the 100-watt benchmark of @sec:the-hundred-watt-animal. The match is not a coincidence: it is the balance of the body. Over a steady day the energy in as food equals the energy out as heat and work, so a 2000-kilocalorie diet and a 100-watt output are two names for one thing.
:::

The balance was first closed with care by Wilbur Atwater and Francis Benedict at the end of the nineteenth century. They built a sealed room, a respiration calorimeter, large enough for a person to live in for days, and they measured both sides of the ledger at once: the energy of the food that went in, and the heat and work that came out, caught by the water that carried the heat away and by the gases the person breathed. The two sides agreed to within a few per cent [@atwater1903]. A person, like Lavoisier's guinea pig, is a slow fire, and the fire's fuel is food. @fig:f1-10-food-to-power draws the plate turning into the steady output.

::: figure fig:f1-10-food-to-power {fig=f1-10-food-to-power width=0.85 alt="On the left a plate holds a day's food, labelled two thousand kilocalories. An arrow leads to the right, where a bulb glows steadily, labelled one hundred watts. Along the arrow a short calculation reads two thousand kilocalories equals about eight point four million joules, divided by eighty-six thousand four hundred seconds in a day, equals about ninety-seven watts. The picture shows that a whole day's food, spread evenly over the day, is the same as a steady output of about one hundred watts."}
A day's food becomes a steady power. Two thousand kilocalories, spread over the 86,400 seconds of a day, is about 97 watts, close to the 100-watt resting benchmark. The arrow is the balance of the body: energy in as food equals energy out as heat and work. From @est:f1-10-food-to-watts.
:::

The kinds of food differ in how much energy they pack by weight, and these densities are worth knowing because they let you read a meal without a label. Fat holds about 9 kilocalories a gram. Carbohydrate and protein hold about 4 kilocalories a gram each. Pure alcohol holds about 7. These are the Atwater factors, the rounded energy values Atwater fixed for food [@atwater1903]. So a tablespoon of oil, about 14 grams of fat, carries roughly 120 kilocalories, while a level teaspoon of sugar, about 4 grams of carbohydrate, carries roughly 16. Fat is the densest common fuel, which is why the body stores its long-term energy as fat and not as sugar: more joules for less weight to carry.

One more comparison fixes how much energy a day of food holds. A fully charged mobile phone battery holds about 10 to 15 watt-hours, which is about 40,000 to 50,000 joules. A day's food, at $8.4 \times 10^{6}$ joules, is roughly 170 phone batteries. A person at rest, then, runs on the energy of nearly two hundred phone charges a day, and gives all of it back to the room as heat. The body is a far larger energy store than the gadgets we carry, which is easy to forget because the body refuels itself quietly three times a day.

::: check chk:f1-10-kcal-to-joule
One kilocalorie is how many joules? Turn a 500-kilocalorie meal into joules.
:::

::: check chk:f1-10-day-power
Show that a 2500-kilocalorie day is an average power of about 120 watts. Which everyday object from @sec:the-hundred-watt-animal is this close to?
:::

::: check chk:f1-10-densities
Fat holds about 9 kilocalories a gram and carbohydrate about 4. Why does the body store its long-term energy as fat rather than as sugar?
:::
