---
title: Biomes on two axes
---

Fly from the middle of Africa to the north and look down. Dark green, closed forest gives way to grass with trees here and there, then to a brown desert, then to low shrubs by the Mediterranean Sea. Further north come forests that are bare in winter, then dark conifers, and at last moss and grass with no trees at all. In America or Asia some of the same pictures come back, with other species in them.

A **biome** is a class of ecosystems that share a general look of the plants and a similar climate, on whatever continent they lie. The look means tall trees or low shrubs, closed or open, green all year or bare for a season. The species are not part of the definition. The rainforests of Brazil and of Borneo have hardly a tree species in common, and they are one biome.

::: definition def:l1-02-biome (Biome) {lean="none: a definition of life science with no formal content"}
A *biome* is a class of [[ecosystem]]s that have the same general form of vegetation and a similar climate. The places of one biome need not share species, and they need not touch each other.
:::

@fig:l1-02-world-map shows nine groups of biomes. The map behind it comes from Eric Dinerstein and co-workers, who divided the land into 846 regions of life and put each region into one of 14 biomes [@dinerstein2017]. We joined the 14 into nine to keep the picture readable. The number of biomes is a choice of the people who draw the map. Group 1, for example, also holds the mangroves and the evergreen forests of southern China, which are cooler than Borneo.

::: figure fig:l1-02-world-map {fig=l1-02-world-map width=1 alt="A world map in squares, with nine groups of biomes, each with a colour and a number. Rainforest, 1, lies on both sides of the equator, with savanna, 3, and dry forest, 2, beside it. Desert, 4, crosses north Africa and Arabia and fills the middle of Australia. Temperate groups, 5 to 7, follow, then northern conifer forest, 8, and tundra, 9, in the far north."}
Nine groups of biomes in squares of 1 degree, joined from the 14 biomes of the map of ecoregions [@dinerstein2017]. The map shows what would grow with no farms and towns, as its makers judged it. Areas near the poles look too large on a map of this kind. Grey is ice.
:::

Find the belts of the last sections in it. The rainforest sits on the equator, and desert follows near 25 degrees north, from the Sahara to Arabia. In the south of South America a narrow desert and dry grassland lie east of the Andes, in their rain shadow.

## The same colours on axes

Robert Whittaker drew the biomes in another way in the 1970s. He left the map and used two axes: the mean temperature of the year and the rain of the year [@whittaker1975]. Each place on Earth is a point there, and each biome is an area. His diagram has been copied into many textbooks of ecology. Does it hold when you test it with open data?

We took 4,608 weather stations with the mean rain and temperature of 1991 to 2020 [@wmonormals2023], and read from the map in which biome each station stands. Then we divided the plane into cells of 2.5 °C and 250 mm, and wrote into each cell the group that most of its stations belong to. @fig:l1-02-biome-axes is the result.

::: figure fig:l1-02-biome-axes {fig=l1-02-biome-axes width=1 alt="A plot with the mean temperature of the year across and the rain of the year up, from 0 to 4,000 millimetres. Each filled cell has the number of the commonest group. Tundra, 9, and northern forest, 8, lie at the cold end, which has little rain. Desert, 4, runs along the bottom from 2.5 to 30 degrees. Temperate forest, 7, fills the middle, and rainforest, 1, the warm and wet top right."}
The commonest group of biomes for each temperature and rain, in the colours and numbers of @fig:l1-02-world-map. A cell has at least 4 stations. In a pale cell the commonest group has less than half of the stations. Data: 4,512 stations in 125 cells.
:::

First look at the empty part: there are no cold places with much rain, because cold air holds little vapour. Next follow the lowest row from left to right. With less than 250 mm of rain you go from tundra through dry grassland to desert, and from 2.5 °C on it is desert almost all the way. Then go up along the warm side, at 25 °C or more: desert, savanna, a pale band in which savanna, dry forest and rainforest are mixed, and above 1,500 mm the rainforest.

The table gives the data of six groups. Half of the stations have less than the middle value, and half have more. Eight of ten lie between the two outer values.

| Group | Stations | Temperature, middle (eight of ten), °C | Rain, middle (eight of ten), mm |
| --- | --- | --- | --- |
| 1 Tropical rainforest | 537 | 25.6 (17.9 to 27.9) | 1,833 (1,074 to 3,264) |
| 3 Savanna | 341 | 25.4 (18.9 to 29.1) | 971 (418 to 1,588) |
| 4 Desert | 438 | 17.5 (6.0 to 27.1) | 170 (49 to 433) |
| 7 Temperate forest | 1,653 | 10.3 (6.3 to 15.8) | 761 (527 to 1,361) |
| 8 Northern conifer forest | 318 | 2.5 (−2.2 to 5.4) | 604 (383 to 816) |
| 9 Tundra | 76 | −0.2 (−10.4 to 6.2) | 556 (222 to 1,552) |

How good are two numbers, then? Suppose that you know only the cell of a place, and you name the commonest group of that cell. For the 4,512 stations of the figure you would be right 3,072 times, and $3072/4512 = 0.68$. It still fails for about one station in three.

Some of the misses are the fault of the data. Weather stations stand in towns and at airports, often in a valley, while the map shows the hills. The table has 498 from the United States and 9 from the Democratic Republic of the Congo. Some come from sharp borders on the map, because in the field one biome passes into the next over many kilometres. And some are biology, which is the subject of the next section.

::: lab lab:l1-02-draw-your-climate (Draw your climate) {kind=data data=climates-and-biomes minutes=60 control="the same diagram for a place of another biome"}
*Question.* Do the rain and the temperature of your place fit the biome of the map, and what grows there today?

*Your prediction.* Write down how many dry months your place has, and in which group of @fig:l1-02-biome-axes it falls.

*You need.* The table of stations of this chapter, or the climate means of the weather service of your country; squared paper or a spreadsheet; a pencil in two colours. WorldClim gives such means for any point on land [@fick2017].

::: safety
All of this can be done at a table. If you go out to look at the plants, stay on paths, keep off the road, take water, shade and a companion in hot weather, and go inside when you hear thunder. Watch for snakes and ticks in long grass. Pick nothing, and leave the place as you found it.
:::

1. Find the station that is nearest to your home and has all twelve months. Note its height above the sea and its distance from you.
2. Draw the twelve bars of rain. Put the curve of temperature over them, with 10 °C at the height of 20 mm.
3. Mark the dry months, in the drawing and by the rule.
4. Add up the rain and take the mean of the temperatures. Find your cell in @fig:l1-02-biome-axes and your square in @fig:l1-02-world-map. Write down whether the two agree.
5. Do the same for one place in another biome.
6. Name three wild plants near your home, and say whether they fit the look of the biome.

*What you should see.* A place near the equator often has bars in all months and a flat curve. A place with a monsoon has one tall group of bars. Far from the equator the curve makes a hill in the north and a valley in the south.

*What could be wrong.* The station may lie much higher or lower than your home. The means may come from other years than ours. On farmland the plants show what people do.

*Leave.* Take nothing from the field. Write the station, the years and the source on the diagram.

*Next.* Compare the means of 1961 to 1990 with those of 1991 to 2020 at your station, if both exist. Chapter 17, People in the web, comes back to the difference.

We have done steps 1 to 5 with Thakhek and Changi for @sec:rain-with-a-season. We have not done step 6 in the field.
:::

::: check chk:l1-02-three-places
Use @fig:l1-02-biome-axes to name the likely group for (a) 27 °C and 2,400 mm, (b) 20 °C and 100 mm, (c) 9 °C and 700 mm. In which case are you least sure, and what does the figure tell you about it?
:::
