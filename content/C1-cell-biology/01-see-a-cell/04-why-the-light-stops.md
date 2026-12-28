---
title: Why the light stops
---

The microscope on a school bench is the great-grandchild of Hooke's. It is a **light microscope**: it works by sending ordinary light through a thin specimen and then through lenses that spread the image out until the eye can read it. It has two lenses in a line, as Hooke's did. The lens near the specimen is the objective, and the lens near the eye is the eyepiece. @fig:c1-01-two-lenses shows how they work together.

::: figure fig:c1-01-two-lenses {fig=c1-01-two-lenses width=0.9 alt="A ray diagram of a light microscope. A small arrow is the object below the first lens, the objective, which makes a large image higher in the tube. The second lens, the eyepiece, is above it, and the eye looks through it. Rays are thin straight lines. The total magnification is marked as the product of the two lenses."}
The two lenses of a light microscope. The objective makes an enlarged image, and the eyepiece enlarges that image again. The two magnifications multiply.
:::

The first lens makes an enlarged image of the specimen. The second lens enlarges that image again. Because the second works on what the first made, the two factors multiply. This gives us the first number of any microscope.

::: definition def:magnification (Magnification)
The **magnification** of a microscope is how many times larger the image looks than the real object. In a compound microscope it is the magnification of the objective times the magnification of the eyepiece.
:::

::: example ex:magnification (A four-hundred-power view)
An objective marked 40 and an eyepiece marked 10 give a magnification of
$$ 40 \times 10 = 400. $$
A cell \qty{10}{\micro m} wide then looks \qty{4}{mm} wide, the size of a small seed. Swap the eyepiece for one marked 15, and the magnification rises to 600, and the cell looks \qty{6}{mm} wide.
:::

Magnification is easy. You can always grind a stronger lens, or add one more, and make the image larger. So you might think there is no limit: keep enlarging, and you will see the atoms. This is wrong, and the reason is the heart of this chapter. Look at @fig:c1-01-airy-dots.

::: figure fig:c1-01-airy-dots {fig=c1-01-airy-dots width=0.9 alt="Three panels, each showing two point sources of light seen through a lens. Each point is not a point but a small blurred disc. Panel one, the discs far apart: clearly two. Panel two, closer, the discs overlap, but their bright centres stand apart: still two. Panel three, closer still, the discs merge into one blob: now one. The centre-to-centre distance is printed under each: 0.5, 0.25 and 0.1 micrometres. The place where the two just separate is outlined in the accent colour."}
Two tiny points of light, seen through a lens, as they are brought closer. Each point spreads into a small disc. When the discs overlap too much, the two merge into one blob. More magnification only makes a larger blob, not two dots.
:::

A point of light does not stay a point when it goes through a lens. It spreads into a small bright disc with faint rings, because light is a wave, and waves bend around edges and spread. This spreading is called diffraction. Two points that lie close together make two discs that overlap. Bring them closer and the discs merge, and then no lens on Earth can tell you there were two. Enlarge the merged blob a thousand times and you get a large merged blob. The limit is not in the size of the image; it is in the blur. This gives the second number of a microscope, the one that matters.

::: definition def:resolution (Resolution)
The **resolution** of a microscope is the smallest distance between two points that it can still show as two separate points. A smaller distance means a sharper, better microscope. Do not confuse it with magnification: magnification is how large, resolution is how fine.
:::

In 1873 Ernst Abbe worked out what sets the resolution of a light microscope. He found that it depends on two things only: the wavelength of the light, and how wide a cone of light the objective can gather from the specimen. He measured that width with a number he called the numerical aperture, written NA. A good objective, with oil between it and the slide, reaches an NA of about 1.4. The result is a short rule.

::: law law:abbe (The limit of the light microscope)
The smallest distance $d$ that a light microscope can resolve is set by the wavelength $\lambda$ of the light and the numerical aperture NA of the objective:
$$ d = \frac{\lambda}{2\,\mathrm{NA}}. $$
A shorter wavelength or a wider cone of light gives a smaller $d$, which is a better microscope [@abbe1873].
:::

Now put in the best numbers that visible light allows, and see where the light stops.

::: example ex:green-limit (Why about 0.2 micrometres)
Green light, near the middle of what the eye sees, has a wavelength of about \qty{550}{nm}. Take the best ordinary objective, with $\mathrm{NA} = 1.4$. Then
$$ d = \frac{\qty{550}{nm}}{2 \times 1.4} = \qty{196}{nm} \approx \qty{0.2}{\micro m}. $$
So two points closer than about \qty{0.2}{\micro m} merge into one. This is the limit of the light microscope. It is set by the wavelength of light, not by the skill of the lens maker [@abbe1873].
:::

Here is the answer to your first prediction. Your friend said: grind a stronger lens and the two dots will split. They will not. A stronger lens gives more magnification, not more resolution. The only ways to a smaller $d$ are a wider cone of light, which is nearly used up at $\mathrm{NA} = 1.4$, or a shorter wavelength. Visible light runs from about \qty{400}{nm} to \qty{700}{nm}, so there is little room there. @fig:c1-01-abbe-limit shows the whole range.

::: figure fig:c1-01-abbe-limit {fig=c1-01-abbe-limit width=0.8 alt="A chart of the smallest resolved distance against the wavelength of light, for three numerical apertures 0.25, 0.65 and 1.4, as three straight lines through the origin. A vertical band marks visible light from 400 to 700 nanometres. A dot on the best line, at 550 nanometres, sits at about 0.2 micrometres."}
The resolution $d = \lambda/(2\,\mathrm{NA})$ against wavelength, for three objectives. Even on the best line and at the short, blue end of visible light, $d$ stays near \qty{0.2}{\micro m}. To go much lower you must leave visible light behind.
:::

This limit decides what a light microscope can show you of a cell. A whole cell, \qty{10}{\micro m} to \qty{100}{\micro m} across, is easy. Its nucleus, a few micrometres wide, is easy. A bacterium, about \qty{1}{\micro m} to \qty{4}{\micro m} long, shows as a dim rod. But the thin membrane around the cell, about \qty{4}{nm} thick [@mitra2004], is fifty times finer than the limit, so it shows only as a faint edge, never as the double line it is. The machines that build proteins, about \qty{20}{nm} to \qty{30}{nm} across [@milo2015], are ten times too fine to see at all. For those you need a different kind of light, with a far shorter wave. That is @sec:seeing-the-very-small.

::: simulation sim:resolve (Two dots at the limit) {sim=resolve}
Two points of light sit a chosen distance apart. The program spreads each into its diffraction disc for a chosen wavelength and numerical aperture, adds them, and shows what the eye would see. Turn the magnification up as high as you like: the merged blob only grows. Then bring the wavelength down from red to blue, or widen the aperture, and watch the two dots come apart. It checks that they just separate near $d = \lambda/(2\,\mathrm{NA})$. It leaves out the faint outer rings and treats the lens as perfect, so the real limit of a cheap lens is a little worse.
:::

::: check chk:c1-01-magnify-resolve
A seller offers a toy microscope at "1200 times magnification". Why does this number by itself not tell you whether it can resolve a bacterium?
:::

::: check chk:c1-01-shorter-wave
From @law:abbe, if you could use light of half the wavelength, what would happen to the smallest distance you can resolve?
:::

::: check chk:c1-01-see-membrane
A membrane is about \qty{4}{nm} thick and the limit of the light microscope is about \qty{200}{nm}. Can a light microscope show the membrane as two separate lines? Say why.
:::
