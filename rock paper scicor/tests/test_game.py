import importlib.util
from pathlib import Path


def load_module():
    repo_index = Path(__file__).parent.parent / "index.py"
    spec = importlib.util.spec_from_file_location("rps_index", str(repo_index))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_tie():
    module = load_module()
    assert module.determine_winner("rock", "rock") == "tie"


def test_user_wins():
    module = load_module()
    assert module.determine_winner("paper", "rock") == "user"


def test_computer_wins():
    module = load_module()
    assert module.determine_winner("scissors", "rock") == "computer"
