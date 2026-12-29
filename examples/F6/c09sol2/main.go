// How much of the doubt do the poor letters carry?
package main

import (
	"fmt"
	"log"
	"math"
	"os"
)

func main() {
	log.SetFlags(0) // messages without the time of day
	reads, err := readFASTQ(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	// region poor
	poor, poorWrong, allWrong := 0, 0.0, 0.0
	for _, r := range reads {
		for _, sign := range r.scores {
			score := float64(sign) - 33
			chance := math.Pow(10, -score/10)
			allWrong += chance
			if score < 20 {
				poor++
				poorWrong += chance
			}
		}
	}
	fmt.Println(poor, "letters have a score below 20")
	fmt.Printf("they carry %.1f of %.1f wrong letters\n",
		poorWrong, allWrong)
	// endregion
}
