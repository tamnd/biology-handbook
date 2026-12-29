package main

import "fmt"

// region program
// germinated gives the share of the seeds that germinated.
func germinated(sprouts, sown int) float64 {
	return float64(sprouts / sown)
}

// endregion

func main() {
	fmt.Println(germinated(43, 50))
	fmt.Println(germinated(50, 50))
}
