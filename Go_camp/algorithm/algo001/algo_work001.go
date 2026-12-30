package main

import (
	"fmt"
	"os"
	"strconv"
)

// coins は使用する硬貨(金額の大きい順)。
var coins = [...]int{500, 100, 50, 10, 5, 1}

// countCoins は x 円をちょうど支払うときの、最小の硬貨の枚数を返す。
func countCoins(x int) int {
	count := 0
	for _, coin := range coins {
		count += x / coin
		x %= coin
	}
	return count
}

// go run ./algorithm/algo001 620
func main() {
	if len(os.Args) != 2 {
		fmt.Fprintln(os.Stderr, "使い方: algorithm01 <金額>")
		os.Exit(1)
	}

	x, err := strconv.Atoi(os.Args[1])
	if err != nil || x < 0 {
		fmt.Fprintln(os.Stderr, "金額は0以上の整数で指定してください:", os.Args[1])
		os.Exit(1)
	}

	fmt.Println(countCoins(x))
}
