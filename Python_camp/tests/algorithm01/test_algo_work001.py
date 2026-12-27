import importlib.util
import io
from pathlib import Path

import pytest
# ───────────────────────────────
# uv run pytest tests/algorithm01/test_algo_work001.py -v
# ───────────────────────────────

PATH = Path(__file__).parents[2] / "src" / "algorithm01" / "algo_work001.py"
spec = importlib.util.spec_from_file_location("coins", PATH)
coins = importlib.util.module_from_spec(spec)
spec.loader.exec_module(coins)
@pytest.mark.parametrize(
    ("x", "expected"),
    [
        (0, 0),     # 支払いなし
        (1, 1),     # 最小の硬貨1枚
        (4, 4),     # 5円の直前
        (5, 1),     # 5円ちょうど
        (499, 14),  # 500円の直前
        (500, 1),   # 500円ちょうど
        (666, 6),   # 全種類を1枚ずつ
        (1000, 2),  # 同じ硬貨を複数枚
    ],
)
def test_count_coins(x, expected):
    assert coins.count_coins(x) == expected


def test_入力から出力まで(monkeypatch, capsys):
    monkeypatch.setattr("sys.stdin", io.StringIO("666\n"))

    coins.main()

    assert capsys.readouterr().out == "6\n"