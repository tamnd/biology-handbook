// The Game of Life with a planted fault: the grid is changed in place.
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

// nextInPlace is wrong: after and g are two names for one grid.
func (g grid) nextInPlace() grid {
	// region fault
	after := g
	// endregion
	for row := range g {
		for col := range g[row] {
			n := g.neighbours(row, col)
			after[row][col] = lives(g[row][col], n)
		}
	}
	return after
}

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
	start := []string{".....", ".....", ".###.", ".....", "....."}
	right, wrong := fromText(start...), fromText(start...)
	rights, wrongs := make([]string, 5), make([]string, 5)
	for range 4 {
		for row := range start {
			rights[row] += right.line(row) + "  "
			wrongs[row] += wrong.line(row) + "  "
		}
		right, wrong = right.next(), wrong.nextInPlace()
	}
	fmt.Println("steps 0 to 3, a new grid       | the same grid")
	for row := range start {
		fmt.Printf("%s   | %s\n", rights[row], wrongs[row])
	}
}
