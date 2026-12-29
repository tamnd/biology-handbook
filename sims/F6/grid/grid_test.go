package main

import (
	"math/rand/v2"
	"os"
	"path/filepath"
	"slices"
	"strings"
	"testing"
)

// after runs the right rule for some steps.
func after(g grid, steps int) grid {
	for range steps {
		g = g.next()
	}
	return g
}

// turned gives the grid after a quarter turn, and mirrored its picture in a
// mirror.
func turned(g grid) grid {
	t := newGrid(len(g[0]), len(g))
	for row := range g {
		for column, alive := range g[row] {
			t[column][len(g)-1-row] = alive
		}
	}
	return t
}

func mirrored(g grid) grid {
	m := g.copied()
	for row := range m {
		slices.Reverse(m[row])
	}
	return m
}

func randomGrid(seed uint64, size int) grid {
	g, _ := firstWorld(settings{start: "random", rows: size, columns: size, share: 40, seed: seed})
	return g
}

// A glider returns to its shape after 4 steps, moved by one square in each
// direction. In the steps between it has another shape. After 40 steps it has
// moved by 10 squares.
func TestGlider(t *testing.T) {
	start := place(shapes["glider"], 20, 20, 1, 1)
	for step := 1; step <= 40; step++ {
		down, right, same := moved(start, after(start, step))
		if step%4 == 0 && (!same || down != step/4 || right != step/4) {
			t.Errorf("step %d: same shape %t, %d down and %d right", step, same, down, right)
		}
		if step%4 != 0 && same {
			t.Errorf("step %d: the same shape, and it comes only after 4 steps", step)
		}
	}
}

// The glider can fly to each of the four corners. The test turns it and looks
// at it in a mirror, 8 ways in all, and it flies to each corner 2 times.
func TestGliderInAllDirections(t *testing.T) {
	g := place(shapes["glider"], 11, 11, 4, 4)
	corners := make(map[[2]int]int)
	for range 2 {
		for range 4 {
			down, right, same := moved(g, after(g, 4))
			if !same {
				t.Error("a turned glider lost its shape")
			}
			corners[[2]int{down, right}]++
			g = turned(g)
		}
		g = mirrored(g)
	}
	for _, corner := range [][2]int{{1, 1}, {1, -1}, {-1, 1}, {-1, -1}} {
		if corners[corner] != 2 {
			t.Errorf("%d gliders moved by %v, want 2", corners[corner], corner)
		}
	}
}

// Known shapes: a block stays, a blinker comes back after 2 steps and a pulsar
// after 3.
func TestKnownShapes(t *testing.T) {
	const ends, sides, empty = "..###...###..", "#....#.#....#", "............."
	pulsar := []string{ends, empty, sides, sides, sides, ends, empty, ends, sides, sides, sides, empty, ends}
	for _, c := range []struct {
		name   string
		shape  []string
		period int
	}{{"block", shapes["block"], 1}, {"blinker", shapes["blinker"], 2}, {"pulsar", pulsar, 3}} {
		start := place(c.shape, 19, 19, 3, 3)
		for step := 1; step <= 6; step++ {
			back := different(start, after(start, step)) == 0
			if back != (step%c.period == 0) {
				t.Errorf("%s, step %d: back at the start is %t", c.name, step, back)
			}
		}
	}
}

// No direction is better than another: turn the world and take a step, or take
// a step and turn the world, and the result is the same. The fault breaks this,
// because the program goes from the top left to the bottom right.
func TestNoDirectionIsBetter(t *testing.T) {
	broken := 0
	for seed := range uint64(50) {
		g := randomGrid(seed, 15)
		if different(turned(g.next()), turned(g).next()) != 0 || different(mirrored(g.next()), mirrored(g).next()) != 0 {
			t.Errorf("seed %d: the rule has a better direction", seed)
		}
		if different(turned(g.copied().nextInPlace()), turned(g).nextInPlace()) != 0 {
			broken++
		}
	}
	if broken != 50 {
		t.Errorf("the fault shows a better direction in %d of 50 worlds, want 50", broken)
	}
}

// The right step leaves the old grid as it was. The fault changes it.
func TestOldGridStays(t *testing.T) {
	g := place(shapes["glider"], 8, 8, 1, 1)
	old := g.copied()
	g.next()
	if different(g, old) != 0 {
		t.Error("next changed the grid that it read")
	}
	wrong := g.nextInPlace()
	if different(g, old) == 0 {
		t.Error("nextInPlace did not change the grid that it read")
	}
	if different(g, wrong) != 0 {
		t.Error("nextInPlace made a second grid")
	}
}

// With the fault the glider does not come back to its shape in 20 steps.
func TestFaultBreaksTheGlider(t *testing.T) {
	start := place(shapes["glider"], 30, 30, 10, 10)
	g := start
	for step := 1; step <= 20; step++ {
		g = g.copied().nextInPlace()
		if _, _, same := moved(start, g); same {
			t.Errorf("step %d: the glider has its shape again", step)
		}
	}
}

// The count of neighbours against a slow way: compare each square with all
// others and take those that are at most one row and one column away.
func TestNeighbours(t *testing.T) {
	dice := rand.New(rand.NewPCG(5, 1))
	g := newGrid(6, 9)
	for row := range g {
		for column := range g[row] {
			g[row][column] = dice.IntN(2) == 0
		}
	}
	for row := range g {
		for column := range g[row] {
			want := 0
			for r := range g {
				for c := range g[r] {
					down, right := r-row, c-column
					if distance := down*down + right*right; g[r][c] && distance > 0 && distance <= 2 {
						want++
					}
				}
			}
			if got := g.neighbours(row, column); got != want {
				t.Errorf("row %d, column %d: %d neighbours, want %d", row, column, got, want)
			}
		}
	}
}

func TestOutput(t *testing.T) {
	var screen strings.Builder
	for _, start := range []string{"glider", "random"} {
		folders := []string{t.TempDir(), t.TempDir()}
		for _, folder := range folders {
			if err := run([]string{"-start", start, "-out", folder}, &screen); err != nil {
				t.Fatal(err)
			}
		}
		for _, name := range []string{"result.txt", "cells.csv", "counts.csv", "summary.json"} {
			one, err := os.ReadFile(filepath.Join(folders[0], name))
			if err != nil {
				t.Fatal(err)
			}
			two, err := os.ReadFile(filepath.Join(folders[1], name))
			if err != nil || string(one) != string(two) {
				t.Errorf("%s: two runs with one seed differ, %v", name, err)
			}
		}
	}
	if !strings.Contains(screen.String(), "yes, moved 1 row down and 1 column to the right") {
		t.Error("the move of the glider is not on the screen")
	}
}

func TestBadFlags(t *testing.T) {
	var screen strings.Builder
	for _, args := range [][]string{{"-start", "whale"}, {"-rows", "4"}, {"-columns", "201"}, {"-steps", "0"}, {"-share", "101"}} {
		if err := run(args, &screen); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
