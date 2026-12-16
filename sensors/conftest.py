"""
Shared pytest setup for the sensor tests. Run them all from this directory:

    python3 -m pytest

The sensors import each other as top-level modules (as they do when systemd
runs them from this directory), so the directory goes on the import path.
"""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))


@pytest.fixture(autouse=True)
def no_site_file(tmp_path, monkeypatch):
    """Every decoy starts with no console choices (a test writes its own
    site.json here), never reading a real install's storage."""
    monkeypatch.setenv("DECOY_SITE_FILE", str(tmp_path / "decoy" / "site.json"))
    return tmp_path / "decoy" / "site.json"
