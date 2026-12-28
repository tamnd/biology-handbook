# songpicture

The simulation of L5, Chapter 7. An app shows a bird song as a picture, with time from left to right and pitch from the bottom to the top. How does a sound become a picture, and what does the picture not show?

## The model

The program makes three sounds of one second by arithmetic, with 32,000 measurements in a second. No bird made them.

- **tone**: a pure tone of 4 kHz.
- **whistle**: a note that rises from 2.5 to 5.5 kHz at a steady speed in 0.8 seconds.
- **trill**: twelve equal notes. Each falls from 5.5 to 4 kHz in 45 milliseconds, and a new one starts each 80 milliseconds.

The picture is a short Fourier transform. The program cuts a piece of 512 measurements (16 milliseconds) out of the sound and fades it in and out with a Hann window, so that the cut makes no noise of its own. The fast Fourier transform, written out in `main.go` in about 30 lines, finds how much of each pitch is in the piece. This is one upright column. Then the program moves 5 milliseconds to the right and does it again. The rows are 32,000/512 = 62.5 Hz apart. A level of 0 decibels is a tone of full strength, and -20 decibels is one tenth of its height.

## Run

```sh
cd sims
go run ./L5/songpicture -out L5/songpicture/out
```

Flags: `-tone` (4000), the pitch of the pure tone in hertz; `-window` (512), the length of a piece, a power of two from 64 to 8192; `-hop` (160), the step to the next piece; `-out`; and `-wav`, a folder for the three sounds as WAV files, so that you can listen to them. With no `-out`, the program prints the pictures as text. Nothing in it is random, so it has no seed.

## Output

- `tone.csv`, `whistle.csv`, `trill.csv`: the pictures. Each row is one column of the picture, with the level in decibels for each pitch from 2 to 7 kHz. An empty place is below -40 decibels.
- `lines.csv`: the loudest pitch of each column.
- `windows.csv`: the same sounds with pieces of 64 to 4,096 measurements.
- `pictures.txt`: the three pictures as text.
- `summary.json`: the main numbers.

The tone is one line at 4,000 Hz in all 197 columns. The line of the whistle climbs from 2,500 to 5,500 Hz. The trill shows twelve separate notes. `windows.csv` shows the price of a sharp line:

| Length of a piece | Rows apart | Notes seen in the trill | Width of the line of the tone |
| --- | --- | --- | --- |
| 2 ms | 500 Hz | 12 | 1,500 Hz |
| 16 ms | 62.5 Hz | 12 | 187.5 Hz |
| 32 ms | 31.25 Hz | 12 | 94 Hz |
| 64 ms | 15.6 Hz | 1 | 47 Hz |
| 128 ms | 7.8 Hz | 1 | 23 Hz |

A long piece gives an exact pitch, but it is longer than the pause of 35 milliseconds between two notes, so the twelve notes become one long sound.

## Tests

The program has no chance in it, so each test permits only the rounding of the computer or an error that follows from the size of a row.

- The fast transform gives the same as the plain sum over all measurements.
- A tone of 4 kHz turns 64 times in a piece, so row 64 has the full strength. The fade puts half of the height in the rows above and below. All other rows are below -200 decibels, where only rounding is left.
- A tone between two rows has its loudest row at most half a row away.
- The whistle has the pitch 2,500 Hz + 3,750 Hz x (t - 0.1) at the time t in seconds, within half a row (31.25 Hz).
- The picture of the trill has twelve notes with pieces of 16 milliseconds and one long sound with pieces of 128 milliseconds.
- Two tones that are 125 Hz apart have a gap between them in pieces of 2,048 measurements. In pieces of 512, the place between them is at times as loud as the tones.

## Things to change

- Run it with `-window 2048` and look at the trill. The pauses fill up, and you can hardly see that each note falls. The song is the same. Only the picture is different.
- Run it with `-tone 3000`. The line moves down to 3 kHz.
- Run it with `-wav` and a folder of your own, and listen to the three sounds beside their pictures.

## What the model leaves out

A real recording has wind, traffic, echoes from the trees and other birds in it. The three sounds have none. A real note also has overtones, which are weaker lines above the first one, and it changes in loudness. The program draws a picture and names no bird. An app for songs compares such a picture with many recordings that people have named, and it can be wrong. The trill is a made-up pattern, so do not use it to learn the song of a species.
