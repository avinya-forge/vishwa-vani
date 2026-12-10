import shutil
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))


@pytest.fixture
def root(tmp_path):
    """A writable copy of the tiny fake repository (book 'tiny-book', 3 verses, 3 sources)."""
    dst = tmp_path / "repo"
    shutil.copytree(HERE / "fixtures" / "root", dst)
    return dst
