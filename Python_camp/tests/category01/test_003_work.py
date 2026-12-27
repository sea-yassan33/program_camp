# uv run pytest tests/category01/test_003_work.py -v

import importlib.util
import logging
from pathlib import Path

import pytest

PATH = Path(__file__).parents[2] / "src" / "category01" / "003_work.py"
spec = importlib.util.spec_from_file_location("base", PATH)
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)

def test_正常_リクエストがログに出る(monkeypatch, caplog):
    caplog.set_level(logging.INFO)
    monkeypatch.setattr("sys.argv", ["003_work.py", "てすと"])
    base.main()
    assert "てすと" in caplog.messages

def test_引数なしは終了コード2(monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["01_base.py"])

    with pytest.raises(SystemExit) as exc_info:
        base.main()

    assert exc_info.value.code == 2
    assert "request" in capsys.readouterr().err