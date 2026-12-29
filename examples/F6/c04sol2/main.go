package main

import "fmt"

// region program
// germinated gives the share of the seeds that germinated.
func germinated(sprouts, sown int) (float64, error) {
	if sown <= 0 {
		return 0, fmt.Errorf("%d seeds were sown", sown)
	}
	if sprouts < 0 || sprouts > sown {
		return 0, fmt.Errorf("%d sprouts from %d seeds",
			sprouts, sown)
	}
	return float64(sprouts) / float64(sown), nil
}

// endregion

func main() {
	fmt.Println(germinated(43, 50))
	fmt.Println(germinated(0, 50))
	fmt.Println(germinated(50, 43))
	fmt.Println(germinated(0, 0))
}
