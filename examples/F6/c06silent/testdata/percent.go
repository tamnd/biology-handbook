package main

import "fmt"

func gcShare(s string) float64 {
	count := 0
	for i := range len(s) {
		if s[i] == 'G' || s[i] == 'C' {
			count++
		}
	}
	return float64(count) / float64(len(s))
}

func main() {
	fmt.Printf("%d percent\n", 100*gcShare("TCGA"))
}
