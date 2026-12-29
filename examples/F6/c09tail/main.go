// What does this function do with a read?
package main

import "fmt"

// region tail
func f(letters, scores string) string {
	n := len(scores)
	for n > 0 && scores[n-1] < '5' {
		n--
	}
	return letters[:n]
}

// endregion

func main() {
	fmt.Println(f("GATTACA", "II+III/"))
	fmt.Println(f("GATTACA", "IIII+-/"))
}
