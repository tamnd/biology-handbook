// Yeast cells in 1 mL of a culture, from a counting chamber.
package main

import "fmt"

// mean gives the mean of the values, or an error when there are
// none. It comes from Chapter 5.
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

// region cells
// timesDiluted tells how many times weaker the mixture is than
// the culture.
func timesDiluted(cultureML, waterML float64) float64 {
	return waterML / cultureML
}

// cellsPerML gives the yeast cells in 1 mL of the culture. counts
// holds the cells over each large square of the chamber.
func cellsPerML(counts []float64,
	cultureML, waterML float64) (float64, error) {
	perSquare, err := mean(counts)
	if err != nil {
		return 0, err
	}
	mixture := perSquare * 10000 // 10,000 squares hold 1 mL
	fmt.Println("cells in 1 mL of the mixture:", mixture)
	return mixture * timesDiluted(cultureML, waterML), nil
}

// endregion

func main() {
	cells, err := cellsPerML([]float64{52, 48, 55, 45}, 1, 9)
	if err != nil {
		fmt.Println("no answer:", err)
		return
	}
	fmt.Printf("%.0f cells in 1 mL\n", cells)
}
