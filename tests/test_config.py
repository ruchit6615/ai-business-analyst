import pytest

from src.config import DATA_DIR, get_setting


def test_data_folder_exists():
    assert DATA_DIR.is_dir()


def test_reads_setting(monkeypatch):
    monkeypatch.setenv("SOME_SETTING", "hello")
    assert get_setting("SOME_SETTING") == "hello"


def test_missing_setting_raises(monkeypatch):
    monkeypatch.delenv("SOME_SETTING", raising=False)
    with pytest.raises(RuntimeError, match="SOME_SETTING"):
        get_setting("SOME_SETTING")
