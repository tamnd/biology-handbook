---
title: The sound picture
---

Two people stand under the same tree and argue. "It goes up at the end." "No, it goes down." Then one of them opens an app that draws each sound while it is heard. The bird calls again, and there is the note on the screen: a short dark stroke that rises.

## Three directions

::: definition def:l5-07-sound-picture (Sound picture) {lean="none: a definition in words; no formal statement is made"}
A **sound picture** is a drawing of a sound in which time runs across, pitch runs up, and a darker mark means a louder sound. Its technical name is spectrogram.
:::

The [pitch]{.idx} of a sound depends on how often the air swings in one second. One swing in a second is one hertz, and a thousand are one kilohertz, \qty{1}{kHz}. A note of \qty{4}{kHz} is 4,000 swings in a second. A pure, steady note of \qty{4}{kHz} gives one level line at the height of 4. @fig:l5-07-picture-strip has a harder case, a whistle that rises.

::: mechanism mech:l5-07-from-sound-to-picture (From a sound to its picture) {lean="none: steps of a computation told in words"}
1. The microphone gives a wave: the push of the air at each moment.
2. The program cuts out a short piece, for example two hundredths of a second.
3. It works out which pitches are in this piece, and how strong each one is.
4. It turns the strengths into one column of squares, dark for strong.
5. It moves on a little and does the same again. All columns side by side are the picture.

::: figure fig:l5-07-picture-strip {fig=l5-07-picture-strip width=1 alt="Five steps. 1, a wave whose swings get closer: the sound of a rising whistle. 2, a short piece in the middle of the wave is marked in red. 3, bars for the strength of each pitch, low pitch at the bottom: one bar is long. 4, the same bars turned into one column of squares, dark where the bar is long. 5, many columns side by side show a dark line that rises."}
The five steps, worked out for a whistle that rises. No bird was recorded for this figure: the wave is made by arithmetic.
:::
:::

::: example ex:l5-07-how-long-a-piece (A long piece blurs, a short piece blurs too)
A piece that lasts \qty{0.02}{s} can tell two pitches apart when they differ by about $1/0.02 = 50$ hertz. A wren sings up to 40 notes in a second [@adwwren], so one note and its gap last $1/40 = 0.025$ seconds. The piece of 0.02 seconds is shorter than this, and the notes stand apart.

Take a piece of \qty{0.1}{s}. Now pitches \qty{10}{Hz} apart can be told, for $1/0.1 = 10$. But each piece holds $0.1/0.025 = 4$ notes, and the trill becomes a grey band. Sharp in pitch is blurred in time.
:::

## How to read one

Read the axes first: how many seconds, up to which pitch? Then look for shapes, and try them on @fig:l5-07-three-pictures.

| Shape | Sound |
| --- | --- |
| thin level line | a steady whistle |
| line that climbs or falls | a whistle that goes up or down |
| thin upright stroke | a click |
| many equal strokes in a row | a trill |
| lines stacked like a ladder | a harsh or nasal note |
| grey cloud with no edge | wind, traffic, rain |
| dark band for minutes | often insects |

::: figure fig:l5-07-three-pictures {fig=l5-07-three-pictures width=1 alt="Three schemes with the same axes: time from 0 to 5 seconds across, pitch from 0 to 8 kilohertz up. (a) The spotted dove: a few thick marks at the bottom, near 1 kilohertz or lower. (b) The great tit: ten pairs of notes, the first of each pair near 5 kilohertz and the second near 4. (c) The wren: a dense row of steep strokes between 3 and 8 kilohertz in six blocks, with a block of thin clicks before the last trill."}
Three schemes, drawn by us after published descriptions, with no recording and no shades of loudness. Pitch and pace follow the sources in the text. The times of the dove's notes and the place of each stroke of the wren are our guess.
:::

The three songs have nothing in common. The coos of the spotted dove lie between 0.4 and \qty{1.1}{kHz} [@shieh2016]. The great tit has pairs of notes. The first is near 4.5 to \qty{5}{kHz} and the second near 3.5 to \qty{4.5}{kHz}, a pair about every half second [@hailsgreattit]. The wren packs trill after trill into about five seconds [@hailswren], round a mean pitch of about \qty{5.5}{kHz} [@adwwren]. With one look you can say which of the three it is, although you have heard none of them.

A picture also tells why you miss birds. The chorus of cicadas in Hong Kong fills about 2 to \qty{8}{kHz} [@to2021], where most small birds sing.

## What the pictures have shown

::: evidence ev:l5-07-city-tits (The same bird, a higher song)
*Question.* Do great tits in noisy towns sing at another pitch than great tits in the quiet country?

*Method.* Emily Mockford and Rupert Marshall recorded males at 20 places in the United Kingdom, in towns and near them. They measured the lowest pitch of the songs on sound pictures [@mockford2009].

*Control.* Each town had a quiet place in the country as its partner. The mean noise was 57 decibels in towns and 43 in the country.

*Result.* The lowest pitch was about \qty{0.48}{kHz} higher in the towns.

*Rules out.* It rules out that a great tit has one fixed pitch by which you can name it.

*Open.* The comparison does not show what in a town makes the song higher. Loud singing can raise the pitch, too.
:::

So a sound picture names a bird by its pattern, and pitch gives a range. In Hong Kong the song of the common tailorbird began near \qty{2.3}{kHz} at the edge of the city and near \qty{2.9}{kHz} inside it [@to2021]. The *cheeup* stays a *cheeup*.

::: simulation sim:l5-07-songpicture (Three sounds that no bird made) {sim=songpicture}
The program makes three sounds of one second by arithmetic: a level tone at \qty{4}{kHz}, a whistle that climbs from 2.5 to 5.5 kHz, and a trill of twelve falling notes. It cuts each sound into pieces of 16 milliseconds, finds the pitches in each piece, and sets the pieces side by side as columns. The tone gives one line at \qty{4}{kHz}, the whistle a slope, and the trill twelve strokes.

*What it leaves out.* Wind, traffic, echoes and other birds. The trill is a made-up pattern and belongs to no species.

*What to change.* `-window 2048` cuts longer pieces of 64 milliseconds. The line of the tone becomes thinner, but the twelve notes of the trill run into one. The song is the same, and only the picture is different.
:::

**Ten minutes.** Take a free app or program that shows a sound picture. Whistle a level note, then a rising one, then clap. Find the three marks. Say your own name: the stacked lines are your voice. Then let it listen at the window for one minute, and mark on paper what is bird, what is traffic and what you do not know. Record no talk of other people.

::: check chk:l5-07-read-it
A sound picture shows: first a level line at \qty{3}{kHz} for one second, then a gap, then ten thin upright strokes in one second. Put the sound into words.
:::

::: check chk:l5-07-two-birds
In one picture a row of falling strokes near \qty{5}{kHz} and thick marks near \qty{0.7}{kHz} stand above each other at the same time. How many birds may be singing, and why was this hard to hear?
:::
