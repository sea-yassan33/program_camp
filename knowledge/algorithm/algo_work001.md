# 【algorithm001】

総額から必要な硬貨を返す

## Python

```py
# ───────────────────────────────
# 定数
# ───────────────────────────────
COINS = (500, 100, 50, 10, 5, 1) 
# ───────────────────────────────
# 関数
# ───────────────────────────────
def count_coins(x):
    """最小の硬貨の枚数を返す"""
    count = 0
    for coin in COINS:
        count += x // coin
        x %= coin
    return count
# ───────────────────────────────
# 実行
# uv run src/algorithm01/algo_work001.py
# ───────────────────────────────
def main():
    x = int(input())
    print(count_coins(x))
if __name__ == "__main__":
    main()
```

## TypeScript

```ts
// ───────────────────────────────
// 定数
// ───────────────────────────────
const COINS = [500, 100, 50, 10, 5, 1] as const;
// ───────────────────────────────
// 関数
// ───────────────────────────────
/** 最小の硬貨の枚数を返す */
export function algo001CountCoins(amount: number): number {
  let count = 0;
  let rest = amount;

  for (const coin of COINS) {
    count += Math.floor(rest / coin);
    rest %= coin;
  }
  return count;
}

```

## Go

```go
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

```