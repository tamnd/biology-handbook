---
title: The membrane is a fluid
---

To call the membrane a fluid is to say its parts move. This property, how freely the lipids and proteins of a membrane drift sideways within the sheet, is its **membrane fluidity**. A fluid lets its pieces slide past one another; a solid holds them in place. How could anyone tell which the membrane is, when the parts are far too small to watch one by one? In 1970 Larry Frye and Michael Edidin found a way. They took two cells with different proteins in their skins, joined them into one, and watched to see whether the two sets of proteins would mix. @fig:c1-05-fusion-strip follows the joined cell over time.

::: evidence ev:membrane-is-fluid (Is the membrane a fluid or a solid?)
*Question.* Do the proteins in a cell membrane sit still, or do they drift sideways through the sheet?

*Method.* Frye and Edidin fused a mouse cell and a human cell into one cell with two sets of membrane proteins. They used a virus to make the two cells join. To tell the two sets apart, they tagged the mouse surface proteins with an antibody that glows green and the human surface proteins with an antibody that glows red. Just after fusing, the joined cell was half green and half red. They then watched the colours under the microscope and counted how many cells had fully mixed colours over time, at \qty{37}{°C} [@frye1970].

*Control.* To check that the mixing was the lipids and proteins drifting, and not the cell building new proteins all over the surface, they repeated the fusion while blocking the cell's own work: drugs that stop protein making (puromycin, cycloheximide and chloramphenicol) and drugs that cut off the cell's energy supply. None of these stopped the colours from mixing. Only cooling the cells slowed the mixing down.

*Result.* Just after fusing, at 5 minutes, the colours were still in separate halves. By 40 minutes more than nine in ten of the joined cells had their red and green proteins fully mixed around the whole surface [@frye1970]. The mixing needed no new protein and no energy, but it stopped when the cells were cold.

*Rules out.* It rules out a solid membrane with proteins fixed in place, which could never mix. It rules out mixing by new proteins being built, because the drugs that stop protein making did not stop the mixing. The one thing left is that the proteins already there drift sideways through the sheet. A warm membrane lets them drift; a cold one slows them, the mark of a fluid.

*Open.* The experiment showed the proteins move but did not measure how fast, and it did not show whether every protein is free to drift or some are held. Later work found that many proteins are indeed penned into small regions by the cell's inner scaffold, so the membrane is a fluid, but not everywhere an open one.
:::

::: figure fig:c1-05-fusion-strip {fig=c1-05-fusion-strip width=1 alt="A strip of four round cells left to right, marking time after fusion. First at 0 minutes: one cell, left half covered in green dots, right half in red dots, a sharp line between. Second at a few minutes: the line is blurred, some dots have crossed. Third around 20 minutes: green and red are spread more evenly. Fourth at 40 minutes: green and red dots are mixed evenly all over the cell. Below, a small plot shows the fraction of fully mixed cells rising with time toward over 0.9 by 40 minutes."}
The Frye and Edidin experiment. A fused mouse and human cell, mouse proteins green and human proteins red. The two sets start in separate halves and mix fully within about 40 minutes at \qty{37}{°C}. The strip must show the sharp line at 0 minutes and the even mix at 40 minutes. Over nine in ten cells are mixed by 40 minutes.
:::

## How fast do the parts move?

The mixing in 40 minutes tells us the membrane is a fluid. We can turn the same experiment into a rough speed, using the random walk of Chapter 2. A protein drifting sideways does not head in a straight line; it is knocked this way and that by the lipids around it, so it takes a two-dimensional random walk. Chapter 2 gave the rule for such a walk: the mean square distance covered grows as $\langle r^2 \rangle = 4 D t$ in two dimensions, where $D$ is the diffusion constant.

::: estimate est:protein-speed (How fast does a membrane protein drift?)
A mixed cell is a bag a few micrometres across, so a protein has to travel of order $r = \qty{10}{\micro m}$ to spread from one half over the whole surface. It does this in a time of about $t = \qty{40}{min} = \qty{2400}{s}$. Rearranging the random walk rule,
$$ D \approx \frac{r^2}{4 t} = \frac{(\qty{10}{\micro m})^2}{4 \times \qty{2400}{s}} \approx \qty{0.01}{\micro m^2/s}. $$
So a membrane protein drifts with a diffusion constant near \qty{0.01}{\micro m^2/s}. This is a rough figure from two round numbers, but careful tracking of single proteins gives values in the same range, from about \qty{0.001}{\micro m^2/s} to \qty{0.1}{\micro m^2/s}.
:::

The lipids are smaller and drift faster. Tracking single lipids in the plasma membrane of a living cell gives a diffusion constant near \qty{1}{\micro m^2/s}, about a hundred times the protein value [@lagerholm2017]. We can turn that into the rate at which a lipid swaps places with its neighbour.

::: estimate est:lipid-jumps (How often does a lipid change places?)
A lipid takes up a width of about $a = \qty{0.8}{nm}$, so swapping with a neighbour means a step of that size. From the two-dimensional walk, one step of size $a$ takes a time $\tau \approx a^2 / (4D)$. With $D = \qty{1}{\micro m^2/s} = \qty{1e6}{nm^2/s}$,
$$ \tau \approx \frac{(\qty{0.8}{nm})^2}{4 \times \qty{1e6}{nm^2/s}} \approx \qty{1.6e-7}{s}. $$
So a lipid changes places with a neighbour about ten million times a second. The sheet is not merely soft; at the scale of one molecule it churns.
:::

There is one move the lipids almost never make. Drifting sideways is cheap, but for a lipid to flip from one face of the bilayer to the other, its water-loving head must pass through the dry oily middle. That is the thing the head avoids, so flip-flop is rare: a given lipid may take hours or days to cross, where it makes its ten million sideways steps each second. @fig:c1-05-crawl-map sets the easy move against the hard one.

::: figure fig:c1-05-crawl-map {fig=c1-05-crawl-map width=0.85 alt="A patch of bilayer. A thin crooked arrow runs sideways along one face, labelled easy, sideways drift, ten million steps a second. A thick blocked arrow points from the top face down through the oily middle to the bottom face, with a cross on it, labelled rare, flip-flop, hours. The crooked sideways arrow and the blocked crossing arrow sit side by side."}
Two moves a lipid can make. Sideways drift within a face is fast and constant. A flip across to the other face is rare, because the water-loving head will not cross the oily middle. Not to scale.
:::

::: misconception mis:fluid-means-weak
A fluid membrane sounds flimsy, as though the cell might spill at a touch. It does not. The membrane is fluid in the plane of the sheet, so the parts slide sideways, but it is strongly held across the sheet, because no part will leave the water-fearing core for the water. A fluid in two directions and a firm wall in the third. @lab:beet-leak shows a whole membrane holds its red pigment in, and only heat that breaks the sheet lets it out.
:::

::: check chk:c1-05-cold-membrane
In the Frye and Edidin experiment, cooling the cells slowed the mixing. Explain why a lower temperature should slow a fluid membrane, using the random walk.
:::

::: check chk:c1-05-flip-vs-slide
A lipid makes its sideways step ten million times a second but flips to the other face only once in hours. Why is one move so much easier than the other?
:::
