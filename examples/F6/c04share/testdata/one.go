package main

import "fmt"

func gcFraction(s string) (float64, error) {
	if len(s) == 0 {
		return 0, fmt.Errorf("the sequence is empty")
	}
	return 0.5, nil
}

func main() {
	share := gcFraction("GGGCGGCGACCT")
	fmt.Println(share)
}
