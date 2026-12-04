// @URL@
package main

import (
	"fmt"
	"os"
	"strings"
	"time"
)

const example = ``

func parse(s string) []string {
	return strings.Split(strings.Trim(s, "\n"), "\n")
}

func partA(s string) int {
	lines := parse(s)
	return 0
}

func partB(s string) int {
	lines := parse(s)
	return 0
}

func main() {
	raw, err := os.ReadFile(os.Args[1])
	if err != nil {
		panic(err)
	}
	s := string(raw)
	for _, part := range []struct {
		name string
		fn   func(string) int
	}{{"part_a", partA}, {"part_b", partB}} {
		start := time.Now()
		fmt.Println(part.fn(s))
		fmt.Fprintf(os.Stderr, "%s: %.4fs\n", part.name, time.Since(start).Seconds())
	}
}
