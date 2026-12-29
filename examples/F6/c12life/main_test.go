package main

import "testing"

func same(a, b grid) bool {
	for row := range a {
		if a.line(row) != b.line(row) {
			return false
		}
	}
	return len(a) == len(b)
}

func TestBlinker(t *testing.T) {
	flat := fromText(".....", ".....", ".###.", ".....", ".....")
	tall := fromText(".....", "..#..", "..#..", "..#..", ".....")
	if !same(flat.next(), tall) || !same(tall.next(), flat) {
		t.Error("the blinker does not blink")
	}
}

// region glider
func TestGliderMoves(t *testing.T) {
	world := fromText(".#....", "..#...", "###...", "......", "......")
	for range 4 {
		world = world.next()
	}
	want := fromText("......", "..#...", "...#..", ".###..", "......")
	for row := range want {
		if world.line(row) != want.line(row) {
			t.Errorf("row %d: got %s, want %s",
				row, world.line(row), want.line(row))
		}
	}
}

// endregion

// A mirror in the diagonal must not change the fate of a world.
func TestTurnedWorld(t *testing.T) {
	turn := func(g grid) grid {
		h := newGrid(len(g[0]), len(g))
		for row := range g {
			for col := range g[row] {
				h[col][row] = g[row][col]
			}
		}
		return h
	}
	g := fromText("#..##.#", ".##.#..", "#.#.##.", "..###.#", "##...#.")
	for range 6 {
		if !same(turn(g).next(), turn(g.next())) {
			t.Fatal("the world has a favourite direction")
		}
		g = g.next()
	}
}
