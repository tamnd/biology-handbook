// A glider in a world without edges.
package main

import "fmt"

// lives gives the state of one square in the next step.
func lives(alive bool, neighbours int) bool {
	if alive {
		return neighbours == 2 || neighbours == 3
	}
	return neighbours == 3
}

// region grid

// A grid is a slice of rows, and a row is a slice of squares.
type grid [][]bool

func newGrid(rows, cols int) grid {
	g := make(grid, rows)
	for row := range g {
		g[row] = make([]bool, cols)
	}
	return g
}

// endregion

// region wrap

// neighbours counts the living squares around one square. The
// last row touches the first, and the last column the first.
func (g grid) neighbours(row, col int) int {
	rows, cols, count := len(g), len(g[0]), 0
	for r := row - 1; r <= row+1; r++ {
		for c := col - 1; c <= col+1; c++ {
			itself := r == row && c == col
			if g[(r+rows)%rows][(c+cols)%cols] && !itself {
				count++
			}
		}
	}
	return count
}

// endregion

// region next

// next gives the world one step later, in a new grid.
func (g grid) next() grid {
	after := newGrid(len(g), len(g[0]))
	for row := range g {
		for col := range g[row] {
			n := g.neighbours(row, col)
			after[row][col] = lives(g[row][col], n)
		}
	}
	return after
}

// endregion

// line gives one row of a grid as text.
func (g grid) line(row int) string {
	text := ""
	for _, alive := range g[row] {
		if alive {
			text += "#"
		} else {
			text += "."
		}
	}
	return text
}

func same(a, b grid) bool {
	for row := range a {
		if a.line(row) != b.line(row) {
			return false
		}
	}
	return true
}

// home gives the number of steps after which a glider in a round
// world of size times size squares is back at its first place.
func home(size int) int {
	start := newGrid(size, size)
	for row, text := range []string{".#.", "..#", "###"} {
		for col := range text {
			start[row][col] = text[col] == '#'
		}
	}
	world, steps := start.next(), 1
	for !same(world, start) {
		world = world.next()
		steps++
	}
	return steps
}

func main() {
	for _, size := range []int{6, 10, 20} {
		fmt.Printf("%2d by %2d squares: home after %d steps\n", size, size, home(size))
	}
}
