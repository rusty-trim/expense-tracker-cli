from _pytest.capture import capsys
import pytest
from expense_tracker import ExpenseTracker
from main import add_cmd, list_cmd
from storage import load_data

def test_stores_cents(tmp_path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.chdir(tmp_path)
    tracker = ExpenseTracker()
    add_cmd('description="Lunch" cost=19.99 category="Food" date="2026-12-31"', tracker)
    assert tracker.expenses[1].cost == 1999

def test_survive_restart(tmp_path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.chdir(tmp_path)
    tracker = ExpenseTracker()
    add_cmd('description="Lunch" cost=19.99 category="Food" date="2026-12-31"', tracker)
    tracker = load_data("data.json")
    assert tracker.expenses[1].cost == 1999

def test_bad_input(tmp_path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.chdir(tmp_path)
    tracker = ExpenseTracker()

    with pytest.raises(ValueError):
        add_cmd('description="Lunch" cost=. category="Food" date="2026-12-31"', tracker)

def test_paging_with_filter(tmp_path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]):
    monkeypatch.chdir(tmp_path)
    tracker = ExpenseTracker()

    add_cmd('description="first" cost=5.99 category="x"', tracker)
    add_cmd('description="second" cost=5.99 category="y"', tracker)
    add_cmd('description="third" cost=5.99 category="x"', tracker)

    list_cmd('category="x" limit=1 page=2', tracker)
    
    out = capsys.readouterr().out

    assert "third" in out
    assert "first" not in out
