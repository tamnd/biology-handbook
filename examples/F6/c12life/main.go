// The Game of Life on a small grid, with one glider.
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

// region neighbours

// neighbours counts the living squares around one square.
// Nothing lives outside the grid.
func (g grid) neighbours(row, col int) int {
	count := 0
	for r := max(row-1, 0); r <= min(row+1, len(g)-1); r++ {
		for c := max(col-1, 0); c <= min(col+1, len(g[r])-1); c++ {
			itself := r == row && c == col
			if g[r][c] && !itself {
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

// fromText makes a grid from rows of text: # is alive, . is empty.
func fromText(rows ...string) grid {
	g := newGrid(len(rows), len(rows[0]))
	for row, text := range rows {
		for col := range text {
			g[row][col] = text[col] == '#'
		}
	}
	return g
}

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

func main() {
	worlds := []grid{fromText(
		".#....",
		"..#...",
		"###...",
		"......",
		"......",
		"......",
	)}
	for step := range 4 {
		worlds = append(worlds, worlds[step].next())
	}
	for step := range worlds {
		fmt.Printf("step %d   ", step)
	}
	fmt.Println()
	for row := range worlds[0] {
		for _, world := range worlds {
			fmt.Print(world.line(row), "   ")
		}
		fmt.Println()
	}
}
