# ───────────────────────────────
# アルゴリズム04
# ランク判定
# 1回の会計が500円以上、累計会計が5000円以上でランクアップ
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
MIN_SINGLE_PAYMENT = 500
MIN_TOTAL_PAYMENT = 5000
# ───────────────────────────────
# 関数
# ───────────────────────────────
def parse_payments(text: str) -> list[int]:
    """空白区切りの文字列を会計金額のリストに変換する"""
    payments = [int(value) for value in text.split()]
    if not payments:
        raise ValueError("会計金額が入力されていません")
    if any(payment < 0 for payment in payments):
        raise ValueError("会計金額は0以上で入力してください")
    return payments
def judge_rank(payments: list[int]) -> str:
    """会計金額のリストからランクを判定する"""
    has_min_payment = any(payment >= MIN_SINGLE_PAYMENT for payment in payments)
    if has_min_payment and sum(payments) >= MIN_TOTAL_PAYMENT:
        return "silver"
    return "bronze"
# ───────────────────────────────
# 実行
# uv run src/algorithm01/algo_work004.py "500 900 400 4000"
# ───────────────────────────────
def main():
    ## argparse
    arg_parser = argparse.ArgumentParser(description="ベース")
    arg_parser.add_argument("request01", help="リクエスト1")
    args = arg_parser.parse_args()
    try:
        payments = parse_payments(args.request01)
    except ValueError as e:
        logger.error("入力値が不正です: %s", e)
        sys.exit(1)
    print(f"【結果】{judge_rank(payments)}")
if __name__ == "__main__":
    main()