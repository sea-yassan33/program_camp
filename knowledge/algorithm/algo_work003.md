# 【algorithm002】

互いの数値を比較

## python
```py
import sys
import logging
import argparse
# ───────────────────────────────
# 定数
# ───────────────────────────────
FORMATTER = '[%(levelname)s %(asctime)s] %(message)s'
logging.basicConfig(level=logging.INFO,format=FORMATTER)
logger = logging.getLogger(__name__)
# ───────────────────────────────
# 関数
# ───────────────────────────────
def simulation(level,opponents):
    for opponent in opponents:
        you_level = int(opponent)
        if (level > you_level):
            point = you_level // 2
            level += point
        elif (level == you_level):
            continue
        else:
            level = level // 2     
    return level
# ───────────────────────────────
# 実行
# ───────────────────────────────
def main():
    ## argparse
    arg_parser = argparse.ArgumentParser(description="ベース")
    arg_parser.add_argument("request01", help="リクエスト1")
    arg_parser.add_argument("request02", help="リクエスト2")
    args = arg_parser.parse_args()
    request01 = args.request01
    request02 = args.request02
    try:
        level = int(request01)
        opponents = request02.split(" ")
        result = simulation(level,opponents)
        print(f"【結果】{result}")
    except Exception:
        logger.exception("pythonプログラム失敗")
        sys.exit(1)
if __name__ == "__main__":
    main()
```

## TypeScript

```ts
/** String型を整数に変換 */
export function algo003ParseInt(value: string): number {
  if (!/^[+-]?\d+$/.test(value)) {
    throw new Error(`整数に変換できません: "${value}"`);
  }
  return Number(value);
}

/** 互いのレベルを比較 */
export function algo003LevelDiff(
  initLevel: number,
  opponents: readonly number[],
): number {
  let level = initLevel;

  for (const opponentLv of opponents) {
    if (level > opponentLv) {
      level += Math.floor(opponentLv / 2);
    } else if (level < opponentLv) {
      level = Math.floor(level / 2);
    }
    // 同じ場合は何もしない
  }

  return level;
}
```

## Go

```go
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

```