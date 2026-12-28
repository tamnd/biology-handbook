package main

import (
	"math"
	"math/cmplx"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The sounds have no chance in them, so the tests permit only the rounding of
// the computer, or an error that follows from the size of a row.

// The fast transform gives the same as the plain sum over all measurements.
func TestFourier(t *testing.T) {
	const n = 64
	rng := rand.New(rand.NewPCG(1, 1))
	x := make([]complex128, n)
	for i := range x {
		x[i] = complex(rng.Float64()-0.5, 0)
	}
	fast := append([]complex128(nil), x...)
	fourier(fast)
	for k := range fast {
		var sum complex128
		for i, v := range x {
			sum += v * cmplx.Rect(1, -2*math.Pi*float64(k*i%n)/n)
		}
		if cmplx.Abs(fast[k]-sum) > 1e-12 {
			t.Errorf("place %d: %v, want %v", k, fast[k], sum)
		}
	}
}

// A pure tone of 4 kHz gives one line at 4 kHz. In a piece of 512 measurements
// the tone turns exactly 64 times, so row 64 has the full strength. The fade of
// the piece puts exactly half of the height, -6.02 decibels, in the row above
// and the row below. All other rows are empty: below -200 decibels, where only
// the rounding of the computer is left.
func TestToneIsOneLine(t *testing.T) {
	p := draw(tone(4000, 1), 512, 160)
	if len(p.level) != 197 {
		t.Fatalf("%d columns, want 197", len(p.level))
	}
	for i, column := range p.level {
		for k, l := range column {
			height := math.Pow(10, l/20)
			switch hz := float64(k) * p.row; hz {
			case 4000:
				if math.Abs(height-1) > 1e-9 {
					t.Fatalf("column %d: the line at 4 kHz has the height %g, want 1", i, height)
				}
			case 3937.5, 4062.5:
				if math.Abs(height-0.5) > 1e-9 {
					t.Fatalf("column %d: the edge at %g Hz has the height %g, want 0.5", i, hz, height)
				}
			default:
				if l > -200 {
					t.Fatalf("column %d: there is sound at %g Hz, %g decibels", i, hz, l)
				}
			}
		}
	}
}

// A tone between two rows has its loudest row at most half a row away.
func TestToneBetweenRows(t *testing.T) {
	for hz := 2000.0; hz <= 7000; hz += 37 {
		p := draw(tone(hz, 0.1), 512, 160)
		k, _ := loudest(p.level[0])
		if off := math.Abs(float64(k)*p.row - hz); off > p.row/2+1e-9 {
			t.Errorf("a tone of %g Hz has its line at %g Hz", hz, float64(k)*p.row)
		}
	}
}

// The line of the whistle rises as the whistle was made: 2,500 Hz at 0.1 s and
// 3,750 Hz more in each second. The pitch in the middle of a piece may be off by
// half a row, 31.25 Hz. The test leaves out the pieces that touch the fades.
func TestWhistleRises(t *testing.T) {
	p := draw(whistle(), 512, 160)
	checked, before := 0, 0
	for i, column := range p.level {
		if at := p.time(i); at > 0.115 && at < 0.885 {
			k, _ := loudest(column)
			want := 2500 + 3750*(at-0.1)
			if off := math.Abs(float64(k)*p.row - want); off > p.row/2+1e-6 {
				t.Errorf("at %.3f s the line is at %g Hz, want %g", at, float64(k)*p.row, want)
			}
			if k < before {
				t.Errorf("at %.3f s the line falls", at)
			}
			before = k
			checked++
		}
	}
	if checked < 150 {
		t.Errorf("only %d columns checked", checked)
	}
}

// The trill has twelve notes with pauses of 35 ms. A piece of 16 ms fits into a
// pause, so the picture shows twelve notes. A piece of 128 ms is longer than a
// note and a pause, so the picture shows one long sound.
func TestTrillNotes(t *testing.T) {
	if got := draw(trill(), 512, 160).spells(); got != 12 {
		t.Errorf("short pieces: %d notes, want 12", got)
	}
	if got := draw(trill(), 4096, 160).spells(); got != 1 {
		t.Errorf("long pieces: %d notes, want 1", got)
	}
}

// Two tones 125 Hz apart are 2 rows apart in pieces of 512 and 8 rows apart in
// pieces of 2048. The long pieces show a gap between them, below -200 decibels.
// In the short pieces the row between them is at times as loud as the tones,
// which have half of the full height.
func TestTwoTones(t *testing.T) {
	sound := tone(4000, 0.2)
	for i, s := range tone(4125, 0.2) {
		sound[i] = (sound[i] + s) / 2
	}
	middle := func(window int) float64 {
		p := draw(sound, window, 160)
		return p.level[0][int(4062.5/p.row)]
	}
	if l := middle(2048); l > -200 {
		t.Errorf("long pieces: %g decibels between the tones, want nothing", l)
	}
	// In the short pieces each tone puts a quarter into the middle row. The two
	// quarters add up or cancel as the tones go in and out of step.
	loud := 0.0
	for _, column := range draw(sound, 512, 160).level {
		loud = max(loud, math.Pow(10, column[65]/20))
	}
	if loud < 0.45 || loud > 0.5+1e-9 {
		t.Errorf("short pieces: the height between the tones is at most %g, want about 0.5", loud)
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dir, sounds := t.TempDir(), t.TempDir()
	if err := run([]string{"-out", dir, "-wav", sounds}, &b); err != nil {
		t.Fatal(err)
	}
	for name, lines := range map[string]int{"tone.csv": 199, "whistle.csv": 199, "trill.csv": 199, "windows.csv": 9, "pictures.txt": 71, "lines.csv": 0, "summary.json": 0} {
		data, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		if got := strings.Count(string(data), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
	}
	// 44 bytes for the head and 2 bytes for each of 32,000 measurements.
	if info, err := os.Stat(filepath.Join(sounds, "trill.wav")); err != nil || info.Size() != 64044 {
		t.Errorf("the sound file is wrong: %v, %v", info, err)
	}
	for _, args := range [][]string{{"-tone", "100"}, {"-window", "500"}, {"-hop", "0"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
