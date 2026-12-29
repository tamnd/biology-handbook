# The muskrat on the map, 1905 to 1927

How far muskrats (*Ondatra zibethicus*) had spread in Central Europe in each year after a few animals got out near Dobříš, south of Prague, in 1905. J. Ulbrich printed the map in 1930. In 2023 David Shanafelt laid a scan of it over a modern map, drew the outlines again and gave them away as open data.

`extract/areas.csv` holds for each year the area inside the outline in square kilometres, the radius of a circle with this area, and whether the border is complete on the map. `extract/outlines.csv` holds the outlines of six years, made thinner to a few dozen points each, in kilometres east and north of the middle of the outline of 1905. The kilometres are those of the projection UTM zone 33.

**Not every border is complete.** For 1916 to 1919 and 1921 to 1926 a part of the western border may be missing on the old map, so these areas may be too small. The column `complete` says so. There is no outline for 1906.

`fetch.py` downloads the data from Zenodo, compares the checksum and writes both extracts again. `fetch.py --check` compares the extracts with `SHA256SUMS`.

F5, Chapter 13 uses the data in the opening plate, in the figure of the radius, in one evidence block and in one exercise.
