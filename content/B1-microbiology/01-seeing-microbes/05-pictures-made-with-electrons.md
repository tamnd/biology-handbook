---
title: Pictures made with electrons
---

In the 1930s a farmer could see the tobacco mosaic on the leaves of the crop: pale and dark green patches. The juice of such a leaf made other plants ill, even after it had gone through a filter that held back every bacterium. So something was in the juice. With light, nobody could see it.

In 1939 Gustav Kausche, Edgar Pfankuch and Helmut Ruska put a trace of the virus into an [[electron-microscope]] [@kausche1939]. They saw thin rods. Shortly before, Bodo von Borries and the brothers Ernst and Helmut Ruska had shown bacteria with such an instrument [@vonborries1938].

## What stays the same and what changes

You know from Volume C1 why electrons can do this: their wavelength is thousands of times shorter than that of light. Ernst Ruska, who built the first instruments, tells the story in his Nobel lecture [@ruska1987]. The plan is the same as before, with other parts, as @fig:b1-01-three-columns shows:

1. A hot or pointed wire sends out electrons. The column is empty of air, for the molecules of air would throw the electrons off their way.
2. Coils bend the beam, as glass bends light. In a transmission electron microscope the beam passes through a slice of the specimen.
3. Atoms with a heavy nucleus throw electrons out of the beam. Where many of them sit, the picture is dark. More coils enlarge the picture.
4. In a scanning electron microscope a fine beam moves over the surface, line by line. A detector counts the electrons that come out of each place. A computer puts the counts together as a picture of the outside.

::: figure fig:b1-01-three-columns {fig=b1-01-three-columns width=1 alt="Three columns side by side, each with a source at the top, a lens, a cell and a picture at the foot. First column, light goes through: a lamp, a glass lens, a cell on a slide, a second glass lens, and a picture of a rod in one flat colour. Second column, electrons go through: a pointed wire, two magnet coils instead of the lenses, a thin slice between them, and a picture of a cut cell with two lines round it and dots inside. Third column, electrons scan the surface: a pointed wire, a coil, a fine beam that moves over a whole cell, a detector at the side, and a picture of a rod that looks round."}
Three ways to the same cell. Left, light goes through a coloured cell and shows its outline. Middle, electrons go through a thin slice and show the inside. Right, a fine beam scans the surface and shows the outside. The boxes with a cross are coils that act as lenses. Drawings, not to scale.
:::

There is a price in step 1. No air means no liquid water, because it would boil away. So the cell must be dried, or it must be frozen. A living, swimming cell has not been filmed in this way as it is under a light microscope.

## Clear again

And there is an old friend in step 3. A cell is made of carbon, hydrogen, oxygen and nitrogen, all of them light atoms, and so is the film on which it lies. For electrons a bare cell is nearly as clear as it was for light. The first pictures of viruses that attack bacteria, taken in 1940, show pale shadows [@ackermann2011].

The answer was the same as in the 1870s: a stain, now a salt of a heavy metal. Osmium, lead or uranium holds on to membranes, proteins and nucleic acids in a slice and makes them dark. In 1959 Sydney Brenner and Robert Horne used a negative stain: a heavy salt dries round the virus and fills each groove, and the virus stands out pale [@brenner1959; @ackermann2011].

So [[image-contrast>|contrast]] comes back on each new step. Better resolution without contrast has never been enough.

## Was the pocket there?

A cell that is killed, soaked in a heavy metal, dried and cut is no longer the cell that swam. Which parts of the picture belong to the cell, and which to the treatment?

In the 1950s and 1960s people saw round pockets in the membrane of many bacteria, with rings inside like an onion. They got a name, mesosomes, and a place in the schoolbooks. Did they help the cell to breathe? Did they pull the DNA apart? The question that came late was another one: are they there? @fig:b1-01-mesosome shows the two roads on which it was answered.

::: evidence ev:b1-01-is-the-pocket-real (Is the pocket in the living cell?)
*Question.* If pockets are a part of the living cell, each good way to prepare the cell must show them. If the slow chemicals make them, they must be missing when no part of the cell has time to move.

*Method.* Hans Rudolf Ebersold and co-workers took one species, *Bacillus cereus*, at the same stages of its life. One part of the cells was treated in the usual way, with chemicals that soak in slowly. The other part was frozen in a flash, and the ice was replaced in the cold by a solvent that held the chemicals [@ebersold1981].

*Control.* The species, the stage and the cutting are the same on both roads. The one great difference is how fast the cell is brought to a stop.

*Result.* The slow road gave the known pockets. The fast road gave none.

*A second test.* Jacques Dubochet and co-workers went further and left out the fixing, the stain and the drying. They froze bacteria with some glucose, which protects them from damage by ice, cut them with the water still in them as glassy ice, and looked at them in the cold. They report that pockets are no part of such cells and come in large numbers when osmium is used [@dubochet1983].

*Rules out.* That the pocket with rings is a standing part of these cells.

*Open.* An early study froze *Bacillus subtilis* in another way, broke the cells open and did see such bodies [@nanninga1968]. One possible reason is that the cold came more slowly there. Why the membrane folds, and why at certain places, these studies did not settle.
:::

::: figure fig:b1-01-mesosome {fig=b1-01-mesosome width=1 alt="Six panels in two rows. Upper row: a living rod-shaped cell with a wall and a smooth membrane; red drops of a chemical soak in, and a small pocket forms in the membrane; the picture shows a round pocket with rings inside the cell. Lower row: the same living cell; red ice crystals stand for freezing in a flash, and the membrane stays smooth; the picture shows a cell without a pocket."}
One kind of cell, two roads to a picture. Upper row: chemicals soak in slowly, the membrane has time to fold, and the picture shows a pocket. Lower row: the cell is frozen in a flash, and the picture shows a smooth membrane. The pocket is drawn larger than it was. This is a drawing of the result of the two studies.
:::

A thing that comes from the preparation is called an artefact. Your second prediction asked which picture to trust. Here it is the frozen one, but not because cold is always better. It is because the pocket appears with *one* road and vanishes when we take away the slow step that could have made it. A structure earns trust when unlike methods show it, as gold and green light did for the ring (@ev:b1-01-a-ring-in-living-cells).

The frozen way of 1983 grew into one of the great tools of today, [[cryo-electron-microscopy>]]. Volume M7 tells how it works. Chapter 3 shows what it found in the coat of a bacterium.

::: example ex:b1-01-bar-of-a-virus (Reading a size from a bar)
In a picture made with electrons a bar for \qty{100}{nm} is \qty{8}{mm} long on paper. A rod in the picture is \qty{24}{mm} long. Its true length is
$$ L = \frac{24}{8} \times \qty{100}{nm} = \qty{300}{nm}. $$
This fits a tobacco mosaic virus. The magnification of the print is
<!-- bhb:allow U003 M is a magnification here, a number without a unit -->
$$ M = \frac{\qty{8}{mm}}{\qty{100}{nm}} = 80000. $$
If someone prints the picture at half the size, the bar and the rod both shrink. The first result stays right, and the number 80,000 on the edge of the picture becomes wrong. So trust the bar.
:::

@fig:b1-01-six-ways puts the ways of this chapter side by side, for one cell.

::: figure fig:b1-01-six-ways {fig=b1-01-six-ways width=1 alt="Six round fields with the same rod-shaped cell, which has a slight waist. Field a: a hardly visible outline on white. Field b: a dark cell with a pale rim on grey. Field c: a solid red cell on white. Field d: a white cell on a dark ground. Field e: a black ground, a faint outline of the cell and one bright band across its waist. Field f: the cell cut open, with a double line round it, many dots and a pale patch with threads on each side of the waist."}
One dividing *E. coli* in six pictures. The bar holds for all of them. (a) Bright field, no dye. (b) Phase contrast. (c) A simple stain. (d) A negative stain. (e) Fluorescence, with the protein of the ring marked. (f) A thin slice with electrons. Drawings, and no picture is the "true" one.
:::

::: check chk:b1-01-why-no-water
Why can you not watch a bacterium swim in an ordinary electron microscope?
:::

::: check chk:b1-01-which-road
A new structure is seen in 40 of 40 cells after treatment with osmium. A friend says that 40 of 40 shows for certain that it is real. What is wrong with this?
:::

::: check chk:b1-01-pick-a-picture
Choose one of the six pictures of the last figure for each question. (1) Does this cell move? (2) How thick is the envelope? (3) Where in the living cell is one certain protein?
:::
