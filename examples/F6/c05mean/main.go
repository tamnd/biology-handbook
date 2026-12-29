// The mean body mass of the first five birds of the penguin table.
package main

import "fmt"

// region mean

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

// endregion

func main() {
	// region use
	m, err := mean([]float64{3750, 3800, 3250, 3450, 3650})
	fmt.Println(m, err)
	m, err = mean([]float64{})
	fmt.Println(m, err)
	// endregion
}
