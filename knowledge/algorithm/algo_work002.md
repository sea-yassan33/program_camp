# 【algorithm002】

最大文字数と最小文字数の差

## Python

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
def wordDif(words):
    lengths = [len(w) for w in words]
    diff = max(lengths) - min(lengths)
    return diff
# ───────────────────────────────
# 実行
# ───────────────────────────────
def main():
    ## argparse
    arg_parser = argparse.ArgumentParser(description="ベース")
    arg_parser.add_argument("request", help="リクエスト")
    args = arg_parser.parse_args()
    request = args.request
    try:
        words = request.split()
        result = wordDif(words)
        print(f"【結果】{result}")
    except Exception:
        logger.exception("pythonプログラム失敗")
        sys.exit(1)
if __name__ == "__main__":
    main()
```

## TypeScript

```ts
/** 最大文字数と最小文字数の差を返す */
export function algo002wordDiff(words: readonly string[]): number {
  if (words.length === 0) {
    throw new Error("単語が1つもありません");
  }
  const lengths = words.map((w) => [...w].length);
  return Math.max(...lengths) - Math.min(...lengths);
}

/** 空白区切りの文字列を単語の配列にする */
export function algo002splitWords(text: string): string[] {
  return text.split(/\s+/).filter((w) => w !== "");
}
```

## Go

```go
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
```