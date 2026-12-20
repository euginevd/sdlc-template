"""The README's test and eval counts match the repo (scripts/readme-counts.py)."""

import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "readme-counts.py"


def test_readme_counts_are_current():
    spec = importlib.util.spec_from_file_location("readme_counts", SCRIPT)
    assert spec
    assert spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.main([]) == 0, "run: uv run python scripts/readme-counts.py --write"
