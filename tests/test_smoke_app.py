import importlib.util
from pathlib import Path


def test_app_file_exists_and_loads_spec():
    app_path = Path(__file__).resolve().parents[1] / "app.py"
    assert app_path.exists()
    spec = importlib.util.spec_from_file_location("app", app_path)
    assert spec is not None
