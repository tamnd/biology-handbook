package main

import (
	"fmt"
	"log"
	"math/rand/v2"
	"os"
)

// region count
// countLong counts the open frames of both strands, in all six
// readings, that have at least the given number of codons.
func countLong(dna string, least int) (int, error) {
	other, err := reverseComplement(dna)
	if err != nil {
		return 0, err
	}
	n := 0
	for shift := range 3 {
		n += len(openFrames(dna, shift, least))
		n += len(openFrames(other, shift, least))
	}
	return n, nil
}

// endregion

// shuffledMean gives, for each number of codons in leasts, the mean
// number of open frames of that length or more over many shuffles.
func shuffledMean(dna string, leasts []int, rounds int) ([]float64, error) {
	random := rand.New(rand.NewPCG(8, 1))
	means := make([]float64, len(leasts))
	letters := []byte(dna)
	for range rounds {
		// region shuffle
		random.Shuffle(len(letters), func(i, j int) {
			letters[i], letters[j] = letters[j], letters[i]
		})
		// endregion
		for k, least := range leasts {
			n, err := countLong(string(letters), least)
			if err != nil {
				return nil, err
			}
			means[k] += float64(n) / float64(rounds)
		}
	}
	return means, nil
}

func main() {
	if len(os.Args) != 2 && len(os.Args) != 3 {
		log.Fatal("give the name of one FASTA file")
	}
	_, dna, err := readFasta(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	leasts := []int{50, 100, 150, 200, 300}
	const rounds = 1000
	if len(os.Args) == 3 { // more rows, for a drawing
		if err := drawing(dna, rounds); err != nil {
			log.Fatal(err)
		}
		return
	}
	means, err := shuffledMean(dna, leasts, rounds)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println(rounds, "shuffles, seed 8")
	fmt.Println("codons  lambda  shuffled")
	for k, least := range leasts {
		n, err := countLong(dna, least)
		if err != nil {
			log.Fatal(err)
		}
		fmt.Printf("%6d  %6d  %8.2f\n", least, n, means[k])
	}
}
