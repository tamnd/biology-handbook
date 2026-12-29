package main

import (
	"fmt"
	"log"
	"os"
)

func main() {
	if len(os.Args) != 2 {
		log.Fatal("give one piece of DNA")
	}
	other, err := reverseComplement(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println("this strand:  5'", os.Args[1], "3'")
	fmt.Println("other strand: 5'", other, "3'")
}
