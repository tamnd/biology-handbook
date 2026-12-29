// region program
// Visits of birds to a feeder, hour by hour. Made-up numbers.
package main

import "fmt"

func total(visits []int) int {
	sum := 0
	for i := range visits {
		sum += visits[i]
	}
	return sum
}

// busiestHour: visits[0] is for the hour that starts at 6:00.
func busiestHour(visits []int) int {
	best := 0
	for i := range visits {
		if visits[i] > visits[best] {
			best = i
		}
	}
	return best + 6
}

func percentBefore(visits []int, hour int) float64 {
	early := total(visits[:hour-6])
	return 100 * float64(early) / float64(total(visits))
}

func main() {
	visits := []int{0, 3, 9, 14, 8, 5, 2, 1}
	fmt.Println("visits:", total(visits))
	fmt.Println("busiest hour:", busiestHour(visits))
	fmt.Printf("before 9:00: %.1f%%\n", percentBefore(visits, 9))
}

// endregion
