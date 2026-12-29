import importlib.util
import sys
from pathlib import Path
import pytest
# ───────────────────────────────
# uv run pytest tests/algorithm01/test_algo_work003.py -v
# ───────────────────────────────

PATH = Path(__file__).parents[2] / "src" / "algorithm01" / "algo_work003.py"
spec = importlib.util.spec_from_file_location("algo_work003", PATH)
algo_work003 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(algo_work003)

# --- wordDif のテスト ---
@pytest.mark.parametrize(
    "level,opponents, expected",
    [
        (10,[5,11,20,8,7], 11),
    ],
)

def test_wordDif(level,opponents,expected):
    assert algo_work003.simulation(level,opponents) == expected

def test_main(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["algo_work003.py", "10", "5 11 20 8 7"])
    ## 検証
    algo_work003.main()
    assert capsys.readouterr().out == "【結果】11\n"