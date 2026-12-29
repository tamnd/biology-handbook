// The birds that are heavier than 3700 g, and their mean flipper length.
package main

import "fmt"

type penguin struct {
	species string  // "Adelie", "Chinstrap" or "Gentoo"
	flipper float64 // flipper length in mm
	mass    float64 // body mass in g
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

func main() {
	birds := []penguin{
		{"Adelie", 181, 3750},
		{"Chinstrap", 192, 3500},
		{"Gentoo", 211, 4500},
		{"Adelie", 186, 3800},
		{"Gentoo", 230, 5700},
	}
	// region heavy
	flippers := []float64{}
	for _, b := range birds {
		if b.mass > 3700 {
			flippers = append(flippers, b.flipper)
		}
	}
	m, err := mean(flippers)
	fmt.Println(len(flippers), "birds, mean flipper", m, "mm", err)
	// endregion
}
