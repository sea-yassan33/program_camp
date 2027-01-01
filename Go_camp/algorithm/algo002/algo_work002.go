package main

import (
	"errors"
	"flag"
	"fmt"
	"log/slog"
	"os"
	"strings"
	"unicode/utf8"
)

func wordDiff(words []string) (int, error) {
	if len(words) == 0 {
		return 0, errors.New("単語が1つもありません")
	}

	minLen := utf8.RuneCountInString(words[0])
	maxLen := minLen
	for _, w := range words[1:] {
		n := utf8.RuneCountInString(w)
		minLen = min(minLen, n)
		maxLen = max(maxLen, n)
	}
	return maxLen - minLen, nil
}

// go run ./algorithm/algo002 "book pen car ticket"
func main() {
	flag.Usage = func() {
		fmt.Fprintf(os.Stderr, "使い方: %s \"book pen car ticket\"\n", os.Args[0])
		flag.PrintDefaults()
	}
	flag.Parse()

	// 引数チェック
	if flag.NArg() != 1 {
		flag.Usage()
		os.Exit(2)
	}

	words := strings.Fields(flag.Arg(0))
	result, err := wordDiff(words)
	// エラーが返却されているか
	if err != nil {
		slog.Error("[error]", "error", err)
		os.Exit(1)
	}
	fmt.Printf("【結果】%d\n", result)
}
