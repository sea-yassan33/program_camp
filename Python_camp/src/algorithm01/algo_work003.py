# ───────────────────────────────
# アルゴリズム03
# 互いのレベルを比較
# 勝利した側は相手のレベルの半分  (小数点以下切り捨て) だけレベルが上昇
# 敗北した側はレベルが半分 (小数点以下切り捨て) 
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
# uv run src/algorithm01/algo_work003.py "10" "5 11 20 8 7"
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