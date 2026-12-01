"""Test-wide safety net: no test may open the real pyflexweb data directory."""

import pytest


@pytest.fixture(autouse=True)
def _isolate_data_dir(tmp_path, monkeypatch):
    """Point every default data-dir lookup at a per-test temp dir."""
    data_dir = tmp_path / "pyflexweb-data"
    monkeypatch.setenv("PYFLEXWEB_DATA_DIR", str(data_dir))
    monkeypatch.setattr("platformdirs.user_data_dir", lambda *a, **k: str(data_dir))
    monkeypatch.setattr("platformdirs.site_data_dir", lambda *a, **k: str(data_dir))
