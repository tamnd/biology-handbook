// Command songpicture turns a sound into a picture, as an app for bird songs
// does. It is the simulation of L5, Chapter 7.
//
//	go run ./L5/songpicture -out L5/songpicture/out
//
// The program makes three sounds by arithmetic. No bird made them:
//
//   - tone: a pure tone of 4 kHz for one second;
//   - whistle: a whistle that rises from 2.5 to 5.5 kHz;
//   - trill: one short falling note, twelve times in a second.
//
// A picture is made in steps. Cut a short piece out of the sound. Fade the
// piece in and out, so that the cut makes no noise of its own. Find how much of
// each pitch is in the piece: this is the Fourier transform. The answer is one
// upright column of the picture. Move a little to the right and do it again.
//
// The program writes one CSV file for each picture, and lines.csv, windows.csv,
// pictures.txt and summary.json. With no -out it prints the pictures as text.
// With -wav it also writes the sounds, so that you can listen to them.
package main

import (
	"encoding/binary"
	"encoding/csv"
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"math"
	"math/bits"
	"math/cmplx"
	"os"
	"path/filepath"
	"strconv"
	"strings"
)

// rate is the number of measurements of the sound in one second.
const rate = 32000

// The files show the pitches from 2 to 7 kHz, and the parts of the sound that
// are at most 40 decibels weaker than a full tone.
const (
	lowest, highest = 2000, 7000
	faintest        = -40.0
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "songpicture:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("songpicture", flag.ContinueOnError)
	fs.SetOutput(w)
	pitch := fs.Float64("tone", 4000, "the pitch of the pure tone, in hertz")
	window := fs.Int("window", 512, "the length of one piece of sound, in measurements: a power of two from 64 to 8192")
	hop := fs.Int("hop", 160, "the step from one piece to the next, in measurements")
	out := fs.String("out", "", "the folder for the output; with none, the program prints the pictures as text")
	wav := fs.String("wav", "", "a folder for the three sounds as WAV files; with none, no sound is written")
	if err := fs.Parse(args); err != nil {
		return err
	}
	switch {
	case !(*pitch >= lowest && *pitch <= highest):
		return errors.New("-tone must be from 2000 to 7000")
	case *window < 64 || *window > 8192 || bits.OnesCount(uint(*window)) != 1:
		return errors.New("-window must be a power of two from 64 to 8192")
	case *hop < 16 || *hop > 8192:
		return errors.New("-hop must be from 16 to 8192")
	}

	songs := []struct {
		name  string
		sound []float64
	}{{"tone", tone(*pitch, 1)}, {"whistle", whistle()}, {"trill", trill()}}
	if *wav != "" {
		if err := os.MkdirAll(*wav, 0o755); err != nil {
			return err
		}
		for _, s := range songs {
			if err := writeWAV(filepath.Join(*wav, s.name+".wav"), s.sound); err != nil {
				return err
			}
		}
	}
	var text strings.Builder
	fmt.Fprintf(&text, "Three made-up sounds as pictures. No bird made them.\nTime runs from left to right for 1 second: each column is 20 ms. Each row is 250 Hz. # is loud, + is weaker, . is faint.\n")
	pictures := map[string]*picture{}
	for _, s := range songs {
		pictures[s.name] = draw(s.sound, *window, *hop)
		fmt.Fprintf(&text, "\n%s\n%s", s.name, pictures[s.name].text())
	}
	if *out == "" {
		_, err := io.WriteString(w, text.String())
		return err
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	command := fmt.Sprintf("# simulated: go run ./L5/songpicture -tone %g -window %d -hop %d -out L5/songpicture/out\n", *pitch, *window, *hop)
	files := map[string][][]string{}
	lines := [][]string{{"sound", "time_s", "loudest_hz", "level_db"}}
	summary := map[string]any{
		"simulated": true, "rate": rate, "window": *window, "hop": *hop, "tone_hz": *pitch,
		"window_ms": 1000 * float64(*window) / rate, "row_hz": float64(rate) / float64(*window),
	}
	for _, s := range songs {
		p := pictures[s.name]
		files[s.name+".csv"] = p.table()
		first, last := 0.0, 0.0
		for i, column := range p.level {
			bin, level := loudest(column)
			if level < faintest {
				continue
			}
			last = float64(bin) * p.row
			if first == 0 {
				first = last
			}
			lines = append(lines, []string{s.name, num(p.time(i)), num(last), decibel(level)})
		}
		summary[s.name+"_first_loudest_hz"] = first
		summary[s.name+"_last_loudest_hz"] = last
	}
	summary["trill_notes_seen"] = pictures["trill"].spells()
	files["lines.csv"] = lines

	// A long piece shows the pitch well and the time badly, and a short piece
	// does the opposite.
	files["windows.csv"] = [][]string{{"window", "piece_ms", "row_hz", "trill_notes_seen", "tone_line_hz_wide"}}
	for n := 64; n <= 4096; n *= 2 {
		wide := draw(tone(*pitch, 1)[:n], n, *hop).width()
		files["windows.csv"] = append(files["windows.csv"], []string{
			strconv.Itoa(n), num(1000 * float64(n) / rate), num(float64(rate) / float64(n)),
			strconv.Itoa(draw(trill(), n, *hop).spells()), num(wide)})
	}

	for name, rows := range files {
		if err := writeCSV(filepath.Join(*out, name), command, rows); err != nil {
			return err
		}
	}
	if err := os.WriteFile(filepath.Join(*out, "pictures.txt"), []byte(text.String()), 0o644); err != nil {
		return err
	}
	return writeJSON(filepath.Join(*out, "summary.json"), summary)
}

// tone is a pure tone of full strength.
func tone(hz, seconds float64) []float64 {
	sound := make([]float64, int(seconds*rate))
	for i := range sound {
		sound[i] = math.Sin(2 * math.Pi * hz * float64(i) / rate)
	}
	return sound
}

// sweep is a note whose pitch goes from one value to another at a steady speed.
// It fades in and out during 5 ms, because a sudden start is a click.
func sweep(from, to, seconds float64) []float64 {
	const fade = 0.005
	sound := make([]float64, int(math.Round(seconds*rate)))
	for i := range sound {
		t := float64(i) / rate
		turns := from*t + (to-from)*t*t/(2*seconds)
		loud := min(1, t/fade, (seconds-t)/fade)
		sound[i] = loud * math.Sin(2*math.Pi*turns)
	}
	return sound
}

// whistle is 1 s of sound: 0.1 s of silence, a note that rises from 2.5 to
// 5.5 kHz in 0.8 s, and 0.1 s of silence.
func whistle() []float64 {
	sound := make([]float64, rate)
	copy(sound[rate/10:], sweep(2500, 5500, 0.8))
	return sound
}

// trill is 1 s of sound with twelve notes. Each falls from 5.5 to 4 kHz in
// 45 ms, and a new one starts each 80 ms.
func trill() []float64 {
	sound := make([]float64, rate)
	for k := range 12 {
		copy(sound[(20+80*k)*rate/1000:], sweep(5500, 4000, 0.045))
	}
	return sound
}

// picture holds one column for each piece of the sound. A column has the level
// of each pitch: 0 decibels is a full tone, and -20 is one tenth of its height.
type picture struct {
	window, hop int
	row         float64 // the pitch between two rows, in hertz
	level       [][]float64
}

// draw is the short Fourier transform.
func draw(sound []float64, window, hop int) *picture {
	p := &picture{window: window, hop: hop, row: float64(rate) / float64(window)}
	for start := 0; start+window <= len(sound); start += hop {
		piece := make([]complex128, window)
		for i := range piece {
			fade := 0.5 - 0.5*math.Cos(2*math.Pi*float64(i)/float64(window))
			piece[i] = complex(fade*sound[start+i], 0)
		}
		fourier(piece)
		column := make([]float64, window/2)
		for k := range column {
			// The fade keeps half of the sound, and half of the answer is in the
			// other half of the list. So a full tone gives window/4.
			column[k] = 20 * math.Log10(cmplx.Abs(piece[k])/(float64(window)/4)+1e-15)
		}
		p.level = append(p.level, column)
	}
	return p
}

// fourier changes a list of measurements into the strengths of the waves in it.
// Place k of the answer is the wave that turns k times during the list. The
// length is a power of two.
func fourier(x []complex128) {
	turns := make([]complex128, len(x)/2)
	for k := range turns {
		turns[k] = cmplx.Rect(1, -2*math.Pi*float64(k)/float64(len(x)))
	}
	split(x, turns)
}

// split does the work of fourier. The list is split into its even and odd
// places, each half is changed, and the halves are put together again.
func split(x, turns []complex128) {
	n := len(x)
	if n == 1 {
		return
	}
	a, b := make([]complex128, n/2), make([]complex128, n/2)
	for i := range a {
		a[i], b[i] = x[2*i], x[2*i+1]
	}
	split(a, turns)
	split(b, turns)
	step := len(turns) / (n / 2)
	for k := range a {
		turned := turns[k*step] * b[k]
		x[k], x[k+n/2] = a[k]+turned, a[k]-turned
	}
}

// time is the middle of a piece, in seconds.
func (p *picture) time(column int) float64 {
	return (float64(column*p.hop) + float64(p.window)/2) / rate
}

func loudest(column []float64) (row int, level float64) {
	level = math.Inf(-1)
	for k, l := range column {
		if l > level {
			row, level = k, l
		}
	}
	return row, level
}

// spells counts the notes: runs of columns with a pause between them. A column
// is a pause when it is more than 20 decibels weaker than the loudest one.
func (p *picture) spells() int {
	var levels []float64
	limit := math.Inf(-1)
	for _, column := range p.level {
		_, level := loudest(column)
		levels = append(levels, level)
		limit = max(limit, level-20)
	}
	count, on := 0, false
	for _, level := range levels {
		if level > limit && !on {
			count++
		}
		on = level > limit
	}
	return count
}

// width is the height of the line of a steady tone in the first column: the
// rows at or above -20 decibels, in hertz.
func (p *picture) width() float64 {
	rows := 0
	for _, l := range p.level[0] {
		if l >= -20 {
			rows++
		}
	}
	return float64(rows) * p.row
}

// table has one row for each time and one column for each pitch. An empty cell
// is fainter than -40 decibels.
func (p *picture) table() [][]string {
	from, to := int(math.Ceil(lowest/p.row)), int(highest/p.row)
	head := []string{"time_s"}
	for k := from; k <= to; k++ {
		head = append(head, num(float64(k)*p.row))
	}
	rows := [][]string{head}
	for i, column := range p.level {
		row := []string{num(p.time(i))}
		for _, l := range column[from : to+1] {
			row = append(row, decibel(l))
		}
		rows = append(rows, row)
	}
	return rows
}

// text draws the picture with letters. Each mark is the loudest part of 20 ms
// and 250 Hz: the row of 4 kHz goes from 3,875 to 4,125 Hz.
func (p *picture) text() string {
	const wide, high = 0.02, 250.0
	var b strings.Builder
	for hz := float64(highest); hz >= lowest; hz -= high {
		marks := []byte(strings.Repeat(" ", int(math.Round(1/wide))))
		levels := make([]float64, len(marks))
		for i := range levels {
			levels[i] = math.Inf(-1)
		}
		for i, column := range p.level {
			x := min(int(p.time(i)/wide), len(marks)-1)
			for k, l := range column {
				if f := float64(k) * p.row; f >= hz-high/2 && f < hz+high/2 {
					levels[x] = max(levels[x], l)
				}
			}
		}
		for x, l := range levels {
			switch {
			case l > -8:
				marks[x] = '#'
			case l > -20:
				marks[x] = '+'
			case l > faintest:
				marks[x] = '.'
			}
		}
		fmt.Fprintf(&b, "%4.2f kHz |%s\n", hz/1000, strings.TrimRight(string(marks), " "))
	}
	return b.String()
}

func decibel(l float64) string {
	if l < faintest {
		return ""
	}
	return strconv.Itoa(int(math.Round(l)))
}

// num writes a number with six significant digits.
func num(x float64) string { return strconv.FormatFloat(x, 'g', 6, 64) }

// writeWAV writes a sound with one channel and 16 bits for each measurement, at
// one third of the full strength, to be kind to your ears.
func writeWAV(path string, sound []float64) error {
	size := uint32(2 * len(sound))
	data := append([]byte("RIFF"), binary.LittleEndian.AppendUint32(nil, 36+size)...)
	data = append(data, "WAVEfmt "...)
	for _, v := range []any{uint32(16), uint16(1), uint16(1), uint32(rate), uint32(2 * rate), uint16(2), uint16(16)} {
		data, _ = binary.Append(data, binary.LittleEndian, v)
	}
	data = append(data, "data"...)
	data = binary.LittleEndian.AppendUint32(data, size)
	for _, s := range sound {
		data = binary.LittleEndian.AppendUint16(data, uint16(int16(math.Round(s*math.MaxInt16/3))))
	}
	return os.WriteFile(path, data, 0o644)
}

func writeJSON(path string, v any) error {
	data, err := json.MarshalIndent(v, "", "  ")
	if err != nil {
		return err
	}
	return os.WriteFile(path, append(data, '\n'), 0o644)
}

func writeCSV(path, comment string, rows [][]string) error {
	f, err := os.Create(path)
	if err != nil {
		return err
	}
	defer f.Close()
	if _, err := f.WriteString(comment); err != nil {
		return err
	}
	if err := csv.NewWriter(f).WriteAll(rows); err != nil {
		return err
	}
	return f.Close()
}
