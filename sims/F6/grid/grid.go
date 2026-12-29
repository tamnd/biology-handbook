package main

import (
	"fmt"
	"math/rand/v2"
	"strconv"
	"strings"
)

// settings holds the choices that the flags can change.
type settings struct {
	start         string
	rows, columns int
	steps         int
	inPlace       bool
	share         int
	seed          uint64
}

// A grid is a slice of rows, and a row is a slice of squares. A square is true
// when it lives.
type grid [][]bool

func newGrid(rows, columns int) grid {
	g := make(grid, rows)
	for row := range g {
		g[row] = make([]bool, columns)
	}
	return g
}

// lives is the rule for one square: will it live in the next step?
func lives(alive bool, neighbours int) bool {
	if alive {
		return neighbours == 2 || neighbours == 3
	}
	return neighbours == 3
}

// neighbours counts the living squares around one square. Outside the grid
// nothing lives.
func (g grid) neighbours(row, column int) int {
	count := 0
	for r := max(row-1, 0); r <= min(row+1, len(g)-1); r++ {
		for c := max(column-1, 0); c <= min(column+1, len(g[r])-1); c++ {
			itself := r == row && c == column
			if g[r][c] && !itself {
				count++
			}
		}
	}
	return count
}

// next gives the world one step later. It reads g and writes a new grid, so no
// square sees a change of this step.
func (g grid) next() grid {
	after := newGrid(len(g), len(g[0]))
	g.writeStep(after)
	return after
}

// nextInPlace makes the fault. The line after := g makes no second grid: after
// and g are two names for the same squares. So a square counts neighbours that
// have already changed.
func (g grid) nextInPlace() grid {
	after := g
	g.writeStep(after)
	return after
}

// writeStep reads the grid g and writes the next step into the grid after.
func (g grid) writeStep(after grid) {
	for row := range g {
		for column := range g[row] {
			after[row][column] = lives(g[row][column], g.neighbours(row, column))
		}
	}
}

// copied gives a second grid with the same squares.
func (g grid) copied() grid {
	second := newGrid(len(g), len(g[0]))
	for row := range g {
		copy(second[row], g[row])
	}
	return second
}

// living counts the living squares.
func (g grid) living() int {
	count := 0
	for _, row := range g {
		for _, alive := range row {
			if alive {
				count++
			}
		}
	}
	return count
}

// different counts the squares that are not the same in two grids of one size.
func different(one, two grid) int {
	count := 0
	for row := range one {
		for column := range one[row] {
			if one[row][column] != two[row][column] {
				count++
			}
		}
	}
	return count
}

// line gives one row of a grid as text: # lives, and . is empty.
func (g grid) line(row int) string {
	var text strings.Builder
	for _, alive := range g[row] {
		if alive {
			text.WriteByte('#')
		} else {
			text.WriteByte('.')
		}
	}
	return text.String()
}

// shapes are the worlds with a name.
var shapes = map[string][]string{
	"glider":  {".#.", "..#", "###"},
	"blinker": {"###"},
	"block":   {"##", "##"},
}

// place puts a shape into an empty grid. The first square of the shape goes to
// the given row and column.
func place(shape []string, rows, columns, top, left int) grid {
	g := newGrid(rows, columns)
	for r, text := range shape {
		for c := range text {
			g[top+r][left+c] = text[c] == '#'
		}
	}
	return g
}

// firstWorld makes the world of step 0.
func firstWorld(s settings) (grid, error) {
	if s.start == "random" {
		dice := rand.New(rand.NewPCG(s.seed, 1))
		g := newGrid(s.rows, s.columns)
		for row := range g {
			for column := range g[row] {
				g[row][column] = dice.IntN(100) < s.share
			}
		}
		return g, nil
	}
	shape, ok := shapes[s.start]
	if !ok {
		return nil, fmt.Errorf("-start must be glider, blinker, block or random, and not %q", s.start)
	}
	return place(shape, s.rows, s.columns, 1, 1), nil
}

// corner gives the first row and the first column with a living square. The
// last result is false when nothing lives.
func (g grid) corner() (top, left int, ok bool) {
	top, left = len(g), len(g[0])
	for row := range g {
		for column, alive := range g[row] {
			if alive {
				top, left = min(top, row), min(left, column)
			}
		}
	}
	return top, left, top < len(g)
}

// moved says whether two grids of one size hold the same shape, and how many
// rows down and columns to the right it has moved.
func moved(before, after grid) (down, right int, same bool) {
	topBefore, leftBefore, some := before.corner()
	topAfter, leftAfter, ok := after.corner()
	if !some || !ok || before.living() != after.living() {
		return 0, 0, false
	}
	down, right = topAfter-topBefore, leftAfter-leftBefore
	for row := range before {
		for column, alive := range before[row] {
			if !alive {
				continue
			}
			r, c := row+down, column+right
			if r < 0 || r >= len(after) || c < 0 || c >= len(after[r]) || !after[r][c] {
				return 0, 0, false
			}
		}
	}
	return down, right, true
}

// study does all the work of the program.
func study(s settings) (result, error) {
	first, err := firstWorld(s)
	if err != nil {
		return result{}, err
	}
	right := []grid{first} // the worlds of the steps 0, 1, 2 and so on
	wrong := []grid{first} // the same with the fault
	for step := range s.steps {
		right = append(right, right[step].next())
		// The fault changes the grid that it gets, so it gets a copy.
		wrong = append(wrong, wrong[step].copied().nextInPlace())
	}
	worlds := right
	if s.inPlace {
		worlds = wrong
	}

	var text strings.Builder
	fmt.Fprintf(&text, "start %s, %d rows and %d columns", s.start, s.rows, s.columns)
	if s.start == "random" {
		fmt.Fprintf(&text, ", seed %d, %d of 100 squares live", s.seed, s.share)
	}
	if s.inPlace {
		text.WriteString("\nTHE FAULT IS ON: the program changes the grid that it still reads.")
	}
	text.WriteString("\n\n")
	writeWorlds(&text, worlds)

	last := worlds[s.steps]
	down, across, same := moved(first, last)
	fmt.Fprintf(&text, "living squares: %d at the start, %d after %d steps\n", first.living(), last.living(), s.steps)
	if same {
		fmt.Fprintf(&text, "same shape as at the start: yes, moved %s and %s\n",
			places(down, "row", "down", "up"), places(across, "column", "to the right", "to the left"))
	} else {
		text.WriteString("same shape as at the start: no\n")
	}
	if s.inPlace {
		text.WriteString("squares that are wrong after each step:")
		for step := 1; step <= s.steps; step++ {
			fmt.Fprintf(&text, " %d", different(right[step], wrong[step]))
		}
		text.WriteString("\n")
	}

	cells := [][]string{{"step", "row", "column"}}
	counts := [][]string{{"step", "living", "living_with_the_fault", "wrong_squares"}}
	for step, world := range worlds {
		for row := range world {
			for column, alive := range world[row] {
				if alive {
					cells = append(cells, []string{strconv.Itoa(step), strconv.Itoa(row), strconv.Itoa(column)})
				}
			}
		}
		counts = append(counts, []string{strconv.Itoa(step), strconv.Itoa(right[step].living()),
			strconv.Itoa(wrong[step].living()), strconv.Itoa(different(right[step], wrong[step]))})
	}
	return result{
		text:   text.String(),
		tables: map[string][][]string{"cells.csv": cells, "counts.csv": counts},
		summary: map[string]any{
			"simulated": true, "start": s.start, "rows": s.rows, "columns": s.columns, "steps": s.steps, "in_place": s.inPlace,
			"share": s.share, "seed": s.seed, "living_first": first.living(), "living_last": last.living(),
			"same_shape": same, "moved_down": down, "moved_right": across,
		},
	}, nil
}

// places puts a move into words: 1 row down, or 2 columns to the left.
func places(n int, name, forward, back string) string {
	direction := forward
	if n < 0 {
		n, direction = -n, back
	}
	if n != 1 {
		name += "s"
	}
	return fmt.Sprintf("%d %s %s", n, name, direction)
}

// writeWorlds draws the worlds side by side, as many as fit into 76 signs. Of
// more than 10 steps it draws only the first world and the last one.
func writeWorlds(text *strings.Builder, worlds []grid) {
	var steps []int
	for step := range worlds {
		if len(worlds) <= 11 || step == 0 || step == len(worlds)-1 {
			steps = append(steps, step)
		}
	}
	width := max(len(worlds[0][0]), len("step 1000")) + 2
	fit := max(76/width, 1)
	for len(steps) > 0 {
		here := steps[:min(fit, len(steps))]
		steps = steps[len(here):]
		line := ""
		for _, step := range here {
			line += fmt.Sprintf("%-*s", width, fmt.Sprintf("step %d", step))
		}
		fmt.Fprintln(text, strings.TrimRight(line, " "))
		for row := range worlds[0] {
			line = ""
			for _, step := range here {
				line += fmt.Sprintf("%-*s", width, worlds[step].line(row))
			}
			fmt.Fprintln(text, strings.TrimRight(line, " "))
		}
		fmt.Fprintln(text)
	}
}
