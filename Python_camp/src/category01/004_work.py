import sys
import logging
import argparse
import shutil
from pathlib import Path
# ───────────────────────────────
# 定数
# ───────────────────────────────
FORMATTER = '[%(levelname)s %(asctime)s] %(message)s'
logging.basicConfig(level=logging.INFO,format=FORMATTER)
logger = logging.getLogger(__name__)
# ───────────────────────────────
# 関数
# ───────────────────────────────
def parse_args():
    parser = argparse.ArgumentParser(description="ディレクトリを構成ごとコピーします")
    parser.add_argument("src", type=Path, help="コピー元ディレクトリ")
    parser.add_argument("dst", type=Path, help="コピー先ディレクトリ")
    parser.add_argument(
        "-f", "--force",
        action="store_true",
        help="コピー先が既にあっても実行する(同名ファイルは上書き)",
    )
    return parser.parse_args()
# ───────────────────────────────
# 実行
# uv run src/category01/004_work.py data/work01 out/work02
# work02 が既にある場合(同名ファイルは上書き)
# uv run src/category01/004_work.py data/work01 out/work02 -f
# ───────────────────────────────
def main():
    args = parse_args()
    src = args.src.resolve()
    dst = args.dst.resolve()
    if not src.is_dir():
        sys.exit(f"エラー: コピー元ディレクトリが見つかりません: {src}")
    if dst == src or src in dst.parents:
        sys.exit("エラー: コピー先にコピー元自身やその中は指定できません")
    if dst.exists() and not args.force:
        sys.exit(f"エラー: コピー先が既に存在します: {dst}\n上書きする場合は -f を付けてください")
    shutil.copytree(
        src, dst,
        dirs_exist_ok=args.force,
        ignore=shutil.ignore_patterns("*.log"),
        )
    print(f"コピー完了: {src} -> {dst}")
if __name__ == "__main__":
    main()