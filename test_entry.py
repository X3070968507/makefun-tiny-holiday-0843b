"""Checks for the tiny-holiday line: length, shape, and file output."""

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from main import LINE, MAX_LEN, validate


def test_line_fits():
    assert validate(LINE) == LINE
    assert 1 <= len(LINE) <= MAX_LEN
    assert ":" in LINE


def test_running_writes_the_line():
    here = Path(__file__).parent
    subprocess.run([sys.executable, "main.py"], check=True, cwd=here)
    places = [Path("/output/entry.txt"), here / "output" / "entry.txt"]
    contents = [p.read_text(encoding="utf-8") for p in places if p.exists()]
    assert LINE in contents


if __name__ == "__main__":
    test_line_fits()
    test_running_writes_the_line()
    print(f"PASS: {len(LINE)} characters, limit {MAX_LEN}")
