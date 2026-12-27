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
# 実行
# uv run src/category01/003_work.py "てすと"
# ───────────────────────────────
def main():
    ## argparse
    arg_parser = argparse.ArgumentParser(description="ベース")
    arg_parser.add_argument("request", help="リクエスト")
    args = arg_parser.parse_args()
    request = args.request
    try:
        logger.info(request)
    except Exception:
        logger.exception("pythonプログラム失敗")
        sys.exit(1)
if __name__ == "__main__":
    main()