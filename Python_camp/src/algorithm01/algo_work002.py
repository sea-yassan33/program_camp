# ───────────────────────────────
# 最大文字数と最小文字数の差
# ───────────────────────────────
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
# uv run src/algorithm01/algo_work002.py "book pen car ticket"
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