package main

import (
	"os"
	"strings"
	"testing"
)

func TestDrawDish(t *testing.T) {
	want, err := os.ReadFile("by-hand.svg")
	if err != nil {
		t.Fatal(err)
	}
	var got strings.Builder
	drawDish(&got, []colony{{32, 35, 6}, {64, 28, 3}, {58, 66, 9}})
	if got.String() != string(want) {
		t.Errorf("got\n%s", got.String())
	}
}
