// The line of the number of species, not its logarithm, on the logarithm
// of the area.
package main

import (
	"fmt"
	"math"
)

type plot struct {
	area    float64 // area in m^2
	species float64 // mean number of plant species
}

// mean gives the mean of the values, or an error if there are none.
func mean(xs []float64) (float64, error) {
	if len(xs) == 0 {
		return 0, fmt.Errorf("mean of no values")
	}
	sum := 0.0
	for _, x := range xs {
		sum += x
	}
	return sum / float64(len(xs)), nil
}

// fitLine gives the line of least squares through some points.
func fitLine(xs, ys []float64) (slope, start float64, err error) {
	mx, errX := mean(xs)
	my, errY := mean(ys)
	if errX != nil || errY != nil || len(xs) != len(ys) {
		return 0, 0, fmt.Errorf("%d xs and %d ys", len(xs), len(ys))
	}
	top, bottom := 0.0, 0.0
	for i := range xs {
		dx := xs[i] - mx
		top += dx * (ys[i] - my)
		bottom += dx * dx
	}
	if bottom == 0 {
		return 0, 0, fmt.Errorf("all xs are equal, so no line")
	}
	slope = top / bottom
	return slope, my - slope*mx, nil
}

func main() {
	plots := []plot{
		{1, 4.375}, {2, 5.817}, {3, 6.9}, {4, 7.6}, {5, 8.208},
		{6, 8.95}, {8, 9.667}, {10, 10.333}, {12, 11.25},
		{15, 12.25}, {16, 12}, {20, 12.917}, {24, 13.5},
		{30, 15.125}, {40, 16.167}, {60, 19.75}, {80, 20},
		{120, 23.5}, {240, 27},
	}
	// region half
	logAreas, species := []float64{}, []float64{}
	for _, p := range plots {
		logAreas = append(logAreas, math.Log(p.area))
		species = append(species, p.species)
	}
	slope, start, err := fitLine(logAreas, species)
	// endregion
	if err != nil {
		fmt.Println(err)
		return
	}
	for _, area := range []float64{1, 240, 25e6} {
		fmt.Printf("%.0f m^2: %.1f species\n",
			area, start+slope*math.Log(area))
	}
}
