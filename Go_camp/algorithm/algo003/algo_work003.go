package main

import (
	"flag"
	"fmt"
	"log"
	"os"
	"strconv"
	"strings"
)

// "1 2 3"の様にスペース区切りの文字列を []int に変換
func strToInt(str string) ([]int, error) {
	fields := strings.Fields(str)
	ints := make([]int, 0, len(fields))
	for _, f := range fields {
		n, err := strconv.Atoi(f)
		if err != nil {
			return nil, fmt.Errorf("%q を数値に変換できません: %w", f, err)
		}
		ints = append(ints, n)
	}
	return ints, nil
}

// 全対戦後の自分のレベルを返す
func simulation(level int, opponents []int) int {
	for _, opponent := range opponents {
		switch {
		case level > opponent:
			level += opponent / 2
		case level < opponent:
			level /= 2
		}
		// 引き分けは何もしない
	}
	return level
}

func run(request01, request02 string) error {

	// request01のバリデーションチェック
	level, err := strconv.Atoi(request01)
	if err != nil {
		return fmt.Errorf("%q を数値に変換できません: %w", request01, err)
	}

	// request02のバリデーションチェック
	opponents, err := strToInt(request02)
	if err != nil {
		return err
	}

	// 比較後結果を返す
	fmt.Printf("【結果】%d\n", simulation(level, opponents))
	return nil
}

// go run ./algorithm/algo003 "10" "5 11 20 8 7"
func main() {
	flag.Usage = func() {
		fmt.Fprintln(os.Stderr, `使い方: go run main.go "{数値}" "｛数値(空白区切りで複数可)｝"`)
	}
	flag.Parse()

	if flag.NArg() != 2 {
		flag.Usage()
		os.Exit(2)
	}

	if err := run(flag.Arg(0), flag.Arg(1)); err != nil {
		log.Fatalf("[ERROR] Goプログラム失敗: %v", err)
	}
}
