import importlib.util
import sys
from pathlib import Path
import pytest
# ───────────────────────────────
# uv run pytest tests/algorithm01/test_algo_work004.py -v
# ───────────────────────────────

PATH = Path(__file__).parents[2] / "src" / "algorithm01" / "algo_work004.py"
spec = importlib.util.spec_from_file_location("algo_work004", PATH)
algo_work004 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(algo_work004)

# ───────────────────────────────
# judge_rank テストケース
# ───────────────────────────────
@pytest.mark.parametrize(
    ("payments", "expected"),
    [
        pytest.param([500, 900, 400, 4000], "silver", id="両条件を満たす"),
        pytest.param([500, 4500], "silver", id="累計がちょうど5000円"),
        pytest.param([500, 4499], "bronze", id="累計が1円不足"),
        pytest.param([500] + [499] * 10, "silver", id="500円ちょうどが1回だけある"),
        pytest.param([499] * 11, "bronze", id="累計は足りるが500円以上がない"),
        pytest.param([5000], "silver", id="1回の会計で両条件を満たす"),
        pytest.param([100, 200], "bronze", id="両条件とも満たさない"),
    ],
)
def test_judge_rank(payments,expected):
    assert algo_work004.judge_rank(payments) == expected
# ───────────────────────────────
# main
# ───────────────────────────────
@pytest.mark.parametrize(
    ("arg", "expected"),
    [
        ("500 900 400 4000", "【結果】silver\n"),
        ("500 4499", "【結果】bronze\n"),
    ],
)
def test_main(monkeypatch, capsys, arg, expected):
    monkeypatch.setattr(sys, "argv", ["algo_work004.py", arg])
    ## 検証
    algo_work004.main()
    assert capsys.readouterr().out == expected