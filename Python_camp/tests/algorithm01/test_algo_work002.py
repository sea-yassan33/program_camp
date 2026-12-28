import importlib.util
import sys
from pathlib import Path
import pytest
# ───────────────────────────────
# uv run pytest tests/algorithm01/test_algo_work002.py -v
# ───────────────────────────────

PATH = Path(__file__).parents[2] / "src" / "algorithm01" / "algo_work002.py"
spec = importlib.util.spec_from_file_location("algo_work002", PATH)
algo_work002 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(algo_work002)

# --- wordDif のテスト ---
@pytest.mark.parametrize(
    "words, expected",
    [
        (["a", "abc", "abcde"], 4),   # 長さがバラバラ
        (["cat", "dog"], 0),          # 全部同じ長さ
        (["hello"], 0),               # 1単語だけ
        (["", "abc"], 3),             # 空文字を含む
        (["りんご", "いちじく"], 1),  # 日本語
    ],
)

def test_wordDif(words,expected):
    assert algo_work002.wordDif(words) == expected

def test_main(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["algo_work002.py", "I love programming"])
    ## 検証
    algo_work002.main()
    assert capsys.readouterr().out == "【結果】10\n"